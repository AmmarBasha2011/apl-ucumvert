Last updated: 2026-12-04

# مكتبة ucumvert للغة APL

مكتبة ucumvert للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ucumvert`.

## التثبيت

```
عمار مكتبة تحميل ucumvert
```

أو من داخل مشروعك:

```apl
استورد ucumvert
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ucumvert`، فلازم تكون متسطبة:

```
pip install ucumvert
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 40، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وكومفيرت_بارسير_بارس_وكوم` | `ucumvert.parser.parse_ucum` | دالة |
| `وكومفيرت_بارسير_جلب_وكوم_بارسير` | `ucumvert.parser.get_ucum_parser` | دالة |
| `وكومفيرت_بارسير_حدّث_لارك_وكوم_جرامار_ملف` | `ucumvert.parser.update_lark_ucum_grammar_file` | دالة |
| `وكومفيرت_بارسير_ونيتس_ترانسفورمير` | `ucumvert.parser.UnitsTransformer` | دالة |
| `وكومفيرت_بارسير_ينفاليد_وكوم_خطأ` | `ucumvert.parser.InvalidUcumError` | دالة |
| `وكومفيرت_سيتوب_تسجيل` | `ucumvert.setup_logging` | دالة |
| `وكومفيرت_كسمل_وتيل_جلب_أساس_ونيتس` | `ucumvert.xml_util.get_base_units` | دالة |
| `وكومفيرت_كسمل_وتيل_جلب_بريفيكسيس` | `ucumvert.xml_util.get_prefixes` | دالة |
| `وكومفيرت_كسمل_وتيل_جلب_متري_ونيتس` | `ucumvert.xml_util.get_metric_units` | دالة |
| `وكومفيرت_كسمل_وتيل_جلب_نون_متري_ونيتس` | `ucumvert.xml_util.get_non_metric_units` | دالة |
| `وكومفيرت_كسمل_وتيل_جلب_ونيتس` | `ucumvert.xml_util.get_units` | دالة |
| `وكومفيرت_كسمل_وتيل_جلب_ونيتس_ويث_فول_ديفينيتيون` | `ucumvert.xml_util.get_units_with_full_definition` | دالة |
| `وكومفيرت_كسمل_وتيل_وكوم_ونيت_ديفينيتيون` | `ucumvert.xml_util.UcumUnitDefinition` | دالة |
| `وكومفيرت_كلي_إنشاء_روت_بارسير` | `ucumvert.cli.create_root_parser` | دالة |
| `وكومفيرت_كلي_ديسينت_فورماتير` | `ucumvert.cli.DecentFormatter` | دالة |
| `وكومفيرت_كلي_روت_كمدس` | `ucumvert.cli.root_cmds` | دالة |
| `وكومفيرت_كلي_شغّل_كلي_اب` | `ucumvert.cli.run_cli_app` | دالة |
| `وكومفيرت_كلي_مين_كلي` | `ucumvert.cli.main_cli` | دالة |
| `وكومفيرت_كلي_ينتيراكتيف` | `ucumvert.cli.interactive` | دالة |
| `وكومفيرت_وكوم_بينت_إلى_بينت_اسم` | `ucumvert.ucum_pint.to_pint_name` | دالة |
| `وكومفيرت_وكوم_بينت_بينت_وكوم_ريجيستري` | `ucumvert.ucum_pint.PintUcumRegistry` | دالة |
| `وكومفيرت_وكوم_بينت_بينت_وكوم_ريجيستري_فروم_وكوم` | `ucumvert.ucum_pint.PintUcumRegistry.from_ucum` | دالة |
| `وكومفيرت_وكوم_بينت_جد_ماتشينج_بينت_ديفينيتيونس` | `ucumvert.ucum_pint.find_matching_pint_definitions` | دالة |
| `وكومفيرت_وكوم_بينت_جد_وكوم_كوديس_ثات_نيد_مابينج` | `ucumvert.ucum_pint.find_ucum_codes_that_need_mapping` | دالة |
| `وكومفيرت_وكوم_بينت_شغّل_يكسامبليس` | `ucumvert.ucum_pint.run_examples` | دالة |
| `وكومفيرت_وكوم_بينت_فورمات_ونيت_اس_بينت_ديفينيتيون` | `ucumvert.ucum_pint.format_unit_as_pint_definition` | دالة |
| `وكومفيرت_وكوم_بينت_هل_ين_ريجيستري` | `ucumvert.ucum_pint.is_in_registry` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير` | `ucumvert.ucum_pint.UcumToPintTransformer` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_انوتاتابل` | `ucumvert.ucum_pint.UcumToPintTransformer.annotatable` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_تيرم` | `ucumvert.ucum_pint.UcumToPintTransformer.term` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_سيمبل_ونيت` | `ucumvert.ucum_pint.UcumToPintTransformer.simple_unit` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_كومبونينت` | `ucumvert.ucum_pint.UcumToPintTransformer.component` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_ترانسفورمير_مين_تيرم` | `ucumvert.ucum_pint.UcumToPintTransformer.main_term` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير` | `ucumvert.ucum_pint.UcumToPintStrTransformer` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_انوتاتابل` | `ucumvert.ucum_pint.UcumToPintStrTransformer.annotatable` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_تيرم` | `ucumvert.ucum_pint.UcumToPintStrTransformer.term` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_سيمبل_ونيت` | `ucumvert.ucum_pint.UcumToPintStrTransformer.simple_unit` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_كومبونينت` | `ucumvert.ucum_pint.UcumToPintStrTransformer.component` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_إلى_بينت_نص_ترانسفورمير_مين_تيرم` | `ucumvert.ucum_pint.UcumToPintStrTransformer.main_term` | دالة |
| `وكومفيرت_وكوم_بينت_وكوم_بريبروسيسور` | `ucumvert.ucum_pint.ucum_preprocessor` | دالة |
| `وكومفيرت_HAS_PYDOT` | `ucumvert.HAS_PYDOT` | ثابت |
| `وكومفيرت_بارسير_UCUM_جرامار` | `ucumvert.parser.UCUM_GRAMMAR` | ثابت |
| `وكومفيرت_كسمل_وتيل_CODE_اتريب` | `ucumvert.xml_util.CODE_ATTRIB` | ثابت |
