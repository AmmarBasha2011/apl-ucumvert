"""مولّد تلقائياً — مكتبة ucumvert لـ APL.

مكتبة ucumvert للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ucumvert، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UCUMVERT_FUNCS = {
    "وكومفيرت_بارسير_بارس_وكوم": "ucumvert.parser.parse_ucum",
    "وكومفيرت_بارسير_جلب_وكوم_بارسير": "ucumvert.parser.get_ucum_parser",
    "وكومفيرت_بارسير_حدّث_لارك_وكوم_جرامار_ملف": "ucumvert.parser.update_lark_ucum_grammar_file",
    "وكومفيرت_بارسير_ونيتس_ترانسفورمير": "ucumvert.parser.UnitsTransformer",
    "وكومفيرت_بارسير_ينفاليد_وكوم_خطأ": "ucumvert.parser.InvalidUcumError",
    "وكومفيرت_سيتوب_تسجيل": "ucumvert.setup_logging",
    "وكومفيرت_كسمل_وتيل_جلب_أساس_ونيتس": "ucumvert.xml_util.get_base_units",
    "وكومفيرت_كسمل_وتيل_جلب_بريفيكسيس": "ucumvert.xml_util.get_prefixes",
    "وكومفيرت_كسمل_وتيل_جلب_متري_ونيتس": "ucumvert.xml_util.get_metric_units",
    "وكومفيرت_كسمل_وتيل_جلب_نون_متري_ونيتس": "ucumvert.xml_util.get_non_metric_units",
    "وكومفيرت_كسمل_وتيل_جلب_ونيتس": "ucumvert.xml_util.get_units",
    "وكومفيرت_كسمل_وتيل_جلب_ونيتس_ويث_فول_ديفينيتيون": "ucumvert.xml_util.get_units_with_full_definition",
    "وكومفيرت_كسمل_وتيل_وكوم_ونيت_ديفينيتيون": "ucumvert.xml_util.UcumUnitDefinition",
    "وكومفيرت_كلي_إنشاء_روت_بارسير": "ucumvert.cli.create_root_parser",
    "وكومفيرت_كلي_ديسينت_فورماتير": "ucumvert.cli.DecentFormatter",
    "وكومفيرت_كلي_روت_كمدس": "ucumvert.cli.root_cmds",
    "وكومفيرت_كلي_شغّل_كلي_اب": "ucumvert.cli.run_cli_app",
    "وكومفيرت_كلي_مين_كلي": "ucumvert.cli.main_cli",
    "وكومفيرت_كلي_ينتيراكتيف": "ucumvert.cli.interactive",
    "وكومفيرت_وكوم_بينت_إلى_بينت_اسم": "ucumvert.ucum_pint.to_pint_name",
    "وكومفيرت_وكوم_بينت_بينت_وكوم_ريجيستري": "ucumvert.ucum_pint.PintUcumRegistry",
    "وكومفيرت_وكوم_بينت_بينت_وكوم_ريجيستري_فروم_وكوم": "ucumvert.ucum_pint.PintUcumRegistry.from_ucum",
    "وكومفيرت_وكوم_بينت_جد_ماتشينج_بينت_ديفينيتيونس": "ucumvert.ucum_pint.find_matching_pint_definitions",
    "وكومفيرت_وكوم_بينت_جد_وكوم_كوديس_ثات_نيد_مابينج": "ucumvert.ucum_pint.find_ucum_codes_that_need_mapping",
    "وكومفيرت_وكوم_بينت_شغّل_يكسامبليس": "ucumvert.ucum_pint.run_examples",
    "وكومفيرت_وكوم_بينت_فورمات_ونيت_اس_بينت_ديفينيتيون": "ucumvert.ucum_pint.format_unit_as_pint_definition",
    "وكومفيرت_وكوم_بينت_هل_ين_ريجيستري": "ucumvert.ucum_pint.is_in_registry",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير": "ucumvert.ucum_pint.UcumToPintTransformer",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_انوتاتابل": "ucumvert.ucum_pint.UcumToPintTransformer.annotatable",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_تيرم": "ucumvert.ucum_pint.UcumToPintTransformer.term",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_سيمبل_ونيت": "ucumvert.ucum_pint.UcumToPintTransformer.simple_unit",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_كومبونينت": "ucumvert.ucum_pint.UcumToPintTransformer.component",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_مين_تيرم": "ucumvert.ucum_pint.UcumToPintTransformer.main_term",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير": "ucumvert.ucum_pint.UcumToPintStrTransformer",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_انوتاتابل": "ucumvert.ucum_pint.UcumToPintStrTransformer.annotatable",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_تيرم": "ucumvert.ucum_pint.UcumToPintStrTransformer.term",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_سيمبل_ونيت": "ucumvert.ucum_pint.UcumToPintStrTransformer.simple_unit",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_كومبونينت": "ucumvert.ucum_pint.UcumToPintStrTransformer.component",
    "وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_مين_تيرم": "ucumvert.ucum_pint.UcumToPintStrTransformer.main_term",
    "وكومفيرت_وكوم_بينت_وكوم_بريبروسيسور": "ucumvert.ucum_pint.ucum_preprocessor",
}

UCUMVERT_CONSTS = {
    "وكومفيرت_HAS_PYDOT": "ucumvert.HAS_PYDOT",
    "وكومفيرت_بارسير_UCUM_جرامار": "ucumvert.parser.UCUM_GRAMMAR",
    "وكومفيرت_كسمل_وتيل_CODE_اتريب": "ucumvert.xml_util.CODE_ATTRIB",
}

IMPORT_MODULES = ['ucumvert', 'ucumvert.cli', 'ucumvert.parser', 'ucumvert.ucum_pint', 'ucumvert.xml_util']
IMPORT_CHECK = r"(?<![\w.])(?:ucumvert)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UCUMVERT_HELP = [
    "# ucumvert - مكتبة ucumvert للغة APL",
]

_UCUMVERT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ucumvert_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UCUMVERT_CONSTS:
        return UCUMVERT_CONSTS[word]
    if word in UCUMVERT_FUNCS:
        return UCUMVERT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UCUMVERT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UCUMVERT_TOKEN.sub(_ucumvert_replace, text)
