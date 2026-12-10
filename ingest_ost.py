import io
import json
from datetime import datetime, timezone
import boto3
import pandas as pd

BUCKET_NAME = "kat-data-lakehouse-bucket"
REGION = "eu-north-1"

# Sample BL & GL series episodes/trailers + official OST records
SAMPLE_RECORDS = [
    {
        "video_id": "bl_onlyfriends_ost_01",
        "series_title": "Only Friends: Dream On",
        "genre": "BL",
        "pairing": "JossGawin",
        "content_type": "OST",
        "title": "Dream On (Official OST)",
        "views": 1850000,
        "likes": 142000,
        "comments": 8400,
    },
    {
        "video_id": "bl_1000stars_ep01",
        "series_title": "A Tale of Thousand Stars",
        "genre": "BL",
        "pairing": "EarthMix",
        "content_type": "Episode",
        "title": "EP 1 [1/4] (Official)",
        "views": 6420000,
        "likes": 295000,
        "comments": 19200,
    },
    {
        "video_id": "gl_affair_ep01",
        "series_title": "Affair The Series",
        "genre": "GL",
        "pairing": "LookmheeSonya",
        "content_type": "Episode",
        "title": "EP 1 [1/4] (Official)",
        "views": 5180000,
        "likes": 248000,
        "comments": 16500,
    },
    {
        "video_id": "gl_pluto_ost_01",
        "series_title": "Pluto The Series",
        "genre": "GL",
        "pairing": "NamtanFilm",
        "content_type": "OST",
        "title": "A Princess' Tale (Official OST)",
        "views": 2310000,
        "likes": 176000,
        "comments": 9300,
    },
    {
        # Deliberately invalid row (negative views) to test the Quarantine gate
        "video_id": "bad_record_001",
        "series_title": "Unknown Test Series",
        "genre": "BL",
        "pairing": "TestPair",
        "content_type": "Trailer",
        "title": "Corrupted Feed Row",
        "views": -500,
        "likes": 10,
        "comments": 0,
    },
]


def validate_records(records):
    valid, invalid = [], []
    for row in records:
        reasons = []
        if not row.get("video_id"):
            reasons.append("missing_video_id")
        if row.get("genre") not in {"BL", "GL"}:
            reasons.append("invalid_genre")
        if not isinstance(row.get("views"), int) or row["views"] < 0:
            reasons.append("invalid_views")
        if not isinstance(row.get("likes"), int) or row["likes"] < 0:
            reasons.append("invalid_likes")

        if reasons:
            bad_row = dict(row)
            bad_row["quarantine_reason"] = ",".join(reasons)
            invalid.append(bad_row)
        else:
            valid.append(row)
    return valid, invalid


def run_pipeline():
    s3 = boto3.client("s3", region_name=REGION)
    now = datetime.now(timezone.utc)
    date_part = now.strftime("%Y-%m-%d")
    ts = now.strftime("%Y%m%dT%H%M%SZ")

    # 1. Bronze Layer: Upload raw JSON snapshot
    raw_key = f"raw/ingest_date={date_part}/blgl_ost_{ts}.json"
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=raw_key,
        Body=json.dumps(SAMPLE_RECORDS, indent=2).encode("utf-8"),
        ContentType="application/json",
    )
    print(f"[RAW] Uploaded {len(SAMPLE_RECORDS)} records -> s3://{BUCKET_NAME}/{raw_key}")

    # 2. Data Quality Gate
    valid_rows, invalid_rows = validate_records(SAMPLE_RECORDS)

    # 3. Quarantine Layer: Route failed records
    if invalid_rows:
        quarantine_key = f"quarantine/ingest_date={date_part}/bad_blgl_ost_{ts}.json"
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=quarantine_key,
            Body=json.dumps(invalid_rows, indent=2).encode("utf-8"),
            ContentType="application/json",
        )
        print(f"[QUARANTINE] Routed {len(invalid_rows)} bad record(s) -> s3://{BUCKET_NAME}/{quarantine_key}")

   # 4. Silver Layer: Enrich & upload clean CSV
    if valid_rows:
        df = pd.DataFrame(valid_rows)
        df["ingested_at_utc"] = now.isoformat()
        df["engagement_rate_pct"] = ((df["likes"] + df["comments"]) / df["views"] * 100).round(2)

    csv_buffer = io.StringIO()
    df.to_csv(csv_buffer, index=False)
    processed_key = f"processed/ingest_date={date_part}/clean_blgl_ost_{ts}.csv"
    s3.put_object(
            Bucket=BUCKET_NAME,
            Key=processed_key,
            Body=csv_buffer.getvalue().encode("utf-8"),
            ContentType="text/csv",
        )
    print(f"[PROCESSED] Uploaded {len(df)} clean CSV rows -> s3://{BUCKET_NAME}/{processed_key}")
if __name__ == "__main__":
    run_pipeline()

   