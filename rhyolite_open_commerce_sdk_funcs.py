"""مولّد تلقائياً — مكتبة rhyolite_open_commerce_sdk لـ APL.

مكتبة rhyolite_open_commerce_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rhyolite_open_commerce_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RHYOLITE_OPEN_COMMERCE_SDK_FUNCS = {
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_أضف_عناصر_إلى_كارت": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.add_items_to_cart",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_أضف_عنصر_إلى_كارت": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.add_item_to_cart",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_احذف_عناصر_فروم_كارت": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.remove_items_from_cart",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_احذف_عنصر_فروم_كارت": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.remove_item_from_cart",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_امسح_كارت": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.clear_cart",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_بروسيس_تشيكاوت": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.process_checkout",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_جلب_برانتش_عناصر": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.get_branch_items",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_جلب_برانتشيس": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.get_branches",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_جلب_كاتيجوري_عناصر": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.get_category_items",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_جلب_كاتيجوريس": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.get_categories",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_جلب_ميرتشانت_عناصر": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.get_merchant_items",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_جلب_ميرتشانت_عناصر_حسب_ميد": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.get_merchant_items_by_mid",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_جلب_ينفينتوري_عناصر": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.get_inventory_items",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_فيريفي_كوستومير": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.verify_customer",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_فيريفي_وتب": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.verify_otp",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_كوستومير_سيجنوب": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.customer_signup",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_كوستومير_كارت_عناصر": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.customer_cart_items",
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_ينيتياليز_تشيكاوت": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.initialize_checkout",
    "رهيوليت_افتح_كوميرك_سدك_موديلس_API_ريسبونس": "rhyolite_open_commerce_sdk.models.APIResponse",
    "رهيوليت_افتح_كوميرك_سدك_موديلس_باجيناتيد_ريسبونس": "rhyolite_open_commerce_sdk.models.PaginatedResponse",
    "رهيوليت_افتح_كوميرك_سدك_موديلس_برانتش": "rhyolite_open_commerce_sdk.models.Branch",
    "رهيوليت_افتح_كوميرك_سدك_موديلس_ضرب_اتريبوت": "rhyolite_open_commerce_sdk.models.ProductAttribute",
    "رهيوليت_افتح_كوميرك_سدك_موديلس_كاتيجوري": "rhyolite_open_commerce_sdk.models.Category",
    "رهيوليت_افتح_كوميرك_سدك_موديلس_كارت_عنصر": "rhyolite_open_commerce_sdk.models.CartItem",
    "رهيوليت_افتح_كوميرك_سدك_موديلس_ينفينتوري": "rhyolite_open_commerce_sdk.models.Inventory",
}

RHYOLITE_OPEN_COMMERCE_SDK_CONSTS = {
    "رهيوليت_افتح_كوميرك_سدك_كلينت_رهيوليت_افتح_كوميرك_BASE_URL": "rhyolite_open_commerce_sdk.client.RhyoliteOpenCommerce.BASE_URL",
}

IMPORT_MODULES = ['rhyolite_open_commerce_sdk', 'rhyolite_open_commerce_sdk.client', 'rhyolite_open_commerce_sdk.models']
IMPORT_CHECK = r"(?<![\w.])(?:rhyolite_open_commerce_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RHYOLITE_OPEN_COMMERCE_SDK_HELP = [
    "# rhyolite_open_commerce_sdk - مكتبة rhyolite_open_commerce_sdk للغة APL",
]

_RHYOLITE_OPEN_COMMERCE_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rhyolite_open_commerce_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RHYOLITE_OPEN_COMMERCE_SDK_CONSTS:
        return RHYOLITE_OPEN_COMMERCE_SDK_CONSTS[word]
    if word in RHYOLITE_OPEN_COMMERCE_SDK_FUNCS:
        return RHYOLITE_OPEN_COMMERCE_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RHYOLITE_OPEN_COMMERCE_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RHYOLITE_OPEN_COMMERCE_SDK_TOKEN.sub(_rhyolite_open_commerce_sdk_replace, text)
