"""مولّد تلقائياً — مكتبة atlasclient لـ APL.

مكتبة atlasclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية atlasclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ATLASCLIENT_FUNCS = {
    "اتلاسكلينت_أساس_بولابل_ميكسين": "atlasclient.base.PollableMixin",
    "اتلاسكلينت_أساس_بولابل_ميكسين_انتظار": "atlasclient.base.PollableMixin.wait",
    "اتلاسكلينت_أساس_جينيراتيد_يدينتيفير_ميكسين": "atlasclient.base.GeneratedIdentifierMixin",
    "اتلاسكلينت_أساس_ديبيندينت_موديل": "atlasclient.base.DependentModel",
    "اتلاسكلينت_أساس_ديبيندينت_موديل_كوليكتيون": "atlasclient.base.DependentModelCollection",
    "اتلاسكلينت_أساس_ديبيندينت_موديل_كوليكتيون_ينفلات": "atlasclient.base.DependentModelCollection.inflate",
    "اتلاسكلينت_أساس_ديبيندينت_موديل_ينفلات": "atlasclient.base.DependentModel.inflate",
    "اتلاسكلينت_أساس_كويريابل_موديل": "atlasclient.base.QueryableModel",
    "اتلاسكلينت_أساس_كويريابل_موديل_إنشاء": "atlasclient.base.QueryableModel.create",
    "اتلاسكلينت_أساس_كويريابل_موديل_احذف": "atlasclient.base.QueryableModel.delete",
    "اتلاسكلينت_أساس_كويريابل_موديل_انتظار": "atlasclient.base.QueryableModel.wait",
    "اتلاسكلينت_أساس_كويريابل_موديل_حدّث": "atlasclient.base.QueryableModel.update",
    "اتلاسكلينت_أساس_كويريابل_موديل_حمّل": "atlasclient.base.QueryableModel.load",
    "اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون": "atlasclient.base.QueryableModelCollection",
    "اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_إنشاء": "atlasclient.base.QueryableModelCollection.create",
    "اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_احذف": "atlasclient.base.QueryableModelCollection.delete",
    "اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_انتظار": "atlasclient.base.QueryableModelCollection.wait",
    "اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_تشيك_فيرسيون": "atlasclient.base.QueryableModelCollection.check_version",
    "اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_حدّث": "atlasclient.base.QueryableModelCollection.update",
    "اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_حمّل": "atlasclient.base.QueryableModelCollection.load",
    "اتلاسكلينت_أساس_كويريابل_موديل_كوليكتيون_ينفلات": "atlasclient.base.QueryableModelCollection.inflate",
    "اتلاسكلينت_أساس_كويريابل_موديل_ينتيتيس_ويث_ريلاتيونشيبس": "atlasclient.base.QueryableModel.entities_with_relationships",
    "اتلاسكلينت_أساس_كويريابل_موديل_ينفلات": "atlasclient.base.QueryableModel.inflate",
    "اتلاسكلينت_أساس_موديل": "atlasclient.base.Model",
    "اتلاسكلينت_أساس_موديل_إلى_جسون_قاموس": "atlasclient.base.Model.to_json_dict",
    "اتلاسكلينت_أساس_موديل_إلى_قاموس": "atlasclient.base.Model.to_dict",
    "اتلاسكلينت_أساس_موديل_انتظار": "atlasclient.base.Model.wait",
    "اتلاسكلينت_أساس_موديل_ريفريش": "atlasclient.base.Model.refresh",
    "اتلاسكلينت_أساس_موديل_كوليكتيون": "atlasclient.base.ModelCollection",
    "اتلاسكلينت_أساس_موديل_كوليكتيون_إلى_قاموس": "atlasclient.base.ModelCollection.to_dict",
    "اتلاسكلينت_أساس_موديل_كوليكتيون_احذف": "atlasclient.base.ModelCollection.remove",
    "اتلاسكلينت_أساس_موديل_كوليكتيون_التالي": "atlasclient.base.ModelCollection.next",
    "اتلاسكلينت_أساس_موديل_كوليكتيون_انتظار": "atlasclient.base.ModelCollection.wait",
    "اتلاسكلينت_أساس_موديل_كوليكتيون_ريفريش": "atlasclient.base.ModelCollection.refresh",
    "اتلاسكلينت_أساس_موديل_كوليكتيون_ينفلات": "atlasclient.base.ModelCollection.inflate",
    "اتلاسكلينت_أساس_موديل_ينفلات": "atlasclient.base.Model.inflate",
    "اتلاسكلينت_كلينت_اتلاس": "atlasclient.client.Atlas",
    "اتلاسكلينت_كلينت_اتلاس_تشيك_فيرسيون": "atlasclient.client.Atlas.check_version",
    "اتلاسكلينت_كلينت_اتلاس_جسون_ينكودير": "atlasclient.client.AtlasJsonEncoder",
    "اتلاسكلينت_كلينت_اتلاس_جسون_ينكودير_افتراضي": "atlasclient.client.AtlasJsonEncoder.default",
    "اتلاسكلينت_كلينت_هتب_كلينت": "atlasclient.client.HttpClient",
    "اتلاسكلينت_كلينت_هتب_كلينت_ريكويست": "atlasclient.client.HttpClient.request",
    "اتلاسكلينت_موديلس_اتريبوت_ديف": "atlasclient.models.AttributeDef",
    "اتلاسكلينت_موديلس_اتريبوت_ديف_كوليكتيون": "atlasclient.models.AttributeDefCollection",
    "اتلاسكلينت_موديلس_ادمين_ميتريكس": "atlasclient.models.AdminMetrics",
    "اتلاسكلينت_موديلس_ادمين_ميتريكس_كوليكتيون": "atlasclient.models.AdminMetricsCollection",
    "اتلاسكلينت_موديلس_ادمين_ميتريكس_كوليكتيون_حمّل": "atlasclient.models.AdminMetricsCollection.load",
    "اتلاسكلينت_موديلس_ريلاتيونشيب": "atlasclient.models.Relationship",
    "اتلاسكلينت_موديلس_ريلاتيونشيب_إنشاء": "atlasclient.models.Relationship.create",
    "اتلاسكلينت_موديلس_ريلاتيونشيب_جويد": "atlasclient.models.RelationshipGuid",
    "اتلاسكلينت_موديلس_ريلاتيونشيب_جويد_إنشاء": "atlasclient.models.RelationshipGuid.create",
    "اتلاسكلينت_موديلس_ريلاتيونشيب_جويد_حدّث": "atlasclient.models.RelationshipGuid.update",
    "اتلاسكلينت_موديلس_ريلاتيونشيب_حدّث": "atlasclient.models.Relationship.update",
    "اتلاسكلينت_موديلس_ريلاتيونشيب_ديف_اسم": "atlasclient.models.RelationshipDefName",
    "اتلاسكلينت_موديلس_ريلاتيونشيب_ديف_جويد": "atlasclient.models.RelationshipDefGuid",
    "اتلاسكلينت_موديلس_ريلاتيونشيب_كوليكتيون": "atlasclient.models.RelationshipCollection",
    "اتلاسكلينت_موديلس_ستروكت_ديف": "atlasclient.models.StructDef",
    "اتلاسكلينت_موديلس_ستروكت_ديف_اسم": "atlasclient.models.StructDefName",
    "اتلاسكلينت_موديلس_ستروكت_ديف_جويد": "atlasclient.models.StructDefGuid",
    "اتلاسكلينت_موديلس_ستروكت_ديف_كوليكتيون": "atlasclient.models.StructDefCollection",
    "اتلاسكلينت_موديلس_سيرتش_اتريبوت": "atlasclient.models.SearchAttribute",
    "اتلاسكلينت_موديلس_سيرتش_اتريبوت_كوليكتيون": "atlasclient.models.SearchAttributeCollection",
    "اتلاسكلينت_موديلس_سيرتش_اتريبوت_كوليكتيون_حمّل": "atlasclient.models.SearchAttributeCollection.load",
    "اتلاسكلينت_موديلس_سيرتش_باسيك": "atlasclient.models.SearchBasic",
    "اتلاسكلينت_موديلس_سيرتش_باسيك_إنشاء": "atlasclient.models.SearchBasic.create",
    "اتلاسكلينت_موديلس_سيرتش_باسيك_كوليكتيون": "atlasclient.models.SearchBasicCollection",
    "اتلاسكلينت_موديلس_سيرتش_باسيك_كوليكتيون_حمّل": "atlasclient.models.SearchBasicCollection.load",
    "اتلاسكلينت_موديلس_سيرتش_دسل": "atlasclient.models.SearchDsl",
    "اتلاسكلينت_موديلس_سيرتش_دسل_سطّح_اترس": "atlasclient.models.SearchDsl.flatten_attrs",
    "اتلاسكلينت_موديلس_سيرتش_دسل_كوليكتيون": "atlasclient.models.SearchDslCollection",
    "اتلاسكلينت_موديلس_سيرتش_دسل_كوليكتيون_حمّل": "atlasclient.models.SearchDslCollection.load",
    "اتلاسكلينت_موديلس_سيرتش_سافيد": "atlasclient.models.SearchSaved",
    "اتلاسكلينت_موديلس_سيرتش_سافيد_إنشاء": "atlasclient.models.SearchSaved.create",
    "اتلاسكلينت_موديلس_سيرتش_سافيد_حدّث": "atlasclient.models.SearchSaved.update",
    "اتلاسكلينت_موديلس_سيرتش_سافيد_كوليكتيون": "atlasclient.models.SearchSavedCollection",
    "اتلاسكلينت_موديلس_سيرتش_سافيد_كوليكتيون_حمّل": "atlasclient.models.SearchSavedCollection.load",
    "اتلاسكلينت_موديلس_سيرتش_سافيد_ينفلات": "atlasclient.models.SearchSaved.inflate",
    "اتلاسكلينت_موديلس_سيرتش_فولتيكست": "atlasclient.models.SearchFulltext",
    "اتلاسكلينت_موديلس_سيرتش_فولتيكست_كوليكتيون": "atlasclient.models.SearchFulltextCollection",
    "اتلاسكلينت_موديلس_سيرتش_فولتيكست_كوليكتيون_حمّل": "atlasclient.models.SearchFulltextCollection.load",
    "اتلاسكلينت_موديلس_فول_نص_نتيجة": "atlasclient.models.FullTextResult",
    "اتلاسكلينت_موديلس_فول_نص_نتيجة_كوليكتيون": "atlasclient.models.FullTextResultCollection",
    "اتلاسكلينت_موديلس_كلاسيفيكاتيون": "atlasclient.models.Classification",
    "اتلاسكلينت_موديلس_كلاسيفيكاتيون_إنشاء": "atlasclient.models.Classification.create",
    "اتلاسكلينت_موديلس_كلاسيفيكاتيون_حدّث": "atlasclient.models.Classification.update",
    "اتلاسكلينت_موديلس_كلاسيفيكاتيون_ديف": "atlasclient.models.ClassificationDef",
    "اتلاسكلينت_موديلس_كلاسيفيكاتيون_ديف_اسم": "atlasclient.models.ClassificationDefName",
    "اتلاسكلينت_موديلس_كلاسيفيكاتيون_ديف_جويد": "atlasclient.models.ClassificationDefGuid",
    "اتلاسكلينت_موديلس_كلاسيفيكاتيون_ديف_كوليكتيون": "atlasclient.models.ClassificationDefCollection",
    "اتلاسكلينت_موديلس_كلاسيفيكاتيون_عنصر": "atlasclient.models.ClassificationItem",
    "اتلاسكلينت_موديلس_كلاسيفيكاتيون_عنصر_كوليكتيون": "atlasclient.models.ClassificationItemCollection",
    "اتلاسكلينت_موديلس_كونسترينت": "atlasclient.models.Constraint",
    "اتلاسكلينت_موديلس_كونسترينت_كوليكتيون": "atlasclient.models.ConstraintCollection",
    "اتلاسكلينت_موديلس_لينيج_جويد": "atlasclient.models.LineageGuid",
    "اتلاسكلينت_موديلس_لينيج_جويد_ريلاتيون": "atlasclient.models.LineageGuidRelation",
    "اتلاسكلينت_موديلس_لينيج_جويد_ريلاتيون_كوليكتيون": "atlasclient.models.LineageGuidRelationCollection",
    "اتلاسكلينت_موديلس_لينيج_جويد_كوليكتيون": "atlasclient.models.LineageGuidCollection",
    "اتلاسكلينت_موديلس_نوع_ديف": "atlasclient.models.TypeDef",
    "اتلاسكلينت_موديلس_نوع_ديف_احذف": "atlasclient.models.TypeDef.delete",
    "اتلاسكلينت_موديلس_نوع_ديف_اسم": "atlasclient.models.TypeDefName",
    "اتلاسكلينت_موديلس_نوع_ديف_جويد": "atlasclient.models.TypeDefGuid",
    "اتلاسكلينت_موديلس_نوع_ديف_حمّل": "atlasclient.models.TypeDef.load",
    "اتلاسكلينت_موديلس_نوع_ديف_هيدير": "atlasclient.models.TypeDefHeader",
    "اتلاسكلينت_موديلس_نوع_ديف_هيدير_كوليكتيون": "atlasclient.models.TypeDefHeaderCollection",
    "اتلاسكلينت_موديلس_نوع_ديفس": "atlasclient.models.TypeDefs",
    "اتلاسكلينت_موديلس_نوع_ديفس_إنشاء": "atlasclient.models.TypeDefs.create",
    "اتلاسكلينت_موديلس_نوع_ديفس_احذف": "atlasclient.models.TypeDefs.delete",
    "اتلاسكلينت_موديلس_نوع_ديفس_حدّث": "atlasclient.models.TypeDefs.update",
    "اتلاسكلينت_موديلس_نوع_ديفس_حمّل": "atlasclient.models.TypeDefs.load",
    "اتلاسكلينت_موديلس_يليمينت_ديف": "atlasclient.models.ElementDef",
    "اتلاسكلينت_موديلس_يليمينت_ديف_كوليكتيون": "atlasclient.models.ElementDefCollection",
    "اتلاسكلينت_موديلس_ينتيتي": "atlasclient.models.Entity",
    "اتلاسكلينت_موديلس_ينتيتي_بوست": "atlasclient.models.EntityPost",
    "اتلاسكلينت_موديلس_ينتيتي_بوست_احذف": "atlasclient.models.EntityPost.delete",
    "اتلاسكلينت_موديلس_ينتيتي_بوست_حدّث": "atlasclient.models.EntityPost.update",
    "اتلاسكلينت_موديلس_ينتيتي_بوست_كوليكتيون": "atlasclient.models.EntityPostCollection",
    "اتلاسكلينت_موديلس_ينتيتي_بوست_كوليكتيون_إنشاء": "atlasclient.models.EntityPostCollection.create",
    "اتلاسكلينت_موديلس_ينتيتي_بولك": "atlasclient.models.EntityBulk",
    "اتلاسكلينت_موديلس_ينتيتي_بولك_كلاسيفيكاتيون": "atlasclient.models.EntityBulkClassification",
    "اتلاسكلينت_موديلس_ينتيتي_بولك_كلاسيفيكاتيون_إنشاء": "atlasclient.models.EntityBulkClassification.create",
    "اتلاسكلينت_موديلس_ينتيتي_بولك_كوليكتيون": "atlasclient.models.EntityBulkCollection",
    "اتلاسكلينت_موديلس_ينتيتي_بولك_كوليكتيون_إنشاء": "atlasclient.models.EntityBulkCollection.create",
    "اتلاسكلينت_موديلس_ينتيتي_بولك_كوليكتيون_احذف": "atlasclient.models.EntityBulkCollection.delete",
    "اتلاسكلينت_موديلس_ينتيتي_بولك_كوليكتيون_حمّل": "atlasclient.models.EntityBulkCollection.load",
    "اتلاسكلينت_موديلس_ينتيتي_جويد": "atlasclient.models.EntityGuid",
    "اتلاسكلينت_موديلس_ينتيتي_جويد_حدّث": "atlasclient.models.EntityGuid.update",
    "اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون": "atlasclient.models.EntityGuidClassification",
    "اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون_كوليكتيون": "atlasclient.models.EntityGuidClassificationCollection",
    "اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون_كوليكتيون_إنشاء": "atlasclient.models.EntityGuidClassificationCollection.create",
    "اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون_كوليكتيون_حدّث": "atlasclient.models.EntityGuidClassificationCollection.update",
    "اتلاسكلينت_موديلس_ينتيتي_جويد_كلاسيفيكاتيون_كوليكتيون_حمّل": "atlasclient.models.EntityGuidClassificationCollection.load",
    "اتلاسكلينت_موديلس_ينتيتي_ديف": "atlasclient.models.EntityDef",
    "اتلاسكلينت_موديلس_ينتيتي_ديف_اسم": "atlasclient.models.EntityDefName",
    "اتلاسكلينت_موديلس_ينتيتي_ديف_جويد": "atlasclient.models.EntityDefGuid",
    "اتلاسكلينت_موديلس_ينتيتي_ديف_كوليكتيون": "atlasclient.models.EntityDefCollection",
    "اتلاسكلينت_موديلس_ينتيتي_فريد_اتريبوت": "atlasclient.models.EntityUniqueAttribute",
    "اتلاسكلينت_موديلس_ينتيتي_فريد_اتريبوت_كوليكتيون": "atlasclient.models.EntityUniqueAttributeCollection",
    "اتلاسكلينت_موديلس_ينتيتي_كوليكتيون": "atlasclient.models.EntityCollection",
    "اتلاسكلينت_موديلس_ينوم_ديف": "atlasclient.models.EnumDef",
    "اتلاسكلينت_موديلس_ينوم_ديف_اسم": "atlasclient.models.EnumDefName",
    "اتلاسكلينت_موديلس_ينوم_ديف_جويد": "atlasclient.models.EnumDefGuid",
    "اتلاسكلينت_موديلس_ينوم_ديف_كوليكتيون": "atlasclient.models.EnumDefCollection",
    "اتلاسكلينت_وتيلس_بارس_تابل_كواليفيد_اسم": "atlasclient.utils.parse_table_qualified_name",
    "اتلاسكلينت_وتيلس_جينيرات_أساس_ورل": "atlasclient.utils.generate_base_url",
    "اتلاسكلينت_وتيلس_جينيرات_هتب_باسيك_توكين": "atlasclient.utils.generate_http_basic_token",
    "اتلاسكلينت_وتيلس_فيرسيون_صف": "atlasclient.utils.version_tuple",
    "اتلاسكلينت_وتيلس_فيرسيون_نص": "atlasclient.utils.version_str",
    "اتلاسكلينت_وتيلس_ماك_تابل_كواليفيد_اسم": "atlasclient.utils.make_table_qualified_name",
    "اتلاسكلينت_وتيلس_نورماليز_كاميل_كاس": "atlasclient.utils.normalize_camel_case",
    "اتلاسكلينت_وتيلس_نورماليز_ونديرسكور_كاس": "atlasclient.utils.normalize_underscore_case",
    "اتلاسكلينت_يفينتس_بوبليش": "atlasclient.events.publish",
    "اتلاسكلينت_يفينتس_سوبسكريب": "atlasclient.events.subscribe",
    "اتلاسكلينت_يفينتس_يفينتيد": "atlasclient.events.evented",
    "اتلاسكلينت_يكسيبتيونس_باد_ريكويست": "atlasclient.exceptions.BadRequest",
    "اتلاسكلينت_يكسيبتيونس_سيرفير_خطأ": "atlasclient.exceptions.ServerError",
    "اتلاسكلينت_يكسيبتيونس_سيرفير_ونافيلابل": "atlasclient.exceptions.ServerUnavailable",
    "اتلاسكلينت_يكسيبتيونس_فوربيدين": "atlasclient.exceptions.Forbidden",
    "اتلاسكلينت_يكسيبتيونس_فيليد": "atlasclient.exceptions.Failed",
    "اتلاسكلينت_يكسيبتيونس_كلينت_خطأ": "atlasclient.exceptions.ClientError",
    "اتلاسكلينت_يكسيبتيونس_كونفليكت": "atlasclient.exceptions.Conflict",
    "اتلاسكلينت_يكسيبتيونس_معدل_حد_يكسيديد": "atlasclient.exceptions.RateLimitExceeded",
    "اتلاسكلينت_يكسيبتيونس_مهلة": "atlasclient.exceptions.Timeout",
    "اتلاسكلينت_يكسيبتيونس_ميثود_نوت_الويد": "atlasclient.exceptions.MethodNotAllowed",
    "اتلاسكلينت_يكسيبتيونس_ميثود_نوت_يمبليمينتيد": "atlasclient.exceptions.MethodNotImplemented",
    "اتلاسكلينت_يكسيبتيونس_نوت_فاوند": "atlasclient.exceptions.NotFound",
    "اتلاسكلينت_يكسيبتيونس_هاندل_ريسبونس": "atlasclient.exceptions.handle_response",
    "اتلاسكلينت_يكسيبتيونس_هتب_خطأ": "atlasclient.exceptions.HttpError",
    "اتلاسكلينت_يكسيبتيونس_وناوثوريزيد": "atlasclient.exceptions.Unauthorized",
}

ATLASCLIENT_CONSTS = {
    "اتلاسكلينت_وتيلس_افتراضي_DB_كلوستير": "atlasclient.utils.DEFAULT_DB_CLUSTER",
}

IMPORT_MODULES = ['atlasclient', 'atlasclient.base', 'atlasclient.client', 'atlasclient.events', 'atlasclient.exceptions', 'atlasclient.models', 'atlasclient.utils']
IMPORT_CHECK = r"(?<![\w.])(?:atlasclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ATLASCLIENT_HELP = [
    "# atlasclient - مكتبة atlasclient للغة APL",
]

_ATLASCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _atlasclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ATLASCLIENT_CONSTS:
        return ATLASCLIENT_CONSTS[word]
    if word in ATLASCLIENT_FUNCS:
        return ATLASCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ATLASCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ATLASCLIENT_TOKEN.sub(_atlasclient_replace, text)
