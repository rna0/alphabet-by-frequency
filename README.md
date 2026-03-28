# Alphabet by Frequency

**What if alphabets were ordered by how often each letter actually starts a word?**

This project reorders the alphabets of 21 languages based on first-letter frequency in real-world word usage. Instead of the traditional A-B-C ordering, each alphabet is rearranged so the most commonly used starting letter comes first.

The analysis is frequency-weighted: if a word appears 500,000 times in a corpus, it contributes 500,000 counts toward its first letter — reflecting how the language is actually *used*, not just how large its dictionary is.

<a href="https://buymeacoffee.com/rna0" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" height="40"></a>

---

## Results

Generated on **2026-03-28** using frequency data from the sources listed below.

### Latin Script

| # | Language | New Alphabet Order | Data Source | Source Date |
|---|----------|--------------------|-------------|-------------|
| 1 | **English** | S P C A U T B M D R H E I F O N G L W V K J Q Z Y X | Local dictionaries + [dwyl/english-words](https://github.com/dwyl/english-words) | 2024 |
| 2 | **Spanish** | E D A S P L C M T Q N H V U Y B R F O I G J K W Z X Ñ | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 3 | **French** | A E D P C L S T M V J Q N I F O U R B G H Y K W Z X | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 4 | **Portuguese** | E A D P C S N M O T Q F V U I B L R H G J K W Z Y X | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 5 | **German** | D S W I E M A H N G B K U V F Z L J T R O P C Ü Ä Y Q Ö X ß | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 6 | **Indonesian** | A M K S D T B P I Y H L J U O C R N G W F E V Z Q X | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 7 | **Italian** | S C D P A E M L N I T F U V Q H B R G O J K W Z Y X | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 8 | **Turkish** | B S D K A G O Y I H M E T N V Ç Ş Ö P F Z U C L R Ü J İ Ğ | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 9 | **Vietnamese** | T C Đ N L K V M B H S A G R P D X Q E Ô Y O Ơ I U Ă Ư Â Ê | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 10 | **Polish** | P T N M W S Z C J D O B K I A R Ż G U L Ś H F E Ł V Y Ź Ć X Ó Ę Ą Ń | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 11 | **Dutch** | D H I W M E N J V Z G O B A T K S L P U R C F Y Q X | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |

### Cyrillic Script

| # | Language | New Alphabet Order | Data Source | Source Date |
|---|----------|--------------------|-------------|-------------|
| 1 | **Russian** | Н П В С Т М О Д К И Ч Б Я З Э У Е Р Г Л Х А Ж Ш Ф Ц Ю Й Щ Ё Ы Ъ Ь | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 2 | **Ukrainian** | Н П В Т С М Д З Я Б К О Ч Р У Щ А Ц Г Х И Л І Е Ж Й Ш Ф Ї Є Ю Ґ Ь | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |

### Arabic Script

| # | Language | New Alphabet Order | Data Source | Source Date |
|---|----------|--------------------|-------------|-------------|
| 1 | **Arabic** | ا ل م ب ه ت ي و ع ك ف س ح ن ق ج ش ر ذ د ص خ ط غ ث ز ض ظ | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 2 | **Urdu** | ک ہ ا م س ن ت ب پ ج ل و د ی ر گ چ خ ٹ ش ط ح ف ص ز ق ڈ ع ض غ ذ ظ ھ ث ے ڑ ژ | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |
| 3 | **Persian** | ب م ا ک د ن ت ه خ ر و چ ش پ س ف ج گ ح ز ق ع ل ی ص ط غ ض ذ ث ژ ظ | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |

### Devanagari Script

| # | Language | New Alphabet Order | Data Source | Source Date |
|---|----------|--------------------|-------------|-------------|
| 1 | **Hindi** | क ह म स प ब ल न ज त आ अ र व द य ए च उ ग इ औ भ थ श ख फ ठ ड छ घ ट ध ओ ऐ ऊ झ ढ ई ऋ ष ण | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |

### Bengali Script

| # | Language | New Alphabet Order | Data Source | Source Date |
|---|----------|--------------------|-------------|-------------|
| 1 | **Bengali** | আ ক এ ত স ব ন প হ দ ম য জ চ অ ভ শ গ ও র খ থ ছ ল ফ উ ধ ট ঠ ড ই ঘ ঐ ঝ ঢ ঈ ষ ঋ ঔ ঊ ঙ ঞ ণ | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |

### Hangul (Korean)

| # | Language | New Alphabet Order | Data Source | Source Date |
|---|----------|--------------------|-------------|-------------|
| 1 | **Korean** | ㅇ ㄱ ㅈ ㅁ ㅅ ㄴ ㄷ ㅎ ㅂ ㅊ ㅍ ㄸ ㅋ ㅌ ㄹ ㄲ ㅆ ㅃ ㅉ | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |

### Thai Script

| # | Language | New Alphabet Order | Data Source | Source Date |
|---|----------|--------------------|-------------|-------------|
| 1 | **Thai** | อ ค ฉ น ม ท ข ห พ ผ จ ด ส ก ต ร ว บ ช ล ป ย ถ ฮ ฟ ซ ง ฝ ฆ ภ ศ ธ ณ ฌ ญ ฐ ฎ ษ ฃ ฅ ฏ ฑ ฒ ฬ | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |

### Hebrew Script

| # | Language | New Alphabet Order | Data Source | Source Date |
|---|----------|--------------------|-------------|-------------|
| 1 | **Hebrew** | א ל ה מ ש ב כ י ע ז ו ת נ ר ח ק פ ג ס ד ט צ | [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (OpenSubtitles 2018) | 2018 |

---

## How It Works

1. **Fetch word lists** — For each language, the script downloads a full word frequency list from [hermitdave/FrequencyWords](https://github.com/hermitdave/FrequencyWords) (derived from the OpenSubtitles corpus). For English, local system dictionaries are also used.

2. **Frequency-weighted counting** — Each word's corpus frequency is used as its weight. A word appearing 100,000 times contributes 100,000 to its first letter's count, not just 1.

3. **Extract first letters** — The first character of each word is mapped to its language's alphabet. Special handling includes:
   - **Korean**: Hangul syllable blocks are decomposed to extract the initial jamo (e.g., 가 → ㄱ)
   - **Latin scripts**: Accented characters are mapped to base letters when needed (e.g., é → e)
   - **RTL scripts** (Arabic, Hebrew, Urdu, Persian): Characters are processed as-is; display direction is handled by the terminal

4. **Reorder** — Letters are sorted by descending frequency count, producing the new alphabet order.

## Languages Covered

21 languages across 8 writing systems:

| Script | Languages |
|--------|-----------|
| Latin | English, Spanish, French, Portuguese, German, Indonesian, Italian, Turkish, Vietnamese, Polish, Dutch |
| Cyrillic | Russian, Ukrainian |
| Arabic / Arabic-derived | Arabic, Urdu, Persian |
| Devanagari | Hindi |
| Bengali | Bengali |
| Hangul | Korean |
| Thai | Thai |
| Hebrew | Hebrew |

## Usage

```bash
python3 alphabet_new_order.py
```

Requires Python 3.9+ and an internet connection (to fetch word frequency data). No external dependencies.

<details>
<summary><strong>Sample output (English)</strong></summary>

```
================================================================
  English (en) — Latin script
================================================================

  Sources:
    [OK] /usr/share/dict/words -> 235,976 entries
    [OK] /usr/share/dict/web2a -> 76,205 entries
    [OK] /usr/share/dict/propernames -> 1,308 entries
    [OK] dwyl/english-words -> 370,105 entries
  Unique words: 446,295  |  Total usage count: 683,594

================================================================
FIRST-LETTER FREQUENCY ANALYSIS — ENGLISH (Latin)
Total word occurrences analyzed: 683,594
================================================================

Rank  Letter      Count   Percent  Distribution
1     S          77,346    11.31%  ████████████████████████████████████████
2     P          64,776     9.48%  █████████████████████████████████
3     C          58,365     8.54%  ██████████████████████████████
4     A          45,658     6.68%  ███████████████████████
5     U          39,761     5.82%  ████████████████████
6     T          38,646     5.65%  ███████████████████
7     B          35,644     5.21%  ██████████████████
8     M          34,752     5.08%  █████████████████
9     D          32,915     4.81%  █████████████████
10    R          29,745     4.35%  ███████████████
11    H          25,736     3.76%  █████████████
12    E          24,129     3.53%  ████████████
13    I          23,086     3.38%  ███████████
14    F          23,053     3.37%  ███████████
15    O          21,787     3.19%  ███████████
16    N          21,544     3.15%  ███████████
17    G          20,446     2.99%  ██████████
18    L          18,839     2.76%  █████████
19    W          15,570     2.28%  ████████
20    V           9,958     1.46%  █████
21    K           6,851     1.00%  ███
22    J           5,091     0.74%  ██
23    Q           4,265     0.62%  ██
24    Z           2,495     0.36%  █
25    Y           2,226     0.33%  █
26    X             910     0.13%

================================================================
NEW ALPHABET ORDER (most common first letter -> least):

  S P C A U T B M D R H E I F O N G L W V K J Q Z Y X

  (lowercase: spcautbmdrheifonglwvkjqzyx)
================================================================

[Percentages sum to 100.0%]
```

</details>

## Data Sources

| Source | Description | License |
|--------|-------------|---------|
| [hermitdave/FrequencyWords](https://github.com/hermitdave/FrequencyWords) | Word frequency lists derived from the OpenSubtitles corpus (2018) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| [dwyl/english-words](https://github.com/dwyl/english-words) | Comprehensive English word list | [Unlicense](https://unlicense.org/) |
| System dictionaries | `/usr/share/dict/words` and related files (macOS/Linux) | Public domain |

## Contributing

Contributions are welcome. If you'd like to add a language, improve accuracy, or fix a bug, please open an issue or submit a pull request.

## License

This project is licensed under the [MIT License](LICENSE).
