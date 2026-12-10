# BL/GL Entertainment & OST Serverless Data Lakehouse (AWS)


An end-to-end medallion-architecture data engineering pipeline built on **Python**, **Amazon S3**, **AWS Glue Data Catalog**, and **Amazon Athena** to ingest, validate, enrich, and analyze engagement metrics for Boys' Love (BL) and Girls' Love (GL) series episodes, trailers, and official soundtracks (OSTs).

## Architecture Overview

```mermaid
flowchart LR
    A[Ingestion Feed] --> B[ingest_ost.py]
    B --> C[Bronze - S3 raw/]
    B --> D[Quarantine - S3 quarantine/]
    B --> E[Silver - S3 processed/]
    E --> F[AWS Glue Catalog]
    F --> G[Athena Gold View]
    G --> H[Dashboard]

    style A fill:#ffdde1,stroke:#ff6b9d,stroke-width:2px
    style B fill:#dbeafe,stroke:#3b82f6,stroke-width:2px
    style C fill:#fef3c7,stroke:#f59e0b,stroke-width:2px
    style D fill:#fee2e2,stroke:#ef4444,stroke-width:2px
    style E fill:#dcfce7,stroke:#22c55e,stroke-width:2px
    style F fill:#e0e7ff,stroke:#6366f1,stroke-width:2px
    style G fill:#f3e8ff,stroke:#a855f7,stroke-width:2px
    style H fill:#ccfbf1,stroke:#14b8a6,stroke-width:2px
```
