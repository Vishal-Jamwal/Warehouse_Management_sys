# WMS Data Engineering Pipeline

A comprehensive, production-ready ETL pipeline for Warehouse Management System data engineering using MySQL as the data source with simulated data generation.

## 📋 Project Structure

```
wms-data-engineering/
├── config/                 # Configuration files
├── data/                  # Data directories (raw, processed, archive)
├── db/                    # Database schema and migrations
├── src/                   # Source code
│   ├── ingestion/        # Data ingestion modules
│   ├── etl/              # ETL processing (clean, transform, validate)
│   ├── loader/           # Database loading
│   ├── analytics/        # Reporting and analytics
│   └── utils/            # Utilities and helpers
├── pipeline/             # Pipeline orchestration
├── tests/                # Unit tests
├── notebooks/            # Jupyter notebooks
├── logs/                 # Application logs
├── docker-compose.yml    # Docker services
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Docker & Docker Compose (for MySQL)
- MySQL 8.0+ (or use Docker)

### 1. Installation

Clone and setup:
```bash
cd wms-data-engineering
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Database Setup

**Option A: Using Docker (Recommended)**
```bash
docker-compose up -d
```

This starts:
- **MySQL 8.0** on `localhost:3306`
- **phpMyAdmin** on `http://localhost:8080`

Database credentials (from `.env.example`):
- User: `wms_user`
- Password: `wms_password`
- Database: `wms_db`

**Option B: Using existing MySQL**
```bash
mysql -h localhost -u root -p < db/schema.sql
mysql -h localhost -u root -p wms_db < db/seed_data.sql
```

### 3. Configuration

Copy `.env.example` to `.env` and update if needed:
```bash
cp .env.example .env
```

The main config file is `config/config.yaml` with database, file paths, and thresholds.

### 4. Run the Pipeline

```bash
# Full pipeline
python pipeline/batch_runner.py --config config/config.yaml --stage full

# Specific stage
python pipeline/batch_runner.py --stage ingestion
python pipeline/batch_runner.py --stage etl
python pipeline/batch_runner.py --stage loading
python pipeline/batch_runner.py --stage analytics
```

## 📚 Pipeline Stages

### Stage 1: Ingestion
- **Purpose**: Read and ingest data from multiple sources
- **Components**:
  - CSV Reader: Parse CSV files
  - API Simulator: Generate simulated order/transaction data
- **Output**: Ingested raw data

### Stage 2: ETL Processing
- **Cleaning**: Handle nulls, type conversion, deduplication
- **Transformation**: Apply business logic and calculations
- **Validation**: Data quality checks and constraint validation
- **Output**: Clean, validated, transformed data

### Stage 3: Loading
- **Purpose**: Insert/upsert data into MySQL database
- **Operations**:
  - Insert products, orders, transactions
  - Upsert stock levels
  - Record pipeline execution
  - Log data quality issues
- **Output**: Data persisted in database

### Stage 4: Analytics
- **Purpose**: Generate reports and insights
- **Reports**:
  - Daily sales summaries
  - Stock level alerts and low-stock detection
  - Supplier performance metrics
  - Trend analysis

## 🗄️ Database Schema

### Core Tables
- **products**: Product catalog with stock levels
- **suppliers**: Supplier information
- **product_suppliers**: Many-to-many product-supplier mapping
- **orders**: Customer orders
- **order_items**: Order line items
- **transactions**: Stock movements and transactions
- **stock_movements**: Audit trail for stock changes

### Reporting Tables
- **daily_sales_report**: Daily aggregated sales
- **stock_alerts**: Low stock alerts
- **supplier_metrics**: Supplier performance scores
- **data_quality_log**: Data issues tracking
- **pipeline_runs**: Pipeline execution history

## 🔧 Key Modules

### Data Cleaner (`src/etl/cleaner.py`)
```python
cleaner = DataCleaner()
cleaned_data = cleaner.clean_batch(data, schema)
cleaned_data = cleaner.handle_nulls(data, strategy='skip')
unique_data = cleaner.remove_duplicates(data)
issues = cleaner.get_issues_report()
```

### Data Transformer (`src/etl/transformer.py`)
```python
transformer = DataTransformer()
products = transformer.transform_products(raw_products)
orders = transformer.transform_orders(raw_orders)
daily_sales = transformer.aggregate_daily_sales(orders)
```

### Data Validator (`src/etl/validator.py`)
```python
validator = DataValidator()
valid, invalid = validator.validate_batch(data, schema)
errors = validator.validate_row(row, schema)
valid_count, dups = validator.validate_uniqueness(data, ['sku'])
```

### DB Loader (`src/loader/db_loader.py`)
```python
loader = DBLoader(db_executor)
loader.insert_orders(orders)
loader.upsert_stock_levels(stock_data)
loader.insert_daily_report(daily_sales)
loader.record_pipeline_run(stage, status, records)
```

### Analytics (`src/analytics/`)
```python
daily_report = DailySalesReport(db_executor)
summary = daily_report.generate_daily_summary()

alerts = StockAlertsGenerator(db_executor)
low_stock = alerts.detect_low_stock()

supplier = SupplierReport(db_executor)
rankings = supplier.rank_suppliers()
```

## 🧪 Testing

Sample data is pre-loaded in the database using `db/seed_data.sql`. Run the pipeline to generate more realistic transaction patterns.

```bash
# Run specific test
python -m pytest tests/test_cleaner.py -v

# Run all tests
python -m pytest tests/ -v

# Coverage
pytest --cov=src tests/
```

## 📊 Monitoring & Logging

Logs are stored in `logs/` directory:
- `wms_pipeline.log`: General pipeline logs
- `wms_error.log`: Error-specific logs

Log levels configured in `config/logging_config.yaml`.

Check database:
- **phpMyAdmin**: http://localhost:8080
- **Table**: `pipeline_runs` - Pipeline execution history
- **Table**: `data_quality_log` - Data quality issues

## 🤝 Data Quality Features

- **Null handling**: Skip, fill, or keep strategy
- **Duplicate detection**: Exact and similarity-based (95%+ match threshold)
- **Type validation**: Int, float, date, email, phone formats
- **Referential integrity**: Foreign key validation
- **Cardinality checks**: Row count validation
- **Quality metrics**: Detailed issue reporting

## 🔐 Security Features

- SQL parameterized queries (prepared statements)
- Connection pooling for performance
- Sensitive data in `.env` (not tracked in git)
- Transactions with rollback on errors
- Comprehensive audit logging

## 📈 Performance

- **Batch processing**: 1000 rows per batch (configurable)
- **Connection pooling**: 5 connections (configurable)
- **Indexed queries**: Optimized database indexes on common queries
- **Log rotation**: 10MB files with 5 backups

## 🐛 Troubleshooting

### MySQL Connection Failed
```bash
# Check Docker container
docker ps | grep wms_mysql

# View logs
docker logs wms_mysql

# Restart services
docker-compose restart mysql
```

### Module Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Verify Python path
python -c "import sys; print(sys.path)"
```

### Pipeline Failures
1. Check `logs/wms_error.log` for detailed error messages
2. Query `data_quality_log` table for data quality issues
3. Query `pipeline_runs` table for execution history

## 📝 Configuration

Edit `config/config.yaml` to customize:

```yaml
database:
  host: localhost
  port: 3306
  user: wms_user
  password: wms_password

file_paths:
  raw_data_dir: ./data/raw
  processed_data_dir: ./data/processed

thresholds:
  min_stock_level: 50
  max_null_percentage: 10

processing:
  batch_size: 1000
  archive_after_days: 30
```

## 🚀 Advanced Usage

### Custom Transformations
```python
from src.etl.transformer import DataTransformer

transformer = DataTransformer()
result = transformer.aggregate_daily_sales(orders)
recommendations = transformer._generate_recommendations(...)
```

### Batch Processing
```python
from src.loader.db_loader import DBLoader

loader = DBLoader(db_executor)
stats = loader.load_stats
loader.reset_stats()
```

### API Simulation
```python
from src.ingestion.api_simulator import APISimulator

orders = APISimulator.generate_order_batch(100)
transactions = APISimulator.generate_transaction_batch(50)
response = APISimulator.simulate_api_call('orders', {'limit': 10})
```

## 🔄 Airflow Integration (Optional)

See `pipeline/airflow_dag.py` for scheduled execution:
```python
# Define Airflow DAG for scheduled runs
# Schedule: Daily at 2 AM
```

## 📄 License

Internal project - Not for distribution

## 👥 Support

- Check logs in `logs/` directory
- Review database `pipeline_runs` table
- Query `data_quality_log` for data issues

## 🎯 Next Steps

1. **Customize schemas**: Update validation schemas in pipeline for your data
2. **Add new data sources**: Extend CSV reader or API simulator
3. **Schedule with Airflow**: Use Airflow DAG for automated runs
4. **Scale to production**: Configure MySQL for replication, implement backups
5. **Add monitoring**: Integrate with monitoring tools (Grafana, Prometheus)
