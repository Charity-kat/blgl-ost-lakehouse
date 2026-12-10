# THAI BL/GL Entertainment & OST Serverless Data Lakehouse (AWS)
![BL/GL OST Data Lakehouse Banner](WhatsApp%20Image%202026-12-10%20at%2018.36.13.jpg)

An end-to-end medallion-architecture data engineering pipeline built on **Python**, **Amazon S3**, **AWS Glue Data Catalog**, and **Amazon Athena** to ingest, validate, enrich, and analyze engagement metrics for Boys' Love (BL) and Girls' Love (GL) series episodes, trailers, and official soundtracks (OSTs).

## Architecture Overview

```mermaid
flowchart TD
    A[Ingestion Feed] --> B[ingest_ost.py]
    B --> C[Bronze - S3 raw/]
    B --> D[Quarantine - S3 quarantine/]
    B --> E[Silver - S3 processed/]
    E --> F[AWS Glue Catalog]
    F --> G[Athena Gold View]
    G --> H[Dashboard]

    style A fill:#ff6b9d,stroke:#c9184a,stroke-width:2px,color:#ffffff
    style B fill:#3b82f6,stroke:#1e40af,stroke-width:2px,color:#ffffff
    style C fill:#f59e0b,stroke:#92400e,stroke-width:2px,color:#ffffff
    style D fill:#ef4444,stroke:#7f1d1d,stroke-width:2px,color:#ffffff
    style E fill:#22c55e,stroke:#14532d,stroke-width:2px,color:#ffffff
    style F fill:#6366f1,stroke:#312e81,stroke-width:2px,color:#ffffff
    style G fill:#a855f7,stroke:#581c87,stroke-width:2px,color:#ffffff
    style H fill:#14b8a6,stroke:#134e4a,stroke-width:2px,color:#ffffff
