"""AWS Lambda Handler: Parse DLQ failure events & route severity-based SNS alerts."""
import json

def classify_severity(retries: int, rows_failed: int) -> str:
    if retries >= 3 or rows_failed >= 1000: return "P1_PAGE_ONCALL"
    if rows_failed >= 100: return "P2_SLACK_WARN"
    return "P3_LOG_ONLY"

def lambda_handler(event, context=None):
    sev = classify_severity(int(event.get("retries", 0)), int(event.get("rows_failed", 0)))
    return {"statusCode": 200, "severity": sev, "pipeline": event.get("pipeline", "unknown")}

if __name__ == "__main__":
    print(lambda_handler({"pipeline": "orders_cdc", "retries": 3, "rows_failed": 420}))
