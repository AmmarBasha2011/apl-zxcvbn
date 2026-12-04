"""مولّد تلقائياً — مكتبة zxcvbn لـ APL.

مكتبة zxcvbn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zxcvbn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZXCVBN_FUNCS = {
    "زكسكفبن_زكسكفبن": "zxcvbn.zxcvbn",
    "زكسكفبن_سكورينج_بروتيفورك_جويسيس": "zxcvbn.scoring.bruteforce_guesses",
    "زكسكفبن_سكورينج_تاريخ_جويسيس": "zxcvbn.scoring.date_guesses",
    "زكسكفبن_سكورينج_تسلسل_جويسيس": "zxcvbn.scoring.sequence_guesses",
    "زكسكفبن_سكورينج_ديكتيوناري_جويسيس": "zxcvbn.scoring.dictionary_guesses",
    "زكسكفبن_سكورينج_ريجيكس_جويسيس": "zxcvbn.scoring.regex_guesses",
    "زكسكفبن_سكورينج_سباتيال_جويسيس": "zxcvbn.scoring.spatial_guesses",
    "زكسكفبن_سكورينج_كالك_متوسط_ديجري": "zxcvbn.scoring.calc_average_degree",
    "زكسكفبن_سكورينج_كرر_جويسيس": "zxcvbn.scoring.repeat_guesses",
    "زكسكفبن_سكورينج_ل_33_ت_فارياتيونس": "zxcvbn.scoring.l33t_variations",
    "زكسكفبن_سكورينج_موست_جويسابل_طابق_تسلسل": "zxcvbn.scoring.most_guessable_match_sequence",
    "زكسكفبن_سكورينج_ن_ك": "zxcvbn.scoring.nCk",
    "زكسكفبن_سكورينج_وبيركاس_فارياتيونس": "zxcvbn.scoring.uppercase_variations",
    "زكسكفبن_سكورينج_يستيمات_جويسيس": "zxcvbn.scoring.estimate_guesses",
    "زكسكفبن_فيدباك_جلب_ديكتيوناري_طابق_فيدباك": "zxcvbn.feedback.get_dictionary_match_feedback",
    "زكسكفبن_فيدباك_جلب_طابق_فيدباك": "zxcvbn.feedback.get_match_feedback",
    "زكسكفبن_فيدباك_جلب_فيدباك": "zxcvbn.feedback.get_feedback",
    "زكسكفبن_ماتشينج_أضف_فريكوينسي_ليستس": "zxcvbn.matching.add_frequency_lists",
    "زكسكفبن_ماتشينج_اعكس_ديكتيوناري_طابق": "zxcvbn.matching.reverse_dictionary_match",
    "زكسكفبن_ماتشينج_بويلد_رانكيد_قاموس": "zxcvbn.matching.build_ranked_dict",
    "زكسكفبن_ماتشينج_تاريخ_طابق": "zxcvbn.matching.date_match",
    "زكسكفبن_ماتشينج_ترانسلات": "zxcvbn.matching.translate",
    "زكسكفبن_ماتشينج_تسلسل_طابق": "zxcvbn.matching.sequence_match",
    "زكسكفبن_ماتشينج_تو_إلى_فاور_ديجيت_سنة": "zxcvbn.matching.two_to_four_digit_year",
    "زكسكفبن_ماتشينج_ديكتيوناري_طابق": "zxcvbn.matching.dictionary_match",
    "زكسكفبن_ماتشينج_ريجيكس_طابق": "zxcvbn.matching.regex_match",
    "زكسكفبن_ماتشينج_ريليفانت_ل_33_ت_سوبتابل": "zxcvbn.matching.relevant_l33t_subtable",
    "زكسكفبن_ماتشينج_سباتيال_طابق": "zxcvbn.matching.spatial_match",
    "زكسكفبن_ماتشينج_سباتيال_طابق_هيلبير": "zxcvbn.matching.spatial_match_helper",
    "زكسكفبن_ماتشينج_طبّق_ينتس_إلى_دم": "zxcvbn.matching.map_ints_to_dm",
    "زكسكفبن_ماتشينج_طبّق_ينتس_إلى_دمي": "zxcvbn.matching.map_ints_to_dmy",
    "زكسكفبن_ماتشينج_كرر_طابق": "zxcvbn.matching.repeat_match",
    "زكسكفبن_ماتشينج_ل_33_ت_طابق": "zxcvbn.matching.l33t_match",
    "زكسكفبن_ماتشينج_ومنيماتش": "zxcvbn.matching.omnimatch",
    "زكسكفبن_ماتشينج_ينوميرات_ل_33_ت_سوبس": "zxcvbn.matching.enumerate_l33t_subs",
    "زكسكفبن_وقت_يستيماتيس_جويسيس_إلى_سكور": "zxcvbn.time_estimates.guesses_to_score",
    "زكسكفبن_وقت_يستيماتيس_ديسبلي_وقت": "zxcvbn.time_estimates.display_time",
    "زكسكفبن_وقت_يستيماتيس_عشري_إلى_ديسيمال": "zxcvbn.time_estimates.float_to_decimal",
    "زكسكفبن_وقت_يستيماتيس_يستيمات_اتاك_تيميس": "zxcvbn.time_estimates.estimate_attack_times",
}

ZXCVBN_CONSTS = {
    "زكسكفبن_سكورينج_MIN_YEAR_SPACE": "zxcvbn.scoring.MIN_YEAR_SPACE",
    "زكسكفبن_سكورينج_MIN_جويسيس_قبل_جروينج_تسلسل": "zxcvbn.scoring.MIN_GUESSES_BEFORE_GROWING_SEQUENCE",
    "زكسكفبن_سكورينج_MIN_سوبماتش_جويسيس_MULTI_CHAR": "zxcvbn.scoring.MIN_SUBMATCH_GUESSES_MULTI_CHAR",
    "زكسكفبن_سكورينج_MIN_سوبماتش_جويسيس_سينجل_CHAR": "zxcvbn.scoring.MIN_SUBMATCH_GUESSES_SINGLE_CHAR",
    "زكسكفبن_سكورينج_بروتيفورك_كارديناليتي": "zxcvbn.scoring.BRUTEFORCE_CARDINALITY",
    "زكسكفبن_سكورينج_ريفيرينك_YEAR": "zxcvbn.scoring.REFERENCE_YEAR",
    "زكسكفبن_سكورينج_كيباد_ستارتينج_بوسيتيونس": "zxcvbn.scoring.KEYPAD_STARTING_POSITIONS",
    "زكسكفبن_سكورينج_كيباد_متوسط_ديجري": "zxcvbn.scoring.KEYPAD_AVERAGE_DEGREE",
    "زكسكفبن_سكورينج_كيبورد_ستارتينج_بوسيتيونس": "zxcvbn.scoring.KEYBOARD_STARTING_POSITIONS",
    "زكسكفبن_سكورينج_كيبورد_متوسط_ديجري": "zxcvbn.scoring.KEYBOARD_AVERAGE_DEGREE",
    "زكسكفبن_ماتشينج_DATE_MAX_YEAR": "zxcvbn.matching.DATE_MAX_YEAR",
    "زكسكفبن_ماتشينج_DATE_MIN_YEAR": "zxcvbn.matching.DATE_MIN_YEAR",
    "زكسكفبن_ماتشينج_MAX_DELTA": "zxcvbn.matching.MAX_DELTA",
}

IMPORT_MODULES = ['zxcvbn', 'zxcvbn.feedback', 'zxcvbn.matching', 'zxcvbn.scoring', 'zxcvbn.time_estimates']
IMPORT_CHECK = r"(?<![\w.])(?:zxcvbn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZXCVBN_HELP = [
    "# zxcvbn - مكتبة zxcvbn للغة APL",
]

_ZXCVBN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zxcvbn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZXCVBN_CONSTS:
        return ZXCVBN_CONSTS[word]
    if word in ZXCVBN_FUNCS:
        return ZXCVBN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZXCVBN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZXCVBN_TOKEN.sub(_zxcvbn_replace, text)
