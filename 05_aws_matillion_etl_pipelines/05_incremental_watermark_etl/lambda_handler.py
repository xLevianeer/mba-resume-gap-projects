"""AWS Lambda Handler: Generate Hive-style S3 partition paths from event timestamps."""
from datetime import datetime

def s3_partition_key(table: str, ts_iso: str) -> str:
    dt = datetime.fromisoformat(ts_iso)
    return f"silver/{table}/year={dt.year}/month={dt.month:02d}/day={dt.day:02d}/part.parquet"

def lambda_handler(event, context=None):
    key = s3_partition_key(event.get("table", "orders"), event.get("ts", "2026-12-28T10:00:00"))
    return {"statusCode": 200, "partition_key": key, "new_watermark": event.get("ts")}

if __name__ == "__main__":
    print(lambda_handler({"table": "fact_orders", "ts": "2026-12-28T14:30:00"}))
