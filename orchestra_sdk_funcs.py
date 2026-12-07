"""مولّد تلقائياً — مكتبة orchestra_sdk لـ APL.

مكتبة orchestra_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية orchestra_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ORCHESTRA_SDK_FUNCS = {
    "ورتشيسترا_سدك_تشيك_ينفيرونمينت_فاليدات_ينفيرونمينت": "orchestra_sdk.check_environment.validate_environment",
    "ورتشيسترا_سدك_لينكيد_كونيكتيونس_جلب_لينكيد_كونيكتيون": "orchestra_sdk.linked_connections.get_linked_connection",
    "ورتشيسترا_سدك_لينكيد_كونيكتيونس_قائمة_لينكيد_كونيكتيونس": "orchestra_sdk.linked_connections.list_linked_connections",
    "ورتشيسترا_سدك_لينكيد_كونيكتيونس_لينكيد_كونيكتيون": "orchestra_sdk.linked_connections.LinkedConnection",
    "ورتشيسترا_سدك_لينكيد_كونيكتيونس_لينكيد_كونيكتيون_جلب": "orchestra_sdk.linked_connections.LinkedConnection.get",
    "ورتشيسترا_سدك_هتب_HTTP_كلينت": "orchestra_sdk.http.HTTPClient",
    "ورتشيسترا_سدك_هتب_HTTP_كلينت_ريكويست": "orchestra_sdk.http.HTTPClient.request",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK": "orchestra_sdk.orchestra.OrchestraSDK",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_جلب_لينكيد_كونيكتيون": "orchestra_sdk.orchestra.OrchestraSDK.get_linked_connection",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_حدّث_تاسك": "orchestra_sdk.orchestra.OrchestraSDK.update_task",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_سيند_رونينج_ستاتوس": "orchestra_sdk.orchestra.OrchestraSDK.send_running_status",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_سيند_سوكسيس_ستاتوس": "orchestra_sdk.orchestra.OrchestraSDK.send_success_status",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_سيند_فيليد_ستاتوس": "orchestra_sdk.orchestra.OrchestraSDK.send_failed_status",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_شغّل": "orchestra_sdk.orchestra.OrchestraSDK.run",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_ضبط_اوتبوت": "orchestra_sdk.orchestra.OrchestraSDK.set_output",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_قائمة_لينكيد_كونيكتيونس": "orchestra_sdk.orchestra.OrchestraSDK.list_linked_connections",
    "ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_كونفيجور_اوس_لامبدا_يفينت": "orchestra_sdk.orchestra.OrchestraSDK.configure_aws_lambda_event",
    "ورتشيسترا_سدك_يرورس_لينكيد_كونيكتيون_نوت_فاوند_خطأ": "orchestra_sdk.errors.LinkedConnectionNotFoundError",
    "ورتشيسترا_سدك_يرورس_ميسينج_ينفيرونمينت_مفاتيح_خطأ": "orchestra_sdk.errors.MissingEnvironmentKeysError",
    "ورتشيسترا_سدك_يرورس_نو_ينفيرونمينت_فاريابليس_فاوند_خطأ": "orchestra_sdk.errors.NoEnvironmentVariablesFoundError",
    "ورتشيسترا_سدك_ينوم_تاسك_شغّل_ستاتوس": "orchestra_sdk.enum.TaskRunStatus",
    "ورتشيسترا_سدك_ينوم_ويبهوك_يفينت_نوع": "orchestra_sdk.enum.WebhookEventType",
}

ORCHESTRA_SDK_CONSTS = {
}

IMPORT_MODULES = ['orchestra_sdk', 'orchestra_sdk.check_environment', 'orchestra_sdk.enum', 'orchestra_sdk.errors', 'orchestra_sdk.http', 'orchestra_sdk.linked_connections', 'orchestra_sdk.orchestra']
IMPORT_CHECK = r"(?<![\w.])(?:orchestra_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ORCHESTRA_SDK_HELP = [
    "# orchestra_sdk - مكتبة orchestra_sdk للغة APL",
]

_ORCHESTRA_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _orchestra_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ORCHESTRA_SDK_CONSTS:
        return ORCHESTRA_SDK_CONSTS[word]
    if word in ORCHESTRA_SDK_FUNCS:
        return ORCHESTRA_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ORCHESTRA_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ORCHESTRA_SDK_TOKEN.sub(_orchestra_sdk_replace, text)
