"""مولّد تلقائياً — مكتبة modulegraph لـ APL.

مكتبة modulegraph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية modulegraph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MODULEGRAPH_FUNCS = {
    "مودوليجراف_جد_مودوليس_بارس_مف_ريسولتس": "modulegraph.find_modules.parse_mf_results",
    "مودوليجراف_جد_مودوليس_بلات_بريبار": "modulegraph.find_modules.plat_prepare",
    "مودوليجراف_جد_مودوليس_جد_مودوليس": "modulegraph.find_modules.find_modules",
    "مودوليجراف_جد_مودوليس_جد_نيديد_مودوليس": "modulegraph.find_modules.find_needed_modules",
    "مودوليجراف_جد_مودوليس_جلب_يمبليس": "modulegraph.find_modules.get_implies",
    "مودوليجراف_زيبيو_افتح": "modulegraph.zipio.open",
    "مودوليجراف_زيبيو_جيتمتيم": "modulegraph.zipio.getmtime",
    "مودوليجراف_زيبيو_جيتمود": "modulegraph.zipio.getmode",
    "مودوليجراف_زيبيو_ريدلينك": "modulegraph.zipio.readlink",
    "مودوليجراف_زيبيو_ليستدير": "modulegraph.zipio.listdir",
    "مودوليجراف_زيبيو_يسدير": "modulegraph.zipio.isdir",
    "مودوليجراف_زيبيو_يسفيل": "modulegraph.zipio.isfile",
    "مودوليجراف_زيبيو_يسلينك": "modulegraph.zipio.islink",
    "مودوليجراف_مودوليجراف_أساس_مودول": "modulegraph.modulegraph.BaseModule",
    "مودوليجراف_مودوليجراف_أساس_مودول_معلومات_صف": "modulegraph.modulegraph.BaseModule.infoTuple",
    "مودوليجراف_مودوليجراف_أضف_باكاج_مسار": "modulegraph.modulegraph.AddPackagePath",
    "مودوليجراف_مودوليجراف_أضف_باكاج_مسار_2": "modulegraph.modulegraph.addPackagePath",
    "مودوليجراف_مودوليجراف_ارتشيف_مودول": "modulegraph.modulegraph.ArchiveModule",
    "مودوليجراف_مودوليجراف_الياس": "modulegraph.modulegraph.Alias",
    "مودوليجراف_مودوليجراف_الياس_نود": "modulegraph.modulegraph.AliasNode",
    "مودوليجراف_مودوليجراف_الياس_نود_معلومات_صف": "modulegraph.modulegraph.AliasNode.infoTuple",
    "مودوليجراف_مودوليجراف_باد_مودول": "modulegraph.modulegraph.BadModule",
    "مودوليجراف_مودوليجراف_باكاج": "modulegraph.modulegraph.Package",
    "مودوليجراف_مودوليجراف_بويلتين_مودول": "modulegraph.modulegraph.BuiltinModule",
    "مودوليجراف_مودوليجراف_جد_مودول": "modulegraph.modulegraph.find_module",
    "مودوليجراف_مودوليجراف_ديبيندينسي_معلومات": "modulegraph.modulegraph.DependencyInfo",
    "مودوليجراف_مودوليجراف_رونتيم_مودول": "modulegraph.modulegraph.RuntimeModule",
    "مودوليجراف_مودوليجراف_ريبلاك_باكاج": "modulegraph.modulegraph.ReplacePackage",
    "مودوليجراف_مودوليجراف_ريبلاك_باكاج_2": "modulegraph.modulegraph.replacePackage",
    "مودوليجراف_مودوليجراف_ساورك_مودول": "modulegraph.modulegraph.SourceModule",
    "مودوليجراف_مودوليجراف_سكريبت": "modulegraph.modulegraph.Script",
    "مودوليجراف_مودوليجراف_سكريبت_معلومات_صف": "modulegraph.modulegraph.Script.infoTuple",
    "مودوليجراف_مودوليجراف_فلات_باكاج": "modulegraph.modulegraph.FlatPackage",
    "مودوليجراف_مودوليجراف_كومبيليد_مودول": "modulegraph.modulegraph.CompiledModule",
    "مودوليجراف_مودوليجراف_مودول_جراف": "modulegraph.modulegraph.ModuleGraph",
    "مودوليجراف_مودوليجراف_مودول_جراف_أضف_مودول": "modulegraph.modulegraph.ModuleGraph.add_module",
    "مودوليجراف_مودوليجراف_مودول_جراف_إنشاء_ريفيرينك": "modulegraph.modulegraph.ModuleGraph.createReference",
    "مودوليجراف_مودوليجراف_مودول_جراف_إنشاء_كسريف": "modulegraph.modulegraph.ModuleGraph.create_xref",
    "مودوليجراف_مودوليجراف_مودول_جراف_الياس_مودول": "modulegraph.modulegraph.ModuleGraph.alias_module",
    "مودوليجراف_مودوليجراف_مودول_جراف_جد_نود": "modulegraph.modulegraph.ModuleGraph.findNode",
    "مودوليجراف_مودوليجراف_مودول_جراف_جرافريبورت": "modulegraph.modulegraph.ModuleGraph.graphreport",
    "مودوليجراف_مودوليجراف_مودول_جراف_جلب_ريفيريرس": "modulegraph.modulegraph.ModuleGraph.getReferers",
    "مودوليجراف_مودوليجراف_مودول_جراف_جلب_ريفيرينسيس": "modulegraph.modulegraph.ModuleGraph.getReferences",
    "مودوليجراف_مودوليجراف_مودول_جراف_ريبورت": "modulegraph.modulegraph.ModuleGraph.report",
    "مودوليجراف_مودوليجراف_مودول_جراف_شغّل_سكريبت": "modulegraph.modulegraph.ModuleGraph.run_script",
    "مودوليجراف_مودوليجراف_مودول_جراف_فولد_ريفيرينسيس": "modulegraph.modulegraph.ModuleGraph.foldReferences",
    "مودوليجراف_مودوليجراف_مودول_جراف_يتيرجرافريبورت": "modulegraph.modulegraph.ModuleGraph.itergraphreport",
    "مودوليجراف_مودوليجراف_مودول_جراف_يمبلي_نود_ريفيرينك": "modulegraph.modulegraph.ModuleGraph.implyNodeReference",
    "مودوليجراف_مودوليجراف_مودول_جراف_يمبورت_هوك": "modulegraph.modulegraph.ModuleGraph.import_hook",
    "مودوليجراف_مودوليجراف_مودول_جراف_يملك_يدج": "modulegraph.modulegraph.ModuleGraph.hasEdge",
    "مودوليجراف_مودوليجراف_مودول_معلومات_فور_مسار": "modulegraph.modulegraph.moduleInfoForPath",
    "مودوليجراف_مودوليجراف_ميسينج_مودول": "modulegraph.modulegraph.MissingModule",
    "مودوليجراف_مودوليجراف_ناميسباك_باكاج": "modulegraph.modulegraph.NamespacePackage",
    "مودوليجراف_مودوليجراف_نود": "modulegraph.modulegraph.Node",
    "مودوليجراف_مودوليجراف_نود_جلب": "modulegraph.modulegraph.Node.get",
    "مودوليجراف_مودوليجراف_نود_معلومات_صف": "modulegraph.modulegraph.Node.infoTuple",
    "مودوليجراف_مودوليجراف_وس_ليستدير": "modulegraph.modulegraph.os_listdir",
    "مودوليجراف_مودوليجراف_يكستينسيون": "modulegraph.modulegraph.Extension",
    "مودوليجراف_مودوليجراف_يكسكلوديد_مودول": "modulegraph.modulegraph.ExcludedModule",
    "مودوليجراف_مودوليجراف_ينفاليد_ريلاتيف_يمبورت": "modulegraph.modulegraph.InvalidRelativeImport",
    "مودوليجراف_مودوليجراف_ينفاليد_ريلاتيف_يمبورت_خطأ": "modulegraph.modulegraph.InvalidRelativeImportError",
    "مودوليجراف_مودوليجراف_ينفاليد_ريلاتيف_يمبورت_معلومات_صف": "modulegraph.modulegraph.InvalidRelativeImport.infoTuple",
    "مودوليجراف_مودوليجراف_ينفاليد_ساورك_مودول": "modulegraph.modulegraph.InvalidSourceModule",
    "مودوليجراف_مودوليجراف_ينفاليد_كومبيليد_مودول": "modulegraph.modulegraph.InvalidCompiledModule",
    "مودوليجراف_وتيل_جويس_ينكودينج": "modulegraph.util.guess_encoding",
    "مودوليجراف_وتيل_يمب_جد_مودول": "modulegraph.util.imp_find_module",
    "مودوليجراف_وتيل_يمب_والك": "modulegraph.util.imp_walk",
}

MODULEGRAPH_CONSTS = {
    "مودوليجراف_مودوليجراف_BOM": "modulegraph.modulegraph.BOM",
    "مودوليجراف_مودوليجراف_افتراضي_يمبورت_LEVEL": "modulegraph.modulegraph.DEFAULT_IMPORT_LEVEL",
}

IMPORT_MODULES = ['modulegraph', 'modulegraph.find_modules', 'modulegraph.modulegraph', 'modulegraph.util', 'modulegraph.zipio']
IMPORT_CHECK = r"(?<![\w.])(?:modulegraph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MODULEGRAPH_HELP = [
    "# modulegraph - مكتبة modulegraph للغة APL",
]

_MODULEGRAPH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _modulegraph_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MODULEGRAPH_CONSTS:
        return MODULEGRAPH_CONSTS[word]
    if word in MODULEGRAPH_FUNCS:
        return MODULEGRAPH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MODULEGRAPH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MODULEGRAPH_TOKEN.sub(_modulegraph_replace, text)
