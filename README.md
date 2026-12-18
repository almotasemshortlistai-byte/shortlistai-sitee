# Shortlist AI — B2A Auditor (Pro Python Tool)

أداة بايثون احترافية ومهيكلة لفحص جاهزية المواقع لوكلاء الذكاء الاصطناعي (`B2A`) وتوليد مسودات الإصلاح (`llms.txt` و `SoftwareApplication` JSON-LD) وتصدير التقارير (`Markdown` و `JSON`).

## بنية المشروع داخل Google Antigravity
```text
shortlist-ai-pro/
├── pyproject.toml
├── shortlist_b2a/
│   ├── __init__.py
│   ├── cli.py
│   ├── auditor.py
│   ├── fetcher.py
│   ├── models.py
│   ├── checks/
│   │   ├── __init__.py
│   │   └── b2a_checks.py
│   ├── generators/
│   │   ├── __init__.py
│   │   └── remediation.py
│   └── exporters/
│       ├── __init__.py
│       └── report_exporter.py
├── tests/
│   └── test_auditor.py
└── reports/
```

## التشغيل
1. افتح مجلد `shortlist-ai-pro` داخل **Google Antigravity**.
2. ثبّت الحزمة:
   ```bash
   pip install -e .
   ```
3. شغّل الفحص على أي موقع:
   ```bash
   shortlist-audit https://senja.io
   ```
   أو مباشرة عبر Python:
   ```bash
   python -m shortlist_b2a.cli https://senja.io --out-dir reports --formats md,json
   ```
