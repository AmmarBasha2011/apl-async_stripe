"""مولّد تلقائياً — مكتبة async_stripe لـ APL.

مكتبة async_stripe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية async_stripe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNC_STRIPE_FUNCS = {
    "اسينك_ستريب_ابي_ريساورسيس_ابليكاتيون_في_ريفوند_ريتريف_باتش": "async_stripe.api_resources.application_fee_refund.retrieve_patch",
    "اسينك_ستريب_ابي_ريساورسيس_اكاونت_ريتريف_باتش": "async_stripe.api_resources.account.retrieve_patch",
    "اسينك_ستريب_ابي_ريساورسيس_بانك_اكاونت_ريتريف_باتش": "async_stripe.api_resources.bank_account.retrieve_patch",
    "اسينك_ستريب_ابي_ريساورسيس_بانك_اكاونت_موديفي_باتش": "async_stripe.api_resources.bank_account.modify_patch",
    "اسينك_ستريب_ابي_ريساورسيس_بيرسون_ريتريف_باتش": "async_stripe.api_resources.person.retrieve_patch",
    "اسينك_ستريب_ابي_ريساورسيس_بيرسون_موديفي_باتش": "async_stripe.api_resources.person.modify_patch",
    "اسينك_ستريب_ابي_ريساورسيس_تشارج_مارك_اس_ساف_باتش": "async_stripe.api_resources.charge.mark_as_safe_patch",
    "اسينك_ستريب_ابي_ريساورسيس_تشارج_مارك_اس_فراودولينت_باتش": "async_stripe.api_resources.charge.mark_as_fraudulent_patch",
    "اسينك_ستريب_ابي_ريساورسيس_ريفيرسال_ريتريف_باتش": "async_stripe.api_resources.reversal.retrieve_patch",
    "اسينك_ستريب_ابي_ريساورسيس_ريفيرسال_موديفي_باتش": "async_stripe.api_resources.reversal.modify_patch",
    "اسينك_ستريب_ابي_ريساورسيس_ساورك_ديتاتش_باتش": "async_stripe.api_resources.source.detach_patch",
    "اسينك_ستريب_ابي_ريساورسيس_سيرتش_نتيجة_وبجيكت_التالي_سيرتش_نتيجة_باج_باتش": "async_stripe.api_resources.search_result_object.next_search_result_page_patch",
    "اسينك_ستريب_ابي_ريساورسيس_سيرتش_نتيجة_وبجيكت_اوتو_باجينج_تكرار_باتش": "async_stripe.api_resources.search_result_object.auto_paging_iter_patch",
    "اسينك_ستريب_ابي_ريساورسيس_قائمة_وبجيكت_التالي_باج_باتش": "async_stripe.api_resources.list_object.next_page_patch",
    "اسينك_ستريب_ابي_ريساورسيس_قائمة_وبجيكت_اوتو_باجينج_تكرار_باتش": "async_stripe.api_resources.list_object.auto_paging_iter_patch",
    "اسينك_ستريب_ابي_ريساورسيس_قائمة_وبجيكت_بريفياوس_باج_باتش": "async_stripe.api_resources.list_object.previous_page_patch",
    "اسينك_ستريب_ابي_ريساورسيس_كابابيليتي_ريتريف_باتش": "async_stripe.api_resources.capability.retrieve_patch",
    "اسينك_ستريب_ابي_ريساورسيس_كابابيليتي_موديفي_باتش": "async_stripe.api_resources.capability.modify_patch",
    "اسينك_ستريب_ابي_ريساورسيس_كارد_ريتريف_باتش": "async_stripe.api_resources.card.retrieve_patch",
    "اسينك_ستريب_ابي_ريساورسيس_كارد_موديفي_باتش": "async_stripe.api_resources.card.modify_patch",
    "اسينك_ستريب_ابي_ريساورسيس_مجرد_ابي_ريساورك_ريتريف_باتش": "async_stripe.api_resources.abstract.api_resource.retrieve_patch",
    "اسينك_ستريب_ابي_ريساورسيس_مجرد_كوستوم_ميثود_باتش_كوستوم_ميثودس": "async_stripe.api_resources.abstract.custom_method.patch_custom_methods",
    "اسينك_ستريب_ابي_ريساورسيس_مجرد_ليستابل_ابي_ريساورك_اوتو_باجينج_تكرار_باتش": "async_stripe.api_resources.abstract.listable_api_resource.auto_paging_iter_patch",
    "اسينك_ستريب_ابي_ريساورسيس_مجرد_ليستابل_ابي_ريساورك_قائمة_باتش": "async_stripe.api_resources.abstract.listable_api_resource.list_patch",
    "اسينك_ستريب_ابي_ريساورسيس_مجرد_نيستيد_ريساورك_كلاس_ميثودس_باتش_نيستيد_ريساورسيس": "async_stripe.api_resources.abstract.nested_resource_class_methods.patch_nested_resources",
    "اسينك_ستريب_ابي_ريساورسيس_مجرد_وبداتيبل_ابي_ريساورك_ساف_باتش": "async_stripe.api_resources.abstract.updateable_api_resource.save_patch",
    "اسينك_ستريب_ابي_ريساورسيس_ملف_إنشاء_باتش": "async_stripe.api_resources.file.create_patch",
    "اسينك_ستريب_ابي_ريساورسيس_وساج_ريكورد_إنشاء_باتش": "async_stripe.api_resources.usage_record.create_patch",
    "اسينك_ستريب_ابي_ريساورسيس_يفيرمال_مفتاح_إنشاء_باتش": "async_stripe.api_resources.ephermal_key.create_patch",
    "اسينك_ستريب_ابي_ريكويستور_ريكويست_باتش": "async_stripe.api_requestor.request_patch",
    "اسينك_ستريب_ابي_ريكويستور_ريكويست_تدفق_باتش": "async_stripe.api_requestor.request_stream_patch",
    "اسينك_ستريب_ابي_ريكويستور_ريكويست_راو_باتش": "async_stripe.api_requestor.request_raw_patch",
    "اسينك_ستريب_ابي_ريكويستور_ينيت_باتش": "async_stripe.api_requestor.init_patch",
    "اسينك_ستريب_ستريب_وبجيكت_ريكويست_تدفق_باتش": "async_stripe.stripe_object.request_stream_patch",
    "اسينك_ستريب_هتب_كلينت_تورنادو_اسينك_HTTP_كلينت": "async_stripe.http_client.TornadoAsyncHTTPClient",
    "اسينك_ستريب_هتب_كلينت_تورنادو_اسينك_HTTP_كلينت_أغلق": "async_stripe.http_client.TornadoAsyncHTTPClient.close",
    "اسينك_ستريب_هتب_كلينت_تورنادو_اسينك_HTTP_كلينت_ريكويست": "async_stripe.http_client.TornadoAsyncHTTPClient.request",
    "اسينك_ستريب_هتب_كلينت_تورنادو_اسينك_HTTP_كلينت_ريكويست_تدفق": "async_stripe.http_client.TornadoAsyncHTTPClient.request_stream",
    "اسينك_ستريب_هتب_كلينت_تورنادو_اسينك_HTTP_كلينت_ريكويست_تدفق_ويث_ريتريس": "async_stripe.http_client.TornadoAsyncHTTPClient.request_stream_with_retries",
    "اسينك_ستريب_هتب_كلينت_تورنادو_اسينك_HTTP_كلينت_ريكويست_ويث_ريتريس": "async_stripe.http_client.TornadoAsyncHTTPClient.request_with_retries",
    "اسينك_ستريب_هتب_كلينت_جديد_افتراضي_هتب_كلينت": "async_stripe.http_client.new_default_http_client",
    "اسينك_ستريب_وث_توكين_باتش": "async_stripe.oauth.token_patch",
    "اسينك_ستريب_وث_ديوثوريز_باتش": "async_stripe.oauth.deauthorize_patch",
}

ASYNC_STRIPE_CONSTS = {
}

IMPORT_MODULES = ['async_stripe', 'async_stripe.api_requestor', 'async_stripe.api_resources.abstract.api_resource', 'async_stripe.api_resources.abstract.custom_method', 'async_stripe.api_resources.abstract.listable_api_resource', 'async_stripe.api_resources.abstract.nested_resource_class_methods', 'async_stripe.api_resources.abstract.updateable_api_resource', 'async_stripe.api_resources.account', 'async_stripe.api_resources.application_fee_refund', 'async_stripe.api_resources.bank_account', 'async_stripe.api_resources.capability', 'async_stripe.api_resources.card', 'async_stripe.api_resources.charge', 'async_stripe.api_resources.ephermal_key', 'async_stripe.api_resources.file', 'async_stripe.api_resources.list_object', 'async_stripe.api_resources.person', 'async_stripe.api_resources.reversal', 'async_stripe.api_resources.search_result_object', 'async_stripe.api_resources.source', 'async_stripe.api_resources.usage_record', 'async_stripe.http_client', 'async_stripe.oauth', 'async_stripe.stripe_object']
IMPORT_CHECK = r"(?<![\w.])(?:async_stripe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNC_STRIPE_HELP = [
    "# async_stripe - مكتبة async_stripe للغة APL",
]

_ASYNC_STRIPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _async_stripe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNC_STRIPE_CONSTS:
        return ASYNC_STRIPE_CONSTS[word]
    if word in ASYNC_STRIPE_FUNCS:
        return ASYNC_STRIPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNC_STRIPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNC_STRIPE_TOKEN.sub(_async_stripe_replace, text)
