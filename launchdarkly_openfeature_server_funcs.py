"""مولّد تلقائياً — مكتبة launchdarkly_openfeature_server لـ APL.

مكتبة ld_openfeature للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ld_openfeature، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAUNCHDARKLY_OPENFEATURE_SERVER_FUNCS = {
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير": "ld_openfeature.provider.LaunchDarklyProvider",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_تراك": "ld_openfeature.provider.LaunchDarklyProvider.track",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_جلب_بروفيدير_هوكس": "ld_openfeature.provider.LaunchDarklyProvider.get_provider_hooks",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_جلب_ميتاداتا": "ld_openfeature.provider.LaunchDarklyProvider.get_metadata",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_ريسولف_بولين_ديتيلس": "ld_openfeature.provider.LaunchDarklyProvider.resolve_boolean_details",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_ريسولف_عشري_ديتيلس": "ld_openfeature.provider.LaunchDarklyProvider.resolve_float_details",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_ريسولف_نص_ديتيلس": "ld_openfeature.provider.LaunchDarklyProvider.resolve_string_details",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_ريسولف_وبجيكت_ديتيلس": "ld_openfeature.provider.LaunchDarklyProvider.resolve_object_details",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_ريسولف_ينتيجير_ديتيلس": "ld_openfeature.provider.LaunchDarklyProvider.resolve_integer_details",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_شوتدون": "ld_openfeature.provider.LaunchDarklyProvider.shutdown",
    "لد_وبينفيتور_بروفيدير_لاونتش_داركلي_بروفيدير_ينيتياليز": "ld_openfeature.provider.LaunchDarklyProvider.initialize",
}

LAUNCHDARKLY_OPENFEATURE_SERVER_CONSTS = {
    "لد_وبينفيتور_بروفيدير_غلاف_NAME": "ld_openfeature.provider.WRAPPER_NAME",
    "لد_وبينفيتور_بروفيدير_فيرسيون": "ld_openfeature.provider.VERSION",
    "لد_وبينفيتور_فيرسيون_فيرسيون": "ld_openfeature.version.VERSION",
}

IMPORT_MODULES = ['ld_openfeature', 'ld_openfeature.provider', 'ld_openfeature.version']
IMPORT_CHECK = r"(?<![\w.])(?:ld_openfeature)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAUNCHDARKLY_OPENFEATURE_SERVER_HELP = [
    "# launchdarkly_openfeature_server - مكتبة ld_openfeature للغة APL",
]

_LAUNCHDARKLY_OPENFEATURE_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _launchdarkly_openfeature_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAUNCHDARKLY_OPENFEATURE_SERVER_CONSTS:
        return LAUNCHDARKLY_OPENFEATURE_SERVER_CONSTS[word]
    if word in LAUNCHDARKLY_OPENFEATURE_SERVER_FUNCS:
        return LAUNCHDARKLY_OPENFEATURE_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAUNCHDARKLY_OPENFEATURE_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAUNCHDARKLY_OPENFEATURE_SERVER_TOKEN.sub(_launchdarkly_openfeature_server_replace, text)
