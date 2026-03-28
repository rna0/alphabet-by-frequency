#!/usr/bin/env python3
"""Reorder alphabets by first-letter frequency for 21 languages."""

import unicodedata
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError

# ---------------------------------------------------------------------------
# 1. Language configuration
# ---------------------------------------------------------------------------

# Mapping from leading jamo (U+1100–U+1112) to compatibility jamo (U+3131+)
_LEADING_TO_COMPAT_JAMO = {
    0x1100: "ㄱ", 0x1101: "ㄲ", 0x1102: "ㄴ", 0x1103: "ㄷ", 0x1104: "ㄸ",
    0x1105: "ㄹ", 0x1106: "ㅁ", 0x1107: "ㅂ", 0x1108: "ㅃ", 0x1109: "ㅅ",
    0x110A: "ㅆ", 0x110B: "ㅇ", 0x110C: "ㅈ", 0x110D: "ㅉ", 0x110E: "ㅊ",
    0x110F: "ㅋ", 0x1110: "ㅌ", 0x1111: "ㅍ", 0x1112: "ㅎ",
}

_FREQ_WORDS_BASE = (
    "https://raw.githubusercontent.com/hermitdave/FrequencyWords"
    "/master/content"
)


def _freq_url(code: str) -> str:
    """Primary: 2018 full list."""
    return f"{_FREQ_WORDS_BASE}/2018/{code}/{code}_full.txt"


def _freq_fallbacks(code: str) -> list[str]:
    """Fallback URLs tried in order if the primary 404s."""
    return [
        f"{_FREQ_WORDS_BASE}/2018/{code}/{code}_50k.txt",
        f"{_FREQ_WORDS_BASE}/2016/{code}/{code}_full.txt",
        f"{_FREQ_WORDS_BASE}/2016/{code}/{code}_50k.txt",
    ]


LANGUAGES = [
    {
        "name": "English",
        "code": "en",
        "alphabet": "abcdefghijklmnopqrstuvwxyz",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [
            {"type": "local", "path": "/usr/share/dict/words"},
            {"type": "local", "path": "/usr/share/dict/web2a"},
            {"type": "local", "path": "/usr/share/dict/propernames"},
            {"type": "remote", "label": "dwyl/english-words",
             "url": "https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt"},
        ],
    },
    {
        "name": "Hindi",
        "code": "hi",
        "alphabet": "अआइईउऊऋएऐओऔकखगघचछजझटठडढणतथदधनपफबभमयरलवशषसह",
        "has_case": False,
        "script": "Devanagari",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("hi")}],
    },
    {
        "name": "Spanish",
        "code": "es",
        "alphabet": "abcdefghijklmnñopqrstuvwxyz",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("es")}],
    },
    {
        "name": "French",
        "code": "fr",
        "alphabet": "abcdefghijklmnopqrstuvwxyz",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("fr")}],
    },
    {
        "name": "Arabic",
        "code": "ar",
        "alphabet": "ابتثجحخدذرزسشصضطظعغفقكلمنهوي",
        "has_case": False,
        "script": "Arabic",
        "rtl": True,
        "sources": [{"type": "freq", "url": _freq_url("ar")}],
    },
    {
        "name": "Bengali",
        "code": "bn",
        "alphabet": "অআইঈউঊঋএঐওঔকখগঘঙচছজঝঞটঠডঢণতথদধনপফবভমযরলশষসহ",
        "has_case": False,
        "script": "Bengali",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("bn")}],
    },
    {
        "name": "Portuguese",
        "code": "pt",
        "alphabet": "abcdefghijklmnopqrstuvwxyz",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("pt")}],
    },
    {
        "name": "Russian",
        "code": "ru",
        "alphabet": "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
        "has_case": True,
        "script": "Cyrillic",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("ru")}],
    },
    {
        "name": "German",
        "code": "de",
        "alphabet": "abcdefghijklmnopqrstuvwxyzäöüß",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("de")}],
    },
    {
        "name": "Indonesian",
        "code": "id",
        "alphabet": "abcdefghijklmnopqrstuvwxyz",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("id")}],
    },
    {
        "name": "Urdu",
        "code": "ur",
        "alphabet": "ابپتٹثجچحخدڈذرڑزژسشصضطظعغفقکگلمنوہھیے",
        "has_case": False,
        "script": "Arabic-derived",
        "rtl": True,
        "sources": [{"type": "freq", "url": _freq_url("ur")}],
    },
    {
        "name": "Italian",
        "code": "it",
        "alphabet": "abcdefghijklmnopqrstuvwxyz",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("it")}],
    },
    {
        "name": "Turkish",
        "code": "tr",
        "alphabet": "abcçdefgğhıijklmnoöprsştuüvyz",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("tr")}],
    },
    {
        "name": "Vietnamese",
        "code": "vi",
        "alphabet": "aăâbcdđeêghiklmnoôơpqrstuưvxy",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("vi")}],
    },
    {
        "name": "Korean",
        "code": "ko",
        "alphabet": "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ",
        "has_case": False,
        "script": "Hangul",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("ko")}],
    },
    {
        "name": "Thai",
        "code": "th",
        "alphabet": "กขฃคฅฆงจฉชซฌญฎฏฐฑฒณดตถทธนบปผฝพฟภมยรลวศษสหฬอฮ",
        "has_case": False,
        "script": "Thai",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("th")}],
    },
    {
        "name": "Polish",
        "code": "pl",
        "alphabet": "aąbcćdeęfghijklłmnńoóprsśtuvwxyzźż",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("pl")}],
    },
    {
        "name": "Dutch",
        "code": "nl",
        "alphabet": "abcdefghijklmnopqrstuvwxyz",
        "has_case": True,
        "script": "Latin",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("nl")}],
    },
    {
        "name": "Persian",
        "code": "fa",
        "alphabet": "ابپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی",
        "has_case": False,
        "script": "Arabic-derived",
        "rtl": True,
        "sources": [{"type": "freq", "url": _freq_url("fa")}],
    },
    {
        "name": "Ukrainian",
        "code": "uk",
        "alphabet": "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя",
        "has_case": True,
        "script": "Cyrillic",
        "rtl": False,
        "sources": [{"type": "freq", "url": _freq_url("uk")}],
    },
    {
        "name": "Hebrew",
        "code": "he",
        "alphabet": "אבגדהוזחטיכלמנסעפצקרשת",
        "has_case": False,
        "script": "Hebrew",
        "rtl": True,
        "sources": [{"type": "freq", "url": _freq_url("he")}],
    },
]

# ---------------------------------------------------------------------------
# 2. Word loading
# ---------------------------------------------------------------------------


def load_local(path: Path) -> list[str]:
    """Read words from a local dictionary file."""
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


def load_remote(url: str, timeout: int = 15) -> list[str]:
    """Download a word list from a URL."""
    with urlopen(url, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace").splitlines()


def parse_frequency_words(lines: list[str]) -> list[tuple[str, int]]:
    """Parse 'word count' format lines into (word, frequency) tuples."""
    results = []
    for line in lines:
        parts = line.strip().split(" ", 1)
        if parts and parts[0]:
            word = parts[0]
            freq = int(parts[1]) if len(parts) > 1 and parts[1].strip().isdigit() else 1
            results.append((word, freq))
    return results


def gather_words_for_language(lang: dict) -> Counter:
    """Load all sources for a language, return word->frequency Counter.

    For 'freq' sources the original corpus count is used as the weight.
    For 'local'/'remote' sources each word occurrence counts as 1.
    When the same word appears in multiple sources, frequencies are summed.
    """
    word_freq: Counter = Counter()
    lower = lang["has_case"]

    print(f"  Sources:")
    for src in lang["sources"]:
        try:
            if src["type"] == "local":
                path = Path(src["path"])
                if not path.exists():
                    print(f"    [SKIP] {path} (not found)")
                    continue
                lines = load_local(path)
                label = str(path)
                count = len(lines)
                for w in lines:
                    w = w.strip()
                    if w:
                        word_freq[w.lower() if lower else w] += 1
            elif src["type"] == "remote":
                lines = load_remote(src["url"])
                label = src.get("label", src["url"].split("/")[-1])
                count = len(lines)
                for w in lines:
                    w = w.strip()
                    if w:
                        word_freq[w.lower() if lower else w] += 1
            elif src["type"] == "freq":
                urls_to_try = [src["url"]] + _freq_fallbacks(lang["code"])
                raw_lines = None
                used_url = src["url"]
                for try_url in urls_to_try:
                    try:
                        raw_lines = load_remote(try_url)
                        used_url = try_url
                        break
                    except (URLError, OSError, TimeoutError):
                        continue
                if raw_lines is None:
                    raise URLError(f"all URLs failed for {lang['code']}")
                parsed = parse_frequency_words(raw_lines)
                label = used_url.split("/")[-1]
                count = len(parsed)
                for word, freq in parsed:
                    key = word.lower() if lower else word
                    word_freq[key] += freq
            else:
                continue

            print(f"    [OK] {label} -> {count:,} entries")
        except (URLError, OSError, TimeoutError) as exc:
            label = src.get("label", src.get("url", "unknown"))
            print(f"    [FAIL] {label} ({exc})")

    return word_freq


# ---------------------------------------------------------------------------
# 3. First-letter extraction
# ---------------------------------------------------------------------------


def decompose_hangul_initial(char: str) -> str:
    """Extract the initial jamo from a Hangul syllable block."""
    code = ord(char)
    if 0xAC00 <= code <= 0xD7A3:
        initial = (code - 0xAC00) // (21 * 28)
        leading = 0x1100 + initial
        return _LEADING_TO_COMPAT_JAMO.get(leading, chr(leading))
    return char


def strip_diacritics(char: str) -> str:
    """Strip combining marks to get the base character (for Latin scripts)."""
    decomposed = unicodedata.normalize("NFD", char)
    return decomposed[0] if decomposed else char


def extract_first_letter(word: str, lang: dict) -> str:
    """Extract the first meaningful letter from a word for a given language."""
    if not word:
        return ""
    char = word[0]
    if lang["code"] == "ko":
        return decompose_hangul_initial(char)
    return char


# ---------------------------------------------------------------------------
# 4. Analysis
# ---------------------------------------------------------------------------


def count_first_letters(word_freq: Counter, lang: dict) -> Counter:
    """Count first-letter frequency, weighted by word usage count."""
    alphabet = lang["alphabet"]
    alphabet_set = set(alphabet)
    counter: Counter = Counter()

    for word, freq in word_freq.items():
        first = extract_first_letter(word, lang)
        if lang["has_case"]:
            first = first.lower()
        if first not in alphabet_set and lang["script"] == "Latin":
            first = strip_diacritics(first).lower() if lang["has_case"] else strip_diacritics(first)
        if first in alphabet_set:
            counter[first] += freq

    # Ensure every alphabet character is present
    for ch in alphabet:
        counter.setdefault(ch, 0)

    return counter


# ---------------------------------------------------------------------------
# 5. Display
# ---------------------------------------------------------------------------

BAR_MAX_WIDTH = 40


def display_results(lang: dict, counter: Counter, total_words: int) -> None:
    """Print frequency table and the new alphabet order for a language."""
    ranked = sorted(counter.items(), key=lambda item: (-item[1], item[0]))
    total_counted = sum(counter.values())
    max_count = ranked[0][1] if ranked else 1

    sep = "=" * 64
    print(sep)
    print(f"FIRST-LETTER FREQUENCY ANALYSIS — {lang['name'].upper()} ({lang['script']})")
    if lang["rtl"]:
        print("  (Right-to-left script — display may vary by terminal)")
    print(f"Total word occurrences analyzed: {total_words:,}")
    print(sep)
    print()
    print(f"{'Rank':<6}{'Letter':<9}{'Count':>8}   {'Percent':>7}  Distribution")

    for rank, (letter, count) in enumerate(ranked, start=1):
        pct = count / total_counted * 100 if total_counted else 0
        bar_len = int(count / max_count * BAR_MAX_WIDTH) if max_count else 0
        bar = "\u2588" * bar_len
        display_letter = letter.upper() if lang["has_case"] else letter
        print(f"{rank:<6}{display_letter:<9}{count:>8,}   {pct:>6.2f}%  {bar}")

    new_order = [ch for ch, _ in ranked]
    pct_sum = sum(c / total_counted * 100 for c in counter.values()) if total_counted else 0

    print()
    print(sep)
    print("NEW ALPHABET ORDER (most common first letter -> least):\n")

    if lang["has_case"]:
        upper_order = " ".join(ch.upper() for ch in new_order)
        lower_order = "".join(new_order)
        print(f"  {upper_order}\n")
        print(f"  (lowercase: {lower_order})")
    else:
        print(f"  {' '.join(new_order)}")

    print(sep)
    print(f"\n[Percentages sum to {pct_sum:.1f}%]")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    start = datetime.now(timezone.utc)
    local_start = datetime.now().astimezone()
    print(f"Run started: {local_start.strftime('%Y-%m-%d %H:%M:%S %Z')}")
    print(f"             ({start.strftime('%Y-%m-%d %H:%M:%S')} UTC)")
    print()

    for i, lang in enumerate(LANGUAGES):
        if i > 0:
            print("\n" + "#" * 64)
            print()

        print(f"{'=' * 64}")
        print(f"  {lang['name']} ({lang['code']}) — {lang['script']} script")
        print(f"{'=' * 64}")
        print()

        word_freq = gather_words_for_language(lang)
        unique = len(word_freq)
        total_usage = sum(word_freq.values())
        print(f"  Unique words: {unique:,}  |  Total usage count: {total_usage:,}\n")

        if unique == 0:
            print("  [NO DATA] Skipping analysis.\n")
            continue

        counter = count_first_letters(word_freq, lang)
        display_results(lang, counter, total_usage)

    end = datetime.now(timezone.utc)
    local_end = datetime.now().astimezone()
    elapsed = end - start
    print("\n" + "#" * 64)
    print(f"\nRun finished: {local_end.strftime('%Y-%m-%d %H:%M:%S %Z')}")
    print(f"              ({end.strftime('%Y-%m-%d %H:%M:%S')} UTC)")
    print(f"Elapsed: {elapsed}")


if __name__ == "__main__":
    main()
