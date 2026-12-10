-- 1. Create Lakehouse Database
CREATE DATABASE IF NOT EXISTS blgl_lakehouse_db;

-- 2. Create Silver-Layer External Table (Partitioned by ingest_date)
CREATE EXTERNAL TABLE IF NOT EXISTS blgl_lakehouse_db.blgl_ost_csv (
  video_id string,
  series_title string,
  genre string,
  pairing string,
  content_type string,
  title string,
  views bigint,
  likes bigint,
  comments bigint,
  ingested_at_utc string,
  engagement_rate_pct double
)
PARTITIONED BY (ingest_date string)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
LOCATION 's3://kat-data-lakehouse-bucket/processed/'
TBLPROPERTIES ('skip.header.line.count'='1');

-- 3. Discover New Date Partitions
MSCK REPAIR TABLE blgl_lakehouse_db.blgl_ost_csv;

-- 4. Gold-Layer Reporting View
CREATE OR REPLACE VIEW blgl_lakehouse_db.top_performing_blgl AS
SELECT
  video_id,
  series_title,
  genre,
  pairing,
  content_type,
  title,
  CAST(views AS BIGINT) AS views,
  CAST(likes AS BIGINT) AS likes,
  CAST(comments AS BIGINT) AS comments,
  CAST(engagement_rate_pct AS DOUBLE) AS engagement_rate_pct,
  ingest_date
FROM blgl_lakehouse_db.blgl_ost_csv
ORDER BY CAST(engagement_rate_pct AS DOUBLE) DESC;

-- 5. Analytical Aggregation Query
SELECT
  genre,
  content_type,
  COUNT(*) AS total_videos,
  SUM(CAST(views AS BIGINT)) AS total_views,
  SUM(CAST(likes AS BIGINT)) AS total_likes,
  ROUND(AVG(CAST(engagement_rate_pct AS DOUBLE)), 2) AS avg_engagement_pct
FROM blgl_lakehouse_db.blgl_ost_csv
GROUP BY genre, content_type
ORDER BY total_views DESC;