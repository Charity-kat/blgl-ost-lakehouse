# BL/GL Entertainment & OST Serverless Data Lakehouse (AWS)

An end-to-end medallion-architecture data engineering pipeline built on **Python**, **Amazon S3**, **AWS Glue Data Catalog**, and **Amazon Athena** to ingest, validate, enrich, and analyze engagement metrics for Boys' Love (BL) and Girls' Love (GL) series episodes, trailers, and official soundtracks (OSTs).

## Architecture Overview

```text
[Ingestion Feed]
       │
       ▼
  ingest_ost.py (Python / Pandas / Boto3)
       ├──► Bronze Layer: s3://<bucket>/raw/ingest_date=YYYY-MM-DD/*.json
       ├──► Quarantine:   s3://<bucket>/quarantine/ingest_date=YYYY-MM-DD/*.json
       └──► Silver Layer: s3://<bucket>/processed/ingest_date=YYYY-MM-DD/*.csv
                                 │
                                 ▼
                    AWS Glue Data Catalog (blgl_ost_csv)
                                 │
                                 ▼
                    Amazon Athena (SQL & Gold View: top_performing_blgl)