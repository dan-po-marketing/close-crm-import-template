# CRM Import Template

Public-safe CSV validation template for CRM lead imports.

It validates required columns and prints a dry-run import summary. No live CRM API is called.

## Run

```bash
python3 src/validate_import.py fixtures/leads.csv
```
