# مكتبة modulegraph للغة APL

مكتبة modulegraph للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `modulegraph`.

## التثبيت

```
عمار مكتبة تحميل modulegraph
```

أو من داخل مشروعك:

```apl
استورد modulegraph
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `modulegraph`، فلازم تكون متسطبة:

```
pip install modulegraph
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 67، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مودوليجراف_جد_مودوليس_بارس_مف_ريسولتس` | `modulegraph.find_modules.parse_mf_results` | دالة |
| `مودوليجراف_جد_مودوليس_بلات_بريبار` | `modulegraph.find_modules.plat_prepare` | دالة |
| `مودوليجراف_جد_مودوليس_جد_مودوليس` | `modulegraph.find_modules.find_modules` | دالة |
| `مودوليجراف_جد_مودوليس_جد_نيديد_مودوليس` | `modulegraph.find_modules.find_needed_modules` | دالة |
| `مودوليجراف_جد_مودوليس_جلب_يمبليس` | `modulegraph.find_modules.get_implies` | دالة |
| `مودوليجراف_زيبيو_افتح` | `modulegraph.zipio.open` | دالة |
| `مودوليجراف_زيبيو_جيتمتيم` | `modulegraph.zipio.getmtime` | دالة |
| `مودوليجراف_زيبيو_جيتمود` | `modulegraph.zipio.getmode` | دالة |
| `مودوليجراف_زيبيو_ريدلينك` | `modulegraph.zipio.readlink` | دالة |
| `مودوليجراف_زيبيو_ليستدير` | `modulegraph.zipio.listdir` | دالة |
| `مودوليجراف_زيبيو_يسدير` | `modulegraph.zipio.isdir` | دالة |
| `مودوليجراف_زيبيو_يسفيل` | `modulegraph.zipio.isfile` | دالة |
| `مودوليجراف_زيبيو_يسلينك` | `modulegraph.zipio.islink` | دالة |
| `مودوليجراف_مودوليجراف_أساس_مودول` | `modulegraph.modulegraph.BaseModule` | دالة |
| `مودوليجراف_مودوليجراف_أساس_مودول_معلومات_صف` | `modulegraph.modulegraph.BaseModule.infoTuple` | دالة |
| `مودوليجراف_مودوليجراف_أضف_باكاج_مسار` | `modulegraph.modulegraph.AddPackagePath` | دالة |
| `مودوليجراف_مودوليجراف_أضف_باكاج_مسار_2` | `modulegraph.modulegraph.addPackagePath` | دالة |
| `مودوليجراف_مودوليجراف_ارتشيف_مودول` | `modulegraph.modulegraph.ArchiveModule` | دالة |
| `مودوليجراف_مودوليجراف_الياس` | `modulegraph.modulegraph.Alias` | دالة |
| `مودوليجراف_مودوليجراف_الياس_نود` | `modulegraph.modulegraph.AliasNode` | دالة |
| `مودوليجراف_مودوليجراف_الياس_نود_معلومات_صف` | `modulegraph.modulegraph.AliasNode.infoTuple` | دالة |
| `مودوليجراف_مودوليجراف_باد_مودول` | `modulegraph.modulegraph.BadModule` | دالة |
| `مودوليجراف_مودوليجراف_باكاج` | `modulegraph.modulegraph.Package` | دالة |
| `مودوليجراف_مودوليجراف_بويلتين_مودول` | `modulegraph.modulegraph.BuiltinModule` | دالة |
| `مودوليجراف_مودوليجراف_جد_مودول` | `modulegraph.modulegraph.find_module` | دالة |
| `مودوليجراف_مودوليجراف_ديبيندينسي_معلومات` | `modulegraph.modulegraph.DependencyInfo` | دالة |
| `مودوليجراف_مودوليجراف_رونتيم_مودول` | `modulegraph.modulegraph.RuntimeModule` | دالة |
| `مودوليجراف_مودوليجراف_ريبلاك_باكاج` | `modulegraph.modulegraph.ReplacePackage` | دالة |
| `مودوليجراف_مودوليجراف_ريبلاك_باكاج_2` | `modulegraph.modulegraph.replacePackage` | دالة |
| `مودوليجراف_مودوليجراف_ساورك_مودول` | `modulegraph.modulegraph.SourceModule` | دالة |
| `مودوليجراف_مودوليجراف_سكريبت` | `modulegraph.modulegraph.Script` | دالة |
| `مودوليجراف_مودوليجراف_سكريبت_معلومات_صف` | `modulegraph.modulegraph.Script.infoTuple` | دالة |
| `مودوليجراف_مودوليجراف_فلات_باكاج` | `modulegraph.modulegraph.FlatPackage` | دالة |
| `مودوليجراف_مودوليجراف_كومبيليد_مودول` | `modulegraph.modulegraph.CompiledModule` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف` | `modulegraph.modulegraph.ModuleGraph` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_أضف_مودول` | `modulegraph.modulegraph.ModuleGraph.add_module` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_إنشاء_ريفيرينك` | `modulegraph.modulegraph.ModuleGraph.createReference` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_إنشاء_كسريف` | `modulegraph.modulegraph.ModuleGraph.create_xref` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_الياس_مودول` | `modulegraph.modulegraph.ModuleGraph.alias_module` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_جد_نود` | `modulegraph.modulegraph.ModuleGraph.findNode` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_جرافريبورت` | `modulegraph.modulegraph.ModuleGraph.graphreport` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_جلب_ريفيريرس` | `modulegraph.modulegraph.ModuleGraph.getReferers` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_جلب_ريفيرينسيس` | `modulegraph.modulegraph.ModuleGraph.getReferences` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_ريبورت` | `modulegraph.modulegraph.ModuleGraph.report` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_شغّل_سكريبت` | `modulegraph.modulegraph.ModuleGraph.run_script` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_فولد_ريفيرينسيس` | `modulegraph.modulegraph.ModuleGraph.foldReferences` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_يتيرجرافريبورت` | `modulegraph.modulegraph.ModuleGraph.itergraphreport` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_يمبلي_نود_ريفيرينك` | `modulegraph.modulegraph.ModuleGraph.implyNodeReference` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_يمبورت_هوك` | `modulegraph.modulegraph.ModuleGraph.import_hook` | دالة |
| `مودوليجراف_مودوليجراف_مودول_جراف_يملك_يدج` | `modulegraph.modulegraph.ModuleGraph.hasEdge` | دالة |
| `مودوليجراف_مودوليجراف_مودول_معلومات_فور_مسار` | `modulegraph.modulegraph.moduleInfoForPath` | دالة |
| `مودوليجراف_مودوليجراف_ميسينج_مودول` | `modulegraph.modulegraph.MissingModule` | دالة |
| `مودوليجراف_مودوليجراف_ناميسباك_باكاج` | `modulegraph.modulegraph.NamespacePackage` | دالة |
| `مودوليجراف_مودوليجراف_نود` | `modulegraph.modulegraph.Node` | دالة |
| `مودوليجراف_مودوليجراف_نود_جلب` | `modulegraph.modulegraph.Node.get` | دالة |
| `مودوليجراف_مودوليجراف_نود_معلومات_صف` | `modulegraph.modulegraph.Node.infoTuple` | دالة |
| `مودوليجراف_مودوليجراف_وس_ليستدير` | `modulegraph.modulegraph.os_listdir` | دالة |
| `مودوليجراف_مودوليجراف_يكستينسيون` | `modulegraph.modulegraph.Extension` | دالة |
| `مودوليجراف_مودوليجراف_يكسكلوديد_مودول` | `modulegraph.modulegraph.ExcludedModule` | دالة |
| `مودوليجراف_مودوليجراف_ينفاليد_ريلاتيف_يمبورت` | `modulegraph.modulegraph.InvalidRelativeImport` | دالة |
| `مودوليجراف_مودوليجراف_ينفاليد_ريلاتيف_يمبورت_خطأ` | `modulegraph.modulegraph.InvalidRelativeImportError` | دالة |
| `مودوليجراف_مودوليجراف_ينفاليد_ريلاتيف_يمبورت_معلومات_صف` | `modulegraph.modulegraph.InvalidRelativeImport.infoTuple` | دالة |
| `مودوليجراف_مودوليجراف_ينفاليد_ساورك_مودول` | `modulegraph.modulegraph.InvalidSourceModule` | دالة |
| `مودوليجراف_مودوليجراف_ينفاليد_كومبيليد_مودول` | `modulegraph.modulegraph.InvalidCompiledModule` | دالة |
| `مودوليجراف_وتيل_جويس_ينكودينج` | `modulegraph.util.guess_encoding` | دالة |
| `مودوليجراف_وتيل_يمب_جد_مودول` | `modulegraph.util.imp_find_module` | دالة |
| `مودوليجراف_وتيل_يمب_والك` | `modulegraph.util.imp_walk` | دالة |
| `مودوليجراف_مودوليجراف_BOM` | `modulegraph.modulegraph.BOM` | ثابت |
| `مودوليجراف_مودوليجراف_افتراضي_يمبورت_LEVEL` | `modulegraph.modulegraph.DEFAULT_IMPORT_LEVEL` | ثابت |
