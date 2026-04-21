# Quick Start Guide

## ⚡ 5-Minute Setup

### 1. Initial Setup
```bash
# Clone/navigate to project
cd wms-data-engineering

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Start Database
```bash
# Option A: Docker (Recommended)
docker-compose up -d

# Option B: Existing MySQL
mysql -h localhost -u root -p < db/schema.sql
mysql -h localhost -u root -p wms_db < db/seed_data.sql
```

### 3. Run Pipeline
```bash
# Full pipeline
python pipeline/batch_runner.py

# Or specific stage
python pipeline/batch_runner.py --stage ingestion
python pipeline/batch_runner.py --stage etl
python pipeline/batch_runner.py --stage loading
python pipeline/batch_runner.py --stage analytics
```

### 4. View Results
- **Logs**: `tail -f logs/wms_pipeline.log`
- **phpMyAdmin**: http://localhost:8080
- **MySQL**: localhost:3306 (user: wms_user, password: wms_password)

## 📊 Key Files

| File | Purpose |
|------|---------|
| `config/config.yaml` | Main configuration |
| `db/schema.sql` | Database schema |
| `src/etl/cleaner.py` | Data cleaning |
| `src/etl/transformer.py` | Data transformation |
| `src/etl/validator.py` | Data validation |
| `src/loader/db_loader.py` | Database operations |
| `pipeline/batch_runner.py` | Pipeline orchestrator |

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test
pytest tests/test_cleaner.py -v

# With coverage
pytest --cov=src tests/
```

## 🔧 Common Tasks

### Add New Data Source
1. Create reader in `src/ingestion/`
2. Add to `_stage_ingestion()` in `batch_runner.py`
3. Create validation schema

### Customize Transformations
1. Edit `src/etl/transformer.py`
2. Add transformation methods
3. Call from `batch_runner.py`

### Generate Reports
```python
from src.analytics.daily_report import DailySalesReport
from src.utils.db_connection import DBExecutor

executor = DBExecutor(config)
reporter = DailySalesReport(executor)
summary = reporter.generate_daily_summary()
```

## 📈 Monitoring

**Check Pipeline Execution**
```sql
SELECT * FROM pipeline_runs ORDER BY run_date DESC LIMIT 10;
```

**Check Data Quality Issues**
```sql
SELECT * FROM data_quality_log WHERE resolved = FALSE;
```

**View Low Stock Alerts**
```sql
SELECT * FROM stock_alerts WHERE alert_status = 'PENDING';
```

## ❌ Troubleshooting

| Issue | Solution |
|-------|----------|
| MySQL connection refused | `docker-compose restart mysql` |
| Module not found | `pip install -r requirements.txt` |
| Permission denied (logs) | `mkdir -p logs && chmod 777 logs` |
| Schema error | Check `db/schema.sql` and restart MySQL |

## 📚 Documentation

- Full README: See [README.md](README.md)
- API Docs: In docstrings of each module
- Config: Check [config/config.yaml](config/config.yaml)

## 🚀 Next Steps

1. **Customize for your data**: Modify schemas and transformations
2. **Schedule runs**: Use cron or Airflow (see `pipeline/airflow_dag.py`)
3. **Scale up**: Configure MySQL replication for production
4. **Add monitoring**: Integrate with monitoring tools
