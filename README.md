Last updated: 2026-12-04

# مكتبة zxcvbn للغة APL

مكتبة zxcvbn للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zxcvbn`.

## التثبيت

```
عمار مكتبة تحميل zxcvbn
```

أو من داخل مشروعك:

```apl
استورد zxcvbn
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zxcvbn`، فلازم تكون متسطبة:

```
pip install zxcvbn
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 39، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زكسكفبن_زكسكفبن` | `zxcvbn.zxcvbn` | دالة |
| `زكسكفبن_سكورينج_بروتيفورك_جويسيس` | `zxcvbn.scoring.bruteforce_guesses` | دالة |
| `زكسكفبن_سكورينج_تاريخ_جويسيس` | `zxcvbn.scoring.date_guesses` | دالة |
| `زكسكفبن_سكورينج_تسلسل_جويسيس` | `zxcvbn.scoring.sequence_guesses` | دالة |
| `زكسكفبن_سكورينج_ديكتيوناري_جويسيس` | `zxcvbn.scoring.dictionary_guesses` | دالة |
| `زكسكفبن_سكورينج_ريجيكس_جويسيس` | `zxcvbn.scoring.regex_guesses` | دالة |
| `زكسكفبن_سكورينج_سباتيال_جويسيس` | `zxcvbn.scoring.spatial_guesses` | دالة |
| `زكسكفبن_سكورينج_كالك_متوسط_ديجري` | `zxcvbn.scoring.calc_average_degree` | دالة |
| `زكسكفبن_سكورينج_كرر_جويسيس` | `zxcvbn.scoring.repeat_guesses` | دالة |
| `زكسكفبن_سكورينج_ل_33_ت_فارياتيونس` | `zxcvbn.scoring.l33t_variations` | دالة |
| `زكسكفبن_سكورينج_موست_جويسابل_طابق_تسلسل` | `zxcvbn.scoring.most_guessable_match_sequence` | دالة |
| `زكسكفبن_سكورينج_ن_ك` | `zxcvbn.scoring.nCk` | دالة |
| `زكسكفبن_سكورينج_وبيركاس_فارياتيونس` | `zxcvbn.scoring.uppercase_variations` | دالة |
| `زكسكفبن_سكورينج_يستيمات_جويسيس` | `zxcvbn.scoring.estimate_guesses` | دالة |
| `زكسكفبن_فيدباك_جلب_ديكتيوناري_طابق_فيدباك` | `zxcvbn.feedback.get_dictionary_match_feedback` | دالة |
| `زكسكفبن_فيدباك_جلب_طابق_فيدباك` | `zxcvbn.feedback.get_match_feedback` | دالة |
| `زكسكفبن_فيدباك_جلب_فيدباك` | `zxcvbn.feedback.get_feedback` | دالة |
| `زكسكفبن_ماتشينج_أضف_فريكوينسي_ليستس` | `zxcvbn.matching.add_frequency_lists` | دالة |
| `زكسكفبن_ماتشينج_اعكس_ديكتيوناري_طابق` | `zxcvbn.matching.reverse_dictionary_match` | دالة |
| `زكسكفبن_ماتشينج_بويلد_رانكيد_قاموس` | `zxcvbn.matching.build_ranked_dict` | دالة |
| `زكسكفبن_ماتشينج_تاريخ_طابق` | `zxcvbn.matching.date_match` | دالة |
| `زكسكفبن_ماتشينج_ترانسلات` | `zxcvbn.matching.translate` | دالة |
| `زكسكفبن_ماتشينج_تسلسل_طابق` | `zxcvbn.matching.sequence_match` | دالة |
| `زكسكفبن_ماتشينج_تو_إلى_فاور_ديجيت_سنة` | `zxcvbn.matching.two_to_four_digit_year` | دالة |
| `زكسكفبن_ماتشينج_ديكتيوناري_طابق` | `zxcvbn.matching.dictionary_match` | دالة |
| `زكسكفبن_ماتشينج_ريجيكس_طابق` | `zxcvbn.matching.regex_match` | دالة |
| `زكسكفبن_ماتشينج_ريليفانت_ل_33_ت_سوبتابل` | `zxcvbn.matching.relevant_l33t_subtable` | دالة |
| `زكسكفبن_ماتشينج_سباتيال_طابق` | `zxcvbn.matching.spatial_match` | دالة |
| `زكسكفبن_ماتشينج_سباتيال_طابق_هيلبير` | `zxcvbn.matching.spatial_match_helper` | دالة |
| `زكسكفبن_ماتشينج_طبّق_ينتس_إلى_دم` | `zxcvbn.matching.map_ints_to_dm` | دالة |
| `زكسكفبن_ماتشينج_طبّق_ينتس_إلى_دمي` | `zxcvbn.matching.map_ints_to_dmy` | دالة |
| `زكسكفبن_ماتشينج_كرر_طابق` | `zxcvbn.matching.repeat_match` | دالة |
| `زكسكفبن_ماتشينج_ل_33_ت_طابق` | `zxcvbn.matching.l33t_match` | دالة |
| `زكسكفبن_ماتشينج_ومنيماتش` | `zxcvbn.matching.omnimatch` | دالة |
| `زكسكفبن_ماتشينج_ينوميرات_ل_33_ت_سوبس` | `zxcvbn.matching.enumerate_l33t_subs` | دالة |
| `زكسكفبن_وقت_يستيماتيس_جويسيس_إلى_سكور` | `zxcvbn.time_estimates.guesses_to_score` | دالة |
| `زكسكفبن_وقت_يستيماتيس_ديسبلي_وقت` | `zxcvbn.time_estimates.display_time` | دالة |
| `زكسكفبن_وقت_يستيماتيس_عشري_إلى_ديسيمال` | `zxcvbn.time_estimates.float_to_decimal` | دالة |
| `زكسكفبن_وقت_يستيماتيس_يستيمات_اتاك_تيميس` | `zxcvbn.time_estimates.estimate_attack_times` | دالة |
| `زكسكفبن_سكورينج_MIN_YEAR_SPACE` | `zxcvbn.scoring.MIN_YEAR_SPACE` | ثابت |
| `زكسكفبن_سكورينج_MIN_جويسيس_قبل_جروينج_تسلسل` | `zxcvbn.scoring.MIN_GUESSES_BEFORE_GROWING_SEQUENCE` | ثابت |
| `زكسكفبن_سكورينج_MIN_سوبماتش_جويسيس_MULTI_CHAR` | `zxcvbn.scoring.MIN_SUBMATCH_GUESSES_MULTI_CHAR` | ثابت |
| `زكسكفبن_سكورينج_MIN_سوبماتش_جويسيس_سينجل_CHAR` | `zxcvbn.scoring.MIN_SUBMATCH_GUESSES_SINGLE_CHAR` | ثابت |
| `زكسكفبن_سكورينج_بروتيفورك_كارديناليتي` | `zxcvbn.scoring.BRUTEFORCE_CARDINALITY` | ثابت |
| `زكسكفبن_سكورينج_ريفيرينك_YEAR` | `zxcvbn.scoring.REFERENCE_YEAR` | ثابت |
| `زكسكفبن_سكورينج_كيباد_ستارتينج_بوسيتيونس` | `zxcvbn.scoring.KEYPAD_STARTING_POSITIONS` | ثابت |
| `زكسكفبن_سكورينج_كيباد_متوسط_ديجري` | `zxcvbn.scoring.KEYPAD_AVERAGE_DEGREE` | ثابت |
| `زكسكفبن_سكورينج_كيبورد_ستارتينج_بوسيتيونس` | `zxcvbn.scoring.KEYBOARD_STARTING_POSITIONS` | ثابت |
| `زكسكفبن_سكورينج_كيبورد_متوسط_ديجري` | `zxcvbn.scoring.KEYBOARD_AVERAGE_DEGREE` | ثابت |
| `زكسكفبن_ماتشينج_DATE_MAX_YEAR` | `zxcvbn.matching.DATE_MAX_YEAR` | ثابت |
| `زكسكفبن_ماتشينج_DATE_MIN_YEAR` | `zxcvbn.matching.DATE_MIN_YEAR` | ثابت |
| `زكسكفبن_ماتشينج_MAX_DELTA` | `zxcvbn.matching.MAX_DELTA` | ثابت |
