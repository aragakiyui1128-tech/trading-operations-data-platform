
# Trading Operations Data Platform

> Project Status: In Development

## 1. Project Overview

An end-to-end Data Engineering and Business Intelligence portfolio project designed to transform synthetic financial trading operations data into reliable and actionable business insights.

The project focuses on withdrawal processing, payment reconciliation, operational efficiency, and data quality.

## 2. Business Background

Financial trading platforms process large volumes of customer withdrawals, payments, and operational records.

Without an integrated data platform, operations teams may face challenges such as:

- Fragmented data across multiple systems
- Inconsistent reporting metrics
- Manual reconciliation
- Delayed identification of operational anomalies
- Limited visibility into withdrawal processing performance

This project aims to address these challenges through structured data pipelines, analytical data models, and interactive dashboards.

## 3. Business Objectives

- Analyze withdrawal volumes and processing efficiency
- Identify operational bottlenecks
- Monitor withdrawal status and processing time
- Reconcile withdrawal and payment records
- Detect data quality issues and anomalies
- Analyze manual and automated processing workflows
- Support data-driven operational decisions

## 4. Dataset

This project uses a fully synthetic dataset.

No real customer records or confidential company data are used.

| Dataset | Rows | Grain |
|---|---:|---|
| synthetic_accounts.csv | 14,500 | One row per account |
| synthetic_withdrawal.csv | 30,000 | One row per withdrawal |
| synthetic_payments.csv | 31,080 | One row per payment component |
| synthetic_audit_log.csv | 164,934 | One row per audit event |

The dataset includes relational structures, one-to-many relationships, raw audit events, split payments, and intentional data quality challenges.

## 5. Planned System Architecture

```text
Synthetic CSV Files
        |
        v
Python ETL Pipeline
        |
        v
Data Cleaning & Validation
        |
        v
PostgreSQL Staging
        |
        v
Data Warehouse
        |
        v
Analytical Data Marts
        |
        v
Power BI Dashboard
        |
        v
Business Insights
```

## 6. Planned Technology Stack

| Technology | Purpose |
|---|---|
| SQL | Data querying, transformation, and analysis |
| Python | Data processing, ETL, and automation |
| PostgreSQL | Database and data warehouse |
| Power BI | Business intelligence and visualization |
| DAX | Business metrics and analytical calculations |
| Git | Version control |
| GitHub | Project documentation and collaboration |

## 7. Data Pipeline (Planned)

The ETL pipeline will include:

- Data extraction from CSV files
- Data type conversion
- Missing value handling
- Duplicate detection
- Business rule validation
- Relational integrity checks
- Database loading
- Logging and error handling
- Repeatable pipeline execution

## 8. Data Modeling (Planned)

The analytical data model will include:

- Fact tables
- Dimension tables
- Star schema
- Analytical data marts
- Documented table relationships
- Data lineage documentation

## 9. Data Quality (Planned)

Planned data quality checks include:

- Primary key uniqueness
- Foreign key integrity
- Missing and invalid values
- Withdrawal and payment reconciliation
- Accounting sign validation
- Timestamp consistency
- Duplicate audit events
- Business rule compliance

## 10. BI Dashboard (Planned)

The Power BI dashboard will focus on:

- Withdrawal volume and amount
- Average withdrawal processing time
- Withdrawal status distribution
- Manual vs. automated processing
- Operational bottlenecks
- Payment reconciliation
- Data quality monitoring

Final KPI definitions will be documented during implementation.

## 11. Project Roadmap

- [x] Define project scope and business objectives
- [x] Prepare synthetic datasets
- [x] Define source data schema
- [x] Document business rules and data dictionary
- [x] Initialize GitHub repository
- [ ] Build PostgreSQL database
- [ ] Develop Python ETL pipeline
- [ ] Implement data quality checks
- [ ] Design analytical data models
- [ ] Build analytical data marts
- [ ] Develop Power BI dashboard
- [ ] Implement logging and error handling
- [ ] Document data lineage
- [ ] Prepare reproducible setup instructions
- [ ] Complete end-to-end demonstration

## 12. Project Status

Last updated: 2026-12-13

The project is currently in active development.

### Implemented Components

- CSV data profiling, including row counts and column inspection.
- Account data validation, including missing and duplicate primary key checks.
- PostgreSQL staging table implementation.
- Loading 14,500 synthetic account records into PostgreSQL using Python and COPY.
- Transaction-based staging table reload.

### Local BI Prototype

- Imported account and withdrawal datasets into Power BI.
- Established relationships between the datasets.
- Created an operational dashboard covering 30,000 withdrawal records.
- Cross-validated withdrawal counts and average processing time using Python.

The BI prototype currently uses CSV files directly and has not yet been integrated with PostgreSQL.

### Published Python Scripts

| Script | Purpose |
|---|---|
| data_profiling.py | Source data profiling |
| data_validation.py | Account primary key validation |
| load_staging.py | PostgreSQL staging data loading |

### Next Steps

- Expand ETL coverage to additional datasets.
- Implement business rule validation.
- Build fact and dimension tables.
- Develop analytical data marts.
- Integrate PostgreSQL with Power BI.
- Implement logging, automated testing, and reproducible setup instructions.

The complete end-to-end data pipeline is not yet implemented.

## 13. Data Privacy

All datasets are generated for educational and portfolio purposes.

The project does not use real customer records, production database exports, confidential business information, or proprietary company rules.
