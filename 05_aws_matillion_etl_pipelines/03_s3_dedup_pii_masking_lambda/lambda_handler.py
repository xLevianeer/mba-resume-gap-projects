"""AWS Lambda Handler: SHA-256 hash PII & deduplicate CRM customer payloads."""
import hashlib, json

def mask_and_dedup(records: list[dict]) -> list[dict]:
    seen, out = set(), []
    for r in records:
        cid = r["customer_id"]
        if cid in seen: continue
        seen.add(cid)
        out.append({
            "customer_id": cid,
            "email_hash": hashlib.sha256(r["email"].strip().lower().encode()).hexdigest()[:16],
            "segment": r.get("segment", "Unknown"),
        })
    return out

def lambda_handler(event, context=None):
    clean = mask_and_dedup(event.get("records", []))
    return {"statusCode": 200, "deduped_count": len(clean), "records": clean}

if __name__ == "__main__":
    sample = [{"customer_id": "C1", "email": "A@B.com"}, {"customer_id": "C1", "email": "A@B.com"}, {"customer_id": "C2", "email": "x@y.io"}]
    print(json.dumps(lambda_handler({"records": sample}), indent=2))
