"""AWS Lambda Handler: Validate incoming S3 CSV schema & route valid/quarantine."""
import json
REQUIRED_COLS = {"order_id", "order_date", "sales", "profit"}

def validate_record_header(headers: list[str]) -> dict:
    present = {h.strip().lower() for h in headers}
    missing = sorted(REQUIRED_COLS - present)
    return {"valid": len(missing) == 0, "missing_columns": missing}

def lambda_handler(event, context=None):
    headers = event.get("headers", [])
    bucket = event.get("bucket", "enterprise-lake-bronze")
    key = event.get("key", "orders/daily.csv")
    check = validate_record_header(headers)
    dest_prefix = "silver/validated/" if check["valid"] else "quarantine/schema_error/"
    return {"statusCode": 200 if check["valid"] else 422, "body": json.dumps({"source": f"s3://{bucket}/{key}", "routed_to": dest_prefix + key, **check})}

if __name__ == "__main__":
    print(lambda_handler({"headers": ["order_id", "order_date", "sales", "profit"]}))
