# مكتبة geonamescache للغة APL

مكتبة geonamescache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `geonamescache`.

## التثبيت

```
عمار مكتبة تحميل geonamescache
```

أو من داخل مشروعك:

```apl
استورد geonamescache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `geonamescache`، فلازم تكون متسطبة:

```
pip install geonamescache
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 20، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيوناميسكاتش_أنواع_B_بوكس` | `geonamescache.types.BBox` | دالة |
| `جيوناميسكاتش_أنواع_US_حالة` | `geonamescache.types.USState` | دالة |
| `جيوناميسكاتش_أنواع_US_كاونتي` | `geonamescache.types.USCounty` | دالة |
| `جيوناميسكاتش_أنواع_سيتي` | `geonamescache.types.City` | دالة |
| `جيوناميسكاتش_أنواع_كاونتري` | `geonamescache.types.Country` | دالة |
| `جيوناميسكاتش_أنواع_كونتينينت` | `geonamescache.types.Continent` | دالة |
| `جيوناميسكاتش_أنواع_كونتينينت_التيرنات_اسم` | `geonamescache.types.ContinentAlternateName` | دالة |
| `جيوناميسكاتش_أنواع_وقت_زون` | `geonamescache.types.TimeZone` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة` | `geonamescache.GeonamesCache` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_داتاسيت_حسب_مفتاح` | `geonamescache.GeonamesCache.get_dataset_by_key` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_سيتيس` | `geonamescache.GeonamesCache.get_cities` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_سيتيس_حسب_اسم` | `geonamescache.GeonamesCache.get_cities_by_name` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_كاونتريس` | `geonamescache.GeonamesCache.get_countries` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_كاونتريس_حسب_ناميس` | `geonamescache.GeonamesCache.get_countries_by_names` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_كونتينينتس` | `geonamescache.GeonamesCache.get_continents` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_وس_ستاتيس` | `geonamescache.GeonamesCache.get_us_states` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_وس_ستاتيس_حسب_ناميس` | `geonamescache.GeonamesCache.get_us_states_by_names` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_جلب_وس_كاونتيس` | `geonamescache.GeonamesCache.get_us_counties` | دالة |
| `جيوناميسكاتش_جيوناميس_ذاكرة_مؤقتة_سيرتش_سيتيس` | `geonamescache.GeonamesCache.search_cities` | دالة |
| `جيوناميسكاتش_مابيرس_كاونتري` | `geonamescache.mappers.country` | دالة |
