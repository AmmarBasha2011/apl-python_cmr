"""مولّد تلقائياً — مكتبة python_cmr لـ APL.

مكتبة cmr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cmr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_CMR_FUNCS = {
    "كمر_كويريس_تول_سيرفيك_فاريابل_أساس_كويري": "cmr.queries.ToolServiceVariableBaseQuery",
    "كمر_كويريس_تول_سيرفيك_فاريابل_أساس_كويري_اسم": "cmr.queries.ToolServiceVariableBaseQuery.name",
    "كمر_كويريس_تول_سيرفيك_فاريابل_أساس_كويري_جلب": "cmr.queries.ToolServiceVariableBaseQuery.get",
    "كمر_كويريس_تول_سيرفيك_فاريابل_أساس_كويري_ناتيف_يد": "cmr.queries.ToolServiceVariableBaseQuery.native_id",
    "كمر_كويريس_تول_كويري": "cmr.queries.ToolQuery",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري": "cmr.queries.GranuleCollectionBaseQuery",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_باوندينج_بوكس": "cmr.queries.GranuleCollectionBaseQuery.bounding_box",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_بلاتفورم": "cmr.queries.GranuleCollectionBaseQuery.platform",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_بوليجون": "cmr.queries.GranuleCollectionBaseQuery.polygon",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_بوينت": "cmr.queries.GranuleCollectionBaseQuery.point",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_تيمبورال": "cmr.queries.GranuleCollectionBaseQuery.temporal",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_دونلودابل": "cmr.queries.GranuleCollectionBaseQuery.downloadable",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_ريفيسيون_تاريخ": "cmr.queries.GranuleCollectionBaseQuery.revision_date",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_سطر": "cmr.queries.GranuleCollectionBaseQuery.line",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_سيركل": "cmr.queries.GranuleCollectionBaseQuery.circle",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_شورت_اسم": "cmr.queries.GranuleCollectionBaseQuery.short_name",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_فيرسيون": "cmr.queries.GranuleCollectionBaseQuery.version",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_ونلين_فقط": "cmr.queries.GranuleCollectionBaseQuery.online_only",
    "كمر_كويريس_جرانول_كوليكتيون_أساس_كويري_ينتري_تيتل": "cmr.queries.GranuleCollectionBaseQuery.entry_title",
    "كمر_كويريس_جرانول_كويري": "cmr.queries.GranuleQuery",
    "كمر_كويريس_جرانول_كويري_جرانول_ور": "cmr.queries.GranuleQuery.granule_ur",
    "كمر_كويريس_جرانول_كويري_رتّب_مفتاح": "cmr.queries.GranuleQuery.sort_key",
    "كمر_كويريس_جرانول_كويري_ريدابل_جرانول_اسم": "cmr.queries.GranuleQuery.readable_granule_name",
    "كمر_كويريس_جرانول_كويري_كلاود_كوفير": "cmr.queries.GranuleQuery.cloud_cover",
    "كمر_كويريس_جرانول_كويري_كوليكتيون_كونسيبت_يد": "cmr.queries.GranuleQuery.collection_concept_id",
    "كمر_كويريس_جرانول_كويري_وربيت_رقم": "cmr.queries.GranuleQuery.orbit_number",
    "كمر_كويريس_جرانول_كويري_ينسترومينت": "cmr.queries.GranuleQuery.instrument",
    "كمر_كويريس_جرانول_كويري_يوم_نيغت_علم": "cmr.queries.GranuleQuery.day_night_flag",
    "كمر_كويريس_سيرفيك_كويري": "cmr.queries.ServiceQuery",
    "كمر_كويريس_فاريابل_كويري": "cmr.queries.VariableQuery",
    "كمر_كويريس_فاريابل_كويري_ينستانك_فورمات": "cmr.queries.VariableQuery.instance_format",
    "كمر_كويريس_كوليكتيون_كويري": "cmr.queries.CollectionQuery",
    "كمر_كويريس_كوليكتيون_كويري_ارتشيف_سينتير": "cmr.queries.CollectionQuery.archive_center",
    "كمر_كويريس_كوليكتيون_كويري_بروسيسينج_ليفيل_يد": "cmr.queries.CollectionQuery.processing_level_id",
    "كمر_كويريس_كوليكتيون_كويري_تول_كونسيبت_يد": "cmr.queries.CollectionQuery.tool_concept_id",
    "كمر_كويريس_كوليكتيون_كويري_سيرفيك_كونسيبت_يد": "cmr.queries.CollectionQuery.service_concept_id",
    "كمر_كويريس_كوليكتيون_كويري_كلاود_هوستيد": "cmr.queries.CollectionQuery.cloud_hosted",
    "كمر_كويريس_كوليكتيون_كويري_كيورد": "cmr.queries.CollectionQuery.keyword",
    "كمر_كويريس_كوليكتيون_كويري_ناتيف_يد": "cmr.queries.CollectionQuery.native_id",
    "كمر_كويريس_كويري": "cmr.queries.Query",
    "كمر_كويريس_كويري_باراميتيرس": "cmr.queries.Query.parameters",
    "كمر_كويريس_كويري_بروفيدير": "cmr.queries.Query.provider",
    "كمر_كويريس_كويري_بيرير_توكين": "cmr.queries.Query.bearer_token",
    "كمر_كويريس_كويري_توكين": "cmr.queries.Query.token",
    "كمر_كويريس_كويري_جلب": "cmr.queries.Query.get",
    "كمر_كويريس_كويري_جلب_كل": "cmr.queries.Query.get_all",
    "كمر_كويريس_كويري_خيار": "cmr.queries.Query.option",
    "كمر_كويريس_كويري_فورمات": "cmr.queries.Query.format",
    "كمر_كويريس_كويري_كونسيبت_يد": "cmr.queries.Query.concept_id",
    "كمر_كويريس_كويري_نمط": "cmr.queries.Query.mode",
    "كمر_كويريس_كويري_هيتس": "cmr.queries.Query.hits",
}

PYTHON_CMR_CONSTS = {
    "كمر_CMR_OPS": "cmr.CMR_OPS",
    "كمر_CMR_SIT": "cmr.CMR_SIT",
    "كمر_CMR_UAT": "cmr.CMR_UAT",
    "كمر_كويريس_CMR_OPS": "cmr.queries.CMR_OPS",
    "كمر_كويريس_CMR_SIT": "cmr.queries.CMR_SIT",
    "كمر_كويريس_CMR_UAT": "cmr.queries.CMR_UAT",
}

IMPORT_MODULES = ['cmr', 'cmr.queries']
IMPORT_CHECK = r"(?<![\w.])(?:cmr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_CMR_HELP = [
    "# python_cmr - مكتبة cmr للغة APL",
]

_PYTHON_CMR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_cmr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_CMR_CONSTS:
        return PYTHON_CMR_CONSTS[word]
    if word in PYTHON_CMR_FUNCS:
        return PYTHON_CMR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_CMR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_CMR_TOKEN.sub(_python_cmr_replace, text)
