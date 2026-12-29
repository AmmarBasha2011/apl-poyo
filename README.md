Last updated: 2026-12-07

# مكتبة poyo للغة APL

مكتبة poyo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `poyo`.

## التثبيت

```
عمار مكتبة تحميل poyo
```

أو من داخل مشروعك:

```apl
استورد poyo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `poyo`، فلازم تكون متسطبة:

```
pip install poyo
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 8، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بويو_بارسير_بارس_نص` | `poyo.parser.parse_string` | دالة |
| `بويو_بارسير_سجل_رد_نداء` | `poyo.parser.log_callback` | دالة |
| `بويو_وتيلس_اقرأ_ونيكود_ملف` | `poyo.utils.read_unicode_file` | دالة |
| `بويو_يكسيبتيونس_بويو_استثناء` | `poyo.exceptions.PoyoException` | دالة |
| `بويو_يكسيبتيونس_نو_بارينت_استثناء` | `poyo.exceptions.NoParentException` | دالة |
| `بويو_يكسيبتيونس_نو_طابق_استثناء` | `poyo.exceptions.NoMatchException` | دالة |
| `بويو_يكسيبتيونس_نو_نوع_استثناء` | `poyo.exceptions.NoTypeException` | دالة |
| `بويو_يكسيبتيونس_يجنوريد_طابق_استثناء` | `poyo.exceptions.IgnoredMatchException` | دالة |
