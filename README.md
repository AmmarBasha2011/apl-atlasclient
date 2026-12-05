# مكتبة atlasclient للغة APL

مكتبة atlasclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `atlasclient`.

## التثبيت

```
عمار مكتبة تحميل atlasclient
```

أو من داخل مشروعك:

```apl
استورد atlasclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `atlasclient`، فلازم تكون متسطبة:

```
pip install atlasclient
```

## الكلمات اللي بتضيفها

**169 عنصراً عربياً** (الدوال: 168، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اتلاسكلينت_أساس_بولابل_ميكسين` | `atlasclient.base.PollableMixin` | دالة |
| `اتلاسكلينت_أساس_بولابل_ميكسين_انتظار` | `atlasclient.base.PollableMixin.wait` | دالة |
| `اتلاسكلينت_أساس_جينيراتيد_يدينتيفير_ميكسين` | `atlasclient.base.GeneratedIdentifierMixin` | دالة |
| `اتلاسكلينت_أساس_ديبيندينت_موديل` | `atlasclient.base.DependentModel` | دالة |
| `اتلاسكلينت_أساس_ديبيندينت_موديل_كوليكتيون` | `atlasclient.base.DependentModelCollection` | دالة |
| `اتلاسكلينت_أساس_ديبيندينت_موديل_كوليكتيون_ينفلات` | `atlasclient.base.DependentModelCollection.inflate` | دالة |
| `اتلاسكلينت_أساس_ديبيندينت_موديل_ينفلات` | `atlasclient.base.DependentModel.inflate` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل` | `atlasclient.base.QueryableModel` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_إنشاء` | `atlasclient.base.QueryableModel.create` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_احذف` | `atlasclient.base.QueryableModel.delete` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_انتظار` | `atlasclient.base.QueryableModel.wait` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_حدّث` | `atlasclient.base.QueryableModel.update` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_حمّل` | `atlasclient.base.QueryableModel.load` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون` | `atlasclient.base.QueryableModelCollection` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_إنشاء` | `atlasclient.base.QueryableModelCollection.create` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_احذف` | `atlasclient.base.QueryableModelCollection.delete` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_انتظار` | `atlasclient.base.QueryableModelCollection.wait` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_تشيك_فيرسيون` | `atlasclient.base.QueryableModelCollection.check_version` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_حدّث` | `atlasclient.base.QueryableModelCollection.update` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_حمّل` | `atlasclient.base.QueryableModelCollection.load` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_ينفلات` | `atlasclient.base.QueryableModelCollection.inflate` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_ينتيتيس_ويث_ريلاتيونشيبس` | `atlasclient.base.QueryableModel.entities_with_relationships` | دالة |
| `اتلاسكلينت_أساس_كويريابل_موديل_ينفلات` | `atlasclient.base.QueryableModel.inflate` | دالة |
| `اتلاسكلينت_أساس_موديل` | `atlasclient.base.Model` | دالة |
| `اتلاسكلينت_أساس_موديل_إلى_جسون_قاموس` | `atlasclient.base.Model.to_json_dict` | دالة |
| `اتلاسكلينت_أساس_موديل_إلى_قاموس` | `atlasclient.base.Model.to_dict` | دالة |
| `اتلاسكلينت_أساس_موديل_انتظار` | `atlasclient.base.Model.wait` | دالة |
| `اتلاسكلينت_أساس_موديل_ريفريش` | `atlasclient.base.Model.refresh` | دالة |
| `اتلاسكلينت_أساس_موديل_كوليكتيون` | `atlasclient.base.ModelCollection` | دالة |
| `اتلاسكلينت_أساس_موديل_كوليكتيون_إلى_قاموس` | `atlasclient.base.ModelCollection.to_dict` | دالة |
| `اتلاسكلينت_أساس_موديل_كوليكتيون_احذف` | `atlasclient.base.ModelCollection.remove` | دالة |
| `اتلاسكلينت_أساس_موديل_كوليكتيون_التالي` | `atlasclient.base.ModelCollection.next` | دالة |
| `اتلاسكلينت_أساس_موديل_كوليكتيون_انتظار` | `atlasclient.base.ModelCollection.wait` | دالة |
| `اتلاسكلينت_أساس_موديل_كوليكتيون_ريفريش` | `atlasclient.base.ModelCollection.refresh` | دالة |
| `اتلاسكلينت_أساس_موديل_كوليكتيون_ينفلات` | `atlasclient.base.ModelCollection.inflate` | دالة |
| `اتلاسكلينت_أساس_موديل_ينفلات` | `atlasclient.base.Model.inflate` | دالة |
| `اتلاسكلينت_كلينت_اتلاس` | `atlasclient.client.Atlas` | دالة |
| `اتلاسكلينت_كلينت_اتلاس_تشيك_فيرسيون` | `atlasclient.client.Atlas.check_version` | دالة |
| `اتلاسكلينت_كلينت_اتلاس_جسون_ينكودير` | `atlasclient.client.AtlasJsonEncoder` | دالة |
| `اتلاسكلينت_كلينت_اتلاس_جسون_ينكودير_افتراضي` | `atlasclient.client.AtlasJsonEncoder.default` | دالة |
| `اتلاسكلينت_كلينت_هتب_كلينت` | `atlasclient.client.HttpClient` | دالة |
| `اتلاسكلينت_كلينت_هتب_كلينت_ريكويست` | `atlasclient.client.HttpClient.request` | دالة |
| `اتلاسكلينت_موديلس_اتريبوت_ديف` | `atlasclient.models.AttributeDef` | دالة |
| `اتلاسكلينت_موديلس_اتريبوت_ديف_كوليكتيون` | `atlasclient.models.AttributeDefCollection` | دالة |
| `اتلاسكلينت_موديلس_ادمين_ميتريكس` | `atlasclient.models.AdminMetrics` | دالة |
| `اتلاسكلينت_موديلس_ادمين_ميتريكس_كوليكتيون` | `atlasclient.models.AdminMetricsCollection` | دالة |
| `اتلاسكلينت_موديلس_ادمين_ميتريكس_كوليكتيون_حمّل` | `atlasclient.models.AdminMetricsCollection.load` | دالة |
| `اتلاسكلينت_موديلس_ريلاتيونشيب` | `atlasclient.models.Relationship` | دالة |
| `اتلاسكلينت_موديلس_ريلاتيونشيب_إنشاء` | `atlasclient.models.Relationship.create` | دالة |
| `اتلاسكلينت_موديلس_ريلاتيونشيب_جويد` | `atlasclient.models.RelationshipGuid` | دالة |
| `اتلاسكلينت_موديلس_ريلاتيونشيب_جويد_إنشاء` | `atlasclient.models.RelationshipGuid.create` | دالة |
| `اتلاسكلينت_موديلس_ريلاتيونشيب_جويد_حدّث` | `atlasclient.models.RelationshipGuid.update` | دالة |
| `اتلاسكلينت_موديلس_ريلاتيونشيب_حدّث` | `atlasclient.models.Relationship.update` | دالة |
| `اتلاسكلينت_موديلس_ريلاتيونشيب_ديف_اسم` | `atlasclient.models.RelationshipDefName` | دالة |
| `اتلاسكلينت_موديلس_ريلاتيونشيب_ديف_جويد` | `atlasclient.models.RelationshipDefGuid` | دالة |
| `اتلاسكلينت_موديلس_ريلاتيونشيب_كوليكتيون` | `atlasclient.models.RelationshipCollection` | دالة |
| `اتلاسكلينت_موديلس_ستروكت_ديف` | `atlasclient.models.StructDef` | دالة |
| `اتلاسكلينت_موديلس_ستروكت_ديف_اسم` | `atlasclient.models.StructDefName` | دالة |
| `اتلاسكلينت_موديلس_ستروكت_ديف_جويد` | `atlasclient.models.StructDefGuid` | دالة |
| `اتلاسكلينت_موديلس_ستروكت_ديف_كوليكتيون` | `atlasclient.models.StructDefCollection` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_اتريبوت` | `atlasclient.models.SearchAttribute` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_اتريبوت_كوليكتيون` | `atlasclient.models.SearchAttributeCollection` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_اتريبوت_كوليكتيون_حمّل` | `atlasclient.models.SearchAttributeCollection.load` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_باسيك` | `atlasclient.models.SearchBasic` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_باسيك_إنشاء` | `atlasclient.models.SearchBasic.create` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_باسيك_كوليكتيون` | `atlasclient.models.SearchBasicCollection` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_باسيك_كوليكتيون_حمّل` | `atlasclient.models.SearchBasicCollection.load` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_دسل` | `atlasclient.models.SearchDsl` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_دسل_سطّح_اترس` | `atlasclient.models.SearchDsl.flatten_attrs` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_دسل_كوليكتيون` | `atlasclient.models.SearchDslCollection` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_دسل_كوليكتيون_حمّل` | `atlasclient.models.SearchDslCollection.load` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_سافيد` | `atlasclient.models.SearchSaved` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_سافيد_إنشاء` | `atlasclient.models.SearchSaved.create` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_سافيد_حدّث` | `atlasclient.models.SearchSaved.update` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_سافيد_كوليكتيون` | `atlasclient.models.SearchSavedCollection` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_سافيد_كوليكتيون_حمّل` | `atlasclient.models.SearchSavedCollection.load` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_سافيد_ينفلات` | `atlasclient.models.SearchSaved.inflate` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_فولتيكست` | `atlasclient.models.SearchFulltext` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_فولتيكست_كوليكتيون` | `atlasclient.models.SearchFulltextCollection` | دالة |
| `اتلاسكلينت_موديلس_سيرتش_فولتيكست_كوليكتيون_حمّل` | `atlasclient.models.SearchFulltextCollection.load` | دالة |
| `اتلاسكلينت_موديلس_فول_نص_نتيجة` | `atlasclient.models.FullTextResult` | دالة |
| `اتلاسكلينت_موديلس_فول_نص_نتيجة_كوليكتيون` | `atlasclient.models.FullTextResultCollection` | دالة |
| `اتلاسكلينت_موديلس_كلاسيفيكاتيون` | `atlasclient.models.Classification` | دالة |
| `اتلاسكلينت_موديلس_كلاسيفيكاتيون_إنشاء` | `atlasclient.models.Classification.create` | دالة |
| `اتلاسكلينت_موديلس_كلاسيفيكاتيون_حدّث` | `atlasclient.models.Classification.update` | دالة |
| `اتلاسكلينت_موديلس_كلاسيفيكاتيون_ديف` | `atlasclient.models.ClassificationDef` | دالة |
| `اتلاسكلينت_موديلس_كلاسيفيكاتيون_ديف_اسم` | `atlasclient.models.ClassificationDefName` | دالة |
| `اتلاسكلينت_موديلس_كلاسيفيكاتيون_ديف_جويد` | `atlasclient.models.ClassificationDefGuid` | دالة |
| `اتلاسكلينت_موديلس_كلاسيفيكاتيون_ديف_كوليكتيون` | `atlasclient.models.ClassificationDefCollection` | دالة |
| `اتلاسكلينت_موديلس_كلاسيفيكاتيون_عنصر` | `atlasclient.models.ClassificationItem` | دالة |
| `اتلاسكلينت_موديلس_كلاسيفيكاتيون_عنصر_كوليكتيون` | `atlasclient.models.ClassificationItemCollection` | دالة |
| `اتلاسكلينت_موديلس_كونسترينت` | `atlasclient.models.Constraint` | دالة |
| `اتلاسكلينت_موديلس_كونسترينت_كوليكتيون` | `atlasclient.models.ConstraintCollection` | دالة |
| `اتلاسكلينت_موديلس_لينيج_جويد` | `atlasclient.models.LineageGuid` | دالة |
| `اتلاسكلينت_موديلس_لينيج_جويد_ريلاتيون` | `atlasclient.models.LineageGuidRelation` | دالة |
| `اتلاسكلينت_موديلس_لينيج_جويد_ريلاتيون_كوليكتيون` | `atlasclient.models.LineageGuidRelationCollection` | دالة |
| `اتلاسكلينت_موديلس_لينيج_جويد_كوليكتيون` | `atlasclient.models.LineageGuidCollection` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديف` | `atlasclient.models.TypeDef` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديف_احذف` | `atlasclient.models.TypeDef.delete` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديف_اسم` | `atlasclient.models.TypeDefName` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديف_جويد` | `atlasclient.models.TypeDefGuid` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديف_حمّل` | `atlasclient.models.TypeDef.load` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديف_هيدير` | `atlasclient.models.TypeDefHeader` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديف_هيدير_كوليكتيون` | `atlasclient.models.TypeDefHeaderCollection` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديفس` | `atlasclient.models.TypeDefs` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديفس_إنشاء` | `atlasclient.models.TypeDefs.create` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديفس_احذف` | `atlasclient.models.TypeDefs.delete` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديفس_حدّث` | `atlasclient.models.TypeDefs.update` | دالة |
| `اتلاسكلينت_موديلس_نوع_ديفس_حمّل` | `atlasclient.models.TypeDefs.load` | دالة |
| `اتلاسكلينت_موديلس_يليمينت_ديف` | `atlasclient.models.ElementDef` | دالة |
| `اتلاسكلينت_موديلس_يليمينت_ديف_كوليكتيون` | `atlasclient.models.ElementDefCollection` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي` | `atlasclient.models.Entity` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بوست` | `atlasclient.models.EntityPost` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بوست_احذف` | `atlasclient.models.EntityPost.delete` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بوست_حدّث` | `atlasclient.models.EntityPost.update` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بوست_كوليكتيون` | `atlasclient.models.EntityPostCollection` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بوست_كوليكتيون_إنشاء` | `atlasclient.models.EntityPostCollection.create` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بولك` | `atlasclient.models.EntityBulk` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بولك_كلاسيفيكاتيون` | `atlasclient.models.EntityBulkClassification` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بولك_كلاسيفيكاتيون_إنشاء` | `atlasclient.models.EntityBulkClassification.create` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بولك_كوليكتيون` | `atlasclient.models.EntityBulkCollection` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بولك_كوليكتيون_إنشاء` | `atlasclient.models.EntityBulkCollection.create` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بولك_كوليكتيون_احذف` | `atlasclient.models.EntityBulkCollection.delete` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_بولك_كوليكتيون_حمّل` | `atlasclient.models.EntityBulkCollection.load` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_جويد` | `atlasclient.models.EntityGuid` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_جويد_حدّث` | `atlasclient.models.EntityGuid.update` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون` | `atlasclient.models.EntityGuidClassification` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون_كوليكتيون` | `atlasclient.models.EntityGuidClassificationCollection` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون_كوليكتيون_إنشاء` | `atlasclient.models.EntityGuidClassificationCollection.create` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون_كوليكتيون_حدّث` | `atlasclient.models.EntityGuidClassificationCollection.update` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون_كوليكتيون_حمّل` | `atlasclient.models.EntityGuidClassificationCollection.load` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_ديف` | `atlasclient.models.EntityDef` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_ديف_اسم` | `atlasclient.models.EntityDefName` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_ديف_جويد` | `atlasclient.models.EntityDefGuid` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_ديف_كوليكتيون` | `atlasclient.models.EntityDefCollection` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_فريد_اتريبوت` | `atlasclient.models.EntityUniqueAttribute` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_فريد_اتريبوت_كوليكتيون` | `atlasclient.models.EntityUniqueAttributeCollection` | دالة |
| `اتلاسكلينت_موديلس_ينتيتي_كوليكتيون` | `atlasclient.models.EntityCollection` | دالة |
| `اتلاسكلينت_موديلس_ينوم_ديف` | `atlasclient.models.EnumDef` | دالة |
| `اتلاسكلينت_موديلس_ينوم_ديف_اسم` | `atlasclient.models.EnumDefName` | دالة |
| `اتلاسكلينت_موديلس_ينوم_ديف_جويد` | `atlasclient.models.EnumDefGuid` | دالة |
| `اتلاسكلينت_موديلس_ينوم_ديف_كوليكتيون` | `atlasclient.models.EnumDefCollection` | دالة |
| `اتلاسكلينت_وتيلس_بارس_تابل_كواليفيد_اسم` | `atlasclient.utils.parse_table_qualified_name` | دالة |
| `اتلاسكلينت_وتيلس_جينيرات_أساس_ورل` | `atlasclient.utils.generate_base_url` | دالة |
| `اتلاسكلينت_وتيلس_جينيرات_هتب_باسيك_توكين` | `atlasclient.utils.generate_http_basic_token` | دالة |
| `اتلاسكلينت_وتيلس_فيرسيون_صف` | `atlasclient.utils.version_tuple` | دالة |
| `اتلاسكلينت_وتيلس_فيرسيون_نص` | `atlasclient.utils.version_str` | دالة |
| `اتلاسكلينت_وتيلس_ماك_تابل_كواليفيد_اسم` | `atlasclient.utils.make_table_qualified_name` | دالة |
| `اتلاسكلينت_وتيلس_نورماليز_كاميل_كاس` | `atlasclient.utils.normalize_camel_case` | دالة |
| `اتلاسكلينت_وتيلس_نورماليز_ونديرسكور_كاس` | `atlasclient.utils.normalize_underscore_case` | دالة |
| `اتلاسكلينت_يفينتس_بوبليش` | `atlasclient.events.publish` | دالة |
| `اتلاسكلينت_يفينتس_سوبسكريب` | `atlasclient.events.subscribe` | دالة |
| `اتلاسكلينت_يفينتس_يفينتيد` | `atlasclient.events.evented` | دالة |
| `اتلاسكلينت_يكسيبتيونس_باد_ريكويست` | `atlasclient.exceptions.BadRequest` | دالة |
| `اتلاسكلينت_يكسيبتيونس_سيرفير_خطأ` | `atlasclient.exceptions.ServerError` | دالة |
| `اتلاسكلينت_يكسيبتيونس_سيرفير_ونافيلابل` | `atlasclient.exceptions.ServerUnavailable` | دالة |
| `اتلاسكلينت_يكسيبتيونس_فوربيدين` | `atlasclient.exceptions.Forbidden` | دالة |
| `اتلاسكلينت_يكسيبتيونس_فيليد` | `atlasclient.exceptions.Failed` | دالة |
| `اتلاسكلينت_يكسيبتيونس_كلينت_خطأ` | `atlasclient.exceptions.ClientError` | دالة |
| `اتلاسكلينت_يكسيبتيونس_كونفليكت` | `atlasclient.exceptions.Conflict` | دالة |
| `اتلاسكلينت_يكسيبتيونس_معدل_حد_يكسيديد` | `atlasclient.exceptions.RateLimitExceeded` | دالة |
| `اتلاسكلينت_يكسيبتيونس_مهلة` | `atlasclient.exceptions.Timeout` | دالة |
| `اتلاسكلينت_يكسيبتيونس_ميثود_نوت_الويد` | `atlasclient.exceptions.MethodNotAllowed` | دالة |
| `اتلاسكلينت_يكسيبتيونس_ميثود_نوت_يمبليمينتيد` | `atlasclient.exceptions.MethodNotImplemented` | دالة |
| `اتلاسكلينت_يكسيبتيونس_نوت_فاوند` | `atlasclient.exceptions.NotFound` | دالة |
| `اتلاسكلينت_يكسيبتيونس_هاندل_ريسبونس` | `atlasclient.exceptions.handle_response` | دالة |
| `اتلاسكلينت_يكسيبتيونس_هتب_خطأ` | `atlasclient.exceptions.HttpError` | دالة |
| `اتلاسكلينت_يكسيبتيونس_وناوثوريزيد` | `atlasclient.exceptions.Unauthorized` | دالة |
| `اتلاسكلينت_وتيلس_افتراضي_DB_كلوستير` | `atlasclient.utils.DEFAULT_DB_CLUSTER` | ثابت |
