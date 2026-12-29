Last updated: 2026-12-07

# مكتبة orchestra_sdk للغة APL

مكتبة orchestra_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `orchestra_sdk`.

## التثبيت

```
عمار مكتبة تحميل orchestra_sdk
```

أو من داخل مشروعك:

```apl
استورد orchestra_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `orchestra_sdk`، فلازم تكون متسطبة:

```
pip install orchestra-sdk
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ورتشيسترا_سدك_تشيك_ينفيرونمينت_فاليدات_ينفيرونمينت` | `orchestra_sdk.check_environment.validate_environment` | دالة |
| `ورتشيسترا_سدك_لينكيد_كونيكتيونس_جلب_لينكيد_كونيكتيون` | `orchestra_sdk.linked_connections.get_linked_connection` | دالة |
| `ورتشيسترا_سدك_لينكيد_كونيكتيونس_قائمة_لينكيد_كونيكتيونس` | `orchestra_sdk.linked_connections.list_linked_connections` | دالة |
| `ورتشيسترا_سدك_لينكيد_كونيكتيونس_لينكيد_كونيكتيون` | `orchestra_sdk.linked_connections.LinkedConnection` | دالة |
| `ورتشيسترا_سدك_لينكيد_كونيكتيونس_لينكيد_كونيكتيون_جلب` | `orchestra_sdk.linked_connections.LinkedConnection.get` | دالة |
| `ورتشيسترا_سدك_هتب_HTTP_كلينت` | `orchestra_sdk.http.HTTPClient` | دالة |
| `ورتشيسترا_سدك_هتب_HTTP_كلينت_ريكويست` | `orchestra_sdk.http.HTTPClient.request` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK` | `orchestra_sdk.orchestra.OrchestraSDK` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_جلب_لينكيد_كونيكتيون` | `orchestra_sdk.orchestra.OrchestraSDK.get_linked_connection` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_حدّث_تاسك` | `orchestra_sdk.orchestra.OrchestraSDK.update_task` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_سيند_رونينج_ستاتوس` | `orchestra_sdk.orchestra.OrchestraSDK.send_running_status` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_سيند_سوكسيس_ستاتوس` | `orchestra_sdk.orchestra.OrchestraSDK.send_success_status` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_سيند_فيليد_ستاتوس` | `orchestra_sdk.orchestra.OrchestraSDK.send_failed_status` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_شغّل` | `orchestra_sdk.orchestra.OrchestraSDK.run` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_ضبط_اوتبوت` | `orchestra_sdk.orchestra.OrchestraSDK.set_output` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_قائمة_لينكيد_كونيكتيونس` | `orchestra_sdk.orchestra.OrchestraSDK.list_linked_connections` | دالة |
| `ورتشيسترا_سدك_ورتشيسترا_ورتشيسترا_SDK_كونفيجور_اوس_لامبدا_يفينت` | `orchestra_sdk.orchestra.OrchestraSDK.configure_aws_lambda_event` | دالة |
| `ورتشيسترا_سدك_يرورس_لينكيد_كونيكتيون_نوت_فاوند_خطأ` | `orchestra_sdk.errors.LinkedConnectionNotFoundError` | دالة |
| `ورتشيسترا_سدك_يرورس_ميسينج_ينفيرونمينت_مفاتيح_خطأ` | `orchestra_sdk.errors.MissingEnvironmentKeysError` | دالة |
| `ورتشيسترا_سدك_يرورس_نو_ينفيرونمينت_فاريابليس_فاوند_خطأ` | `orchestra_sdk.errors.NoEnvironmentVariablesFoundError` | دالة |
| `ورتشيسترا_سدك_ينوم_تاسك_شغّل_ستاتوس` | `orchestra_sdk.enum.TaskRunStatus` | دالة |
| `ورتشيسترا_سدك_ينوم_ويبهوك_يفينت_نوع` | `orchestra_sdk.enum.WebhookEventType` | دالة |
