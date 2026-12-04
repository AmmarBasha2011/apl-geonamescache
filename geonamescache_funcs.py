"""مولّد تلقائياً — مكتبة geonamescache لـ APL.

مكتبة geonamescache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geonamescache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEONAMESCACHE_FUNCS = {
    "جيوناميسكاتش_أنواع_B_بوكس": "geonamescache.types.BBox",
    "جيوناميسكاتش_أنواع_US_حالة": "geonamescache.types.USState",
    "جيوناميسكاتش_أنواع_US_كاونتي": "geonamescache.types.USCounty",
    "جيوناميسكاتش_أنواع_سيتي": "geonamescache.types.City",
    "جيوناميسكاتش_أنواع_كاونتري": "geonamescache.types.Country",
    "جيوناميسكاتش_أنواع_كونتينينت": "geonamescache.types.Continent",
    "جيوناميسكاتش_أنواع_كونتينينت_التيرنات_اسم": "geonamescache.types.ContinentAlternateName",
    "جيوناميسكاتش_أنواع_وقت_زون": "geonamescache.types.TimeZone",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة": "geonamescache.GeonamesCache",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_داتاسيت_حسب_مفتاح": "geonamescache.GeonamesCache.get_dataset_by_key",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_سيتيس": "geonamescache.GeonamesCache.get_cities",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_سيتيس_حسب_اسم": "geonamescache.GeonamesCache.get_cities_by_name",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_كاونتريس": "geonamescache.GeonamesCache.get_countries",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_كاونتريس_حسب_ناميس": "geonamescache.GeonamesCache.get_countries_by_names",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_كونتينينتس": "geonamescache.GeonamesCache.get_continents",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_وس_ستاتيس": "geonamescache.GeonamesCache.get_us_states",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_وس_ستاتيس_حسب_ناميس": "geonamescache.GeonamesCache.get_us_states_by_names",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_وس_كاونتيس": "geonamescache.GeonamesCache.get_us_counties",
    "جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_سيرتش_سيتيس": "geonamescache.GeonamesCache.search_cities",
    "جيوناميسكاتش_مابيرس_كاونتري": "geonamescache.mappers.country",
}

GEONAMESCACHE_CONSTS = {
}

IMPORT_MODULES = ['geonamescache', 'geonamescache.mappers', 'geonamescache.types']
IMPORT_CHECK = r"(?<![\w.])(?:geonamescache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEONAMESCACHE_HELP = [
    "# geonamescache - مكتبة geonamescache للغة APL",
]

_GEONAMESCACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geonamescache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEONAMESCACHE_CONSTS:
        return GEONAMESCACHE_CONSTS[word]
    if word in GEONAMESCACHE_FUNCS:
        return GEONAMESCACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEONAMESCACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEONAMESCACHE_TOKEN.sub(_geonamescache_replace, text)
