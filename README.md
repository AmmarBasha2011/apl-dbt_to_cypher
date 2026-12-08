# مكتبة dbt_to_cypher للغة APL

مكتبة dbt_to_cypher للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dbt_to_cypher`.

## التثبيت

```
عمار مكتبة تحميل dbt_to_cypher
```

أو من داخل مشروعك:

```apl
استورد dbt_to_cypher
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dbt_to_cypher`، فلازم تكون متسطبة:

```
pip install dbt-to-cypher
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 23، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دبت_إلى_سيفير_جراف_ديبيندينسي_جراف` | `dbt_to_cypher.graph.DependencyGraph` | دالة |
| `دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_أضف_ديبيندينسي` | `dbt_to_cypher.graph.DependencyGraph.add_dependency` | دالة |
| `دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_أضف_كولومن` | `dbt_to_cypher.graph.DependencyGraph.add_column` | دالة |
| `دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_أضف_موديل` | `dbt_to_cypher.graph.DependencyGraph.add_model` | دالة |
| `دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_إلى_قاموس` | `dbt_to_cypher.graph.DependencyGraph.to_dict` | دالة |
| `دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_جلب_دونستريم_ديبيندينسيس` | `dbt_to_cypher.graph.DependencyGraph.get_downstream_dependencies` | دالة |
| `دبت_إلى_سيفير_جراف_ديبيندينسي_جراف_جلب_وبستريم_ديبيندينسيس` | `dbt_to_cypher.graph.DependencyGraph.get_upstream_dependencies` | دالة |
| `دبت_إلى_سيفير_دبت_إلى_سيفير_بويلد_ديبيندينسي_جراف` | `dbt_to_cypher.dbt_to_cypher.build_dependency_graph` | دالة |
| `دبت_إلى_سيفير_دبت_إلى_سيفير_جينيرات_سيفير_كويريس` | `dbt_to_cypher.dbt_to_cypher.generate_cypher_queries` | دالة |
| `دبت_إلى_سيفير_دبت_إلى_سيفير_يكستراكت_دبت_بروجيكت` | `dbt_to_cypher.dbt_to_cypher.extract_dbt_project` | دالة |
| `دبت_إلى_سيفير_دبت_إلى_سيفير_يكستراكت_ديبيندينسيس` | `dbt_to_cypher.dbt_to_cypher.extract_dependencies` | دالة |
| `دبت_إلى_سيفير_سيفير_سيفير_جينيراتور` | `dbt_to_cypher.cypher.CypherGenerator` | دالة |
| `دبت_إلى_سيفير_سيفير_سيفير_جينيراتور_جينيرات_ريلاتيونشيب_كويريس` | `dbt_to_cypher.cypher.CypherGenerator.generate_relationship_queries` | دالة |
| `دبت_إلى_سيفير_سيفير_سيفير_جينيراتور_جينيرات_كل_كويريس` | `dbt_to_cypher.cypher.CypherGenerator.generate_all_queries` | دالة |
| `دبت_إلى_سيفير_سيفير_سيفير_جينيراتور_جينيرات_نود_كويريس` | `dbt_to_cypher.cypher.CypherGenerator.generate_node_queries` | دالة |
| `دبت_إلى_سيفير_كلي_مين` | `dbt_to_cypher.cli.main` | دالة |
| `دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور` | `dbt_to_cypher.extractor.DbtDependencyExtractor` | دالة |
| `دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_حمّل_ملف` | `dbt_to_cypher.extractor.DbtDependencyExtractor.load_file` | دالة |
| `دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_كل` | `dbt_to_cypher.extractor.DbtDependencyExtractor.extract_all` | دالة |
| `دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_كولومن_ديبيندينسيس` | `dbt_to_cypher.extractor.DbtDependencyExtractor.extract_column_dependencies` | دالة |
| `دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_كولومنس` | `dbt_to_cypher.extractor.DbtDependencyExtractor.extract_columns` | دالة |
| `دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_موديل_ديبيندينسيس` | `dbt_to_cypher.extractor.DbtDependencyExtractor.extract_model_dependencies` | دالة |
| `دبت_إلى_سيفير_يكستراكتور_دبت_ديبيندينسي_يكستراكتور_يكستراكت_موديلس` | `dbt_to_cypher.extractor.DbtDependencyExtractor.extract_models` | دالة |
