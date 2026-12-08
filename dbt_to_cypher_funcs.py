"""مولّد تلقائياً — مكتبة dbt_to_cypher لـ APL.

مكتبة dbt_to_cypher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dbt_to_cypher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DBT_TO_CYPHER_FUNCS = {
    "دبت_إلى_سيفير_جراف_ديبيندينسي_جراف": "dbt_to_cypher.graph.DependencyGraph",
    "دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_أضف_ديبيندينسي": "dbt_to_cypher.graph.DependencyGraph.add_dependency",
    "دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_أضف_كولومن": "dbt_to_cypher.graph.DependencyGraph.add_column",
    "دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_أضف_موديل": "dbt_to_cypher.graph.DependencyGraph.add_model",
    "دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_إلى_قاموس": "dbt_to_cypher.graph.DependencyGraph.to_dict",
    "دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_جلب_دونستريم_ديبيندينسيس": "dbt_to_cypher.graph.DependencyGraph.get_downstream_dependencies",
    "دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_جلب_وبستريم_ديبيندينسيس": "dbt_to_cypher.graph.DependencyGraph.get_upstream_dependencies",
    "دبت_إلى_سيفير_دبت_إلى_سيفير_بويلد_ديبيندينسي_جراف": "dbt_to_cypher.dbt_to_cypher.build_dependency_graph",
    "دبت_إلى_سيفير_دبت_إلى_سيفير_جينيرات_سيفير_كويريس": "dbt_to_cypher.dbt_to_cypher.generate_cypher_queries",
    "دبت_إلى_سيفير_دبت_إلى_سيفير_يكستراكت_دبت_بروجيكت": "dbt_to_cypher.dbt_to_cypher.extract_dbt_project",
    "دبت_إلى_سيفير_دبت_إلى_سيفير_يكستراكت_ديبيندينسيس": "dbt_to_cypher.dbt_to_cypher.extract_dependencies",
    "دبت_إلى_سيفير_سيفير_سيفير_جينيراتور": "dbt_to_cypher.cypher.CypherGenerator",
    "دبت_إلى_سيفير_سيفير_سيفير_جينيراتور_جينيرات_ريلاتيونشيب_كويريس": "dbt_to_cypher.cypher.CypherGenerator.generate_relationship_queries",
    "دبت_إلى_سيفير_سيفير_سيفير_جينيراتور_جينيرات_كل_كويريس": "dbt_to_cypher.cypher.CypherGenerator.generate_all_queries",
    "دبت_إلى_سيفير_سيفير_سيفير_جينيراتور_جينيرات_نود_كويريس": "dbt_to_cypher.cypher.CypherGenerator.generate_node_queries",
    "دبت_إلى_سيفير_كلي_مين": "dbt_to_cypher.cli.main",
    "دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور": "dbt_to_cypher.extractor.DbtDependencyExtractor",
    "دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_حمّل_ملف": "dbt_to_cypher.extractor.DbtDependencyExtractor.load_file",
    "دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_كل": "dbt_to_cypher.extractor.DbtDependencyExtractor.extract_all",
    "دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_كولومن_ديبيندينسيس": "dbt_to_cypher.extractor.DbtDependencyExtractor.extract_column_dependencies",
    "دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_كولومنس": "dbt_to_cypher.extractor.DbtDependencyExtractor.extract_columns",
    "دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_موديل_ديبيندينسيس": "dbt_to_cypher.extractor.DbtDependencyExtractor.extract_model_dependencies",
    "دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_موديلس": "dbt_to_cypher.extractor.DbtDependencyExtractor.extract_models",
}

DBT_TO_CYPHER_CONSTS = {
}

IMPORT_MODULES = ['dbt_to_cypher', 'dbt_to_cypher.cli', 'dbt_to_cypher.cypher', 'dbt_to_cypher.dbt_to_cypher', 'dbt_to_cypher.extractor', 'dbt_to_cypher.graph']
IMPORT_CHECK = r"(?<![\w.])(?:dbt_to_cypher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DBT_TO_CYPHER_HELP = [
    "# dbt_to_cypher - مكتبة dbt_to_cypher للغة APL",
]

_DBT_TO_CYPHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dbt_to_cypher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DBT_TO_CYPHER_CONSTS:
        return DBT_TO_CYPHER_CONSTS[word]
    if word in DBT_TO_CYPHER_FUNCS:
        return DBT_TO_CYPHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DBT_TO_CYPHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DBT_TO_CYPHER_TOKEN.sub(_dbt_to_cypher_replace, text)
