"""Mock-runnable Lambda trigger firing a Matillion job via webhook/API spec."""
import json

def build_matillion_payload(env: str = "prod", job_name: str = "J_ORCH_DAILY_DW") -> dict:
    return {"group": "MBA_Analytics", "project": "Enterprise_DW", "version": "default",
            "job": job_name, "environment": env, "variables": {"v_load_date": "2026-12-28", "v_full_refresh": "false"}}

def lambda_handler(event, context=None):
    payload = build_matillion_payload(event.get("env", "prod"))
    return {"statusCode": 202, "job_triggered": True, "payload": payload}

if __name__ == "__main__":
    print(json.dumps(lambda_handler({"env": "prod"}), indent=2))
