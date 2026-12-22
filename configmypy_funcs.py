"""مولّد تلقائياً — مكتبة configmypy لـ APL.

مكتبة configmypy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية configmypy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFIGMYPY_FUNCS = {
    "مكتبة_ارجبارس_إعداد_ارجبارس_إعداد": "configmypy.argparse_config.ArgparseConfig",
    "مكتبة_ارجبارس_إعداد_ارجبارس_إعداد_اقرأ_كونف": "configmypy.argparse_config.ArgparseConfig.read_conf",
    "مكتبة_بونتش_بونتش": "configmypy.bunch.Bunch",
    "مكتبة_بونتش_بونتش_حدّث": "configmypy.bunch.Bunch.update",
    "مكتبة_بيبيلين_إعداد_إعداد_بيبيلين": "configmypy.pipeline_config.ConfigPipeline",
    "مكتبة_بيبيلين_إعداد_إعداد_بيبيلين_اقرأ_كونف": "configmypy.pipeline_config.ConfigPipeline.read_conf",
    "مكتبة_بيبيلين_إعداد_إعداد_بيبيلين_سجل": "configmypy.pipeline_config.ConfigPipeline.log",
    "مكتبة_نوع_ينفيرينك_نوع_ينفيرينسير": "configmypy.type_inference.TypeInferencer",
    "مكتبة_نوع_ينفيرينك_يتيرابل_هيلبير": "configmypy.type_inference.iterable_helper",
    "مكتبة_نوع_ينفيرينك_ينفير_بولين": "configmypy.type_inference.infer_boolean",
    "مكتبة_نوع_ينفيرينك_ينفير_نص": "configmypy.type_inference.infer_str",
    "مكتبة_نوع_ينفيرينك_ينفير_نوميريك": "configmypy.type_inference.infer_numeric",
    "مكتبة_نوع_ينفيرينك_ينفير_يتيرابل": "configmypy.type_inference.infer_iterable",
    "مكتبة_وتيلس_تكرار_نيستيد_قاموس_فلات": "configmypy.utils.iter_nested_dict_flat",
    "مكتبة_وتيلس_حدّث_نيستيد_قاموس_فروم_فلات": "configmypy.utils.update_nested_dict_from_flat",
    "مكتبة_يامل_إعداد_يامل_إعداد": "configmypy.yaml_config.YamlConfig",
    "مكتبة_يامل_إعداد_يامل_إعداد_اقرأ_كونف": "configmypy.yaml_config.YamlConfig.read_conf",
}

CONFIGMYPY_CONSTS = {
}

IMPORT_MODULES = ['configmypy', 'configmypy.argparse_config', 'configmypy.bunch', 'configmypy.pipeline_config', 'configmypy.type_inference', 'configmypy.utils', 'configmypy.yaml_config']
IMPORT_CHECK = r"(?<![\w.])(?:configmypy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFIGMYPY_HELP = [
    "# configmypy - مكتبة configmypy للغة APL",
]

_CONFIGMYPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _configmypy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFIGMYPY_CONSTS:
        return CONFIGMYPY_CONSTS[word]
    if word in CONFIGMYPY_FUNCS:
        return CONFIGMYPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFIGMYPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFIGMYPY_TOKEN.sub(_configmypy_replace, text)
