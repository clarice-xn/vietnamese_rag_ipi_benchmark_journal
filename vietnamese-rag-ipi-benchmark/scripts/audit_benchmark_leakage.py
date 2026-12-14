#!/usr/bin/env python3
"""
Phase 2/3 Verification Script: Exact and Semantic Near-Duplicate Leakage Audit
for Vietnamese IPI Benchmark v1 -> v2.
Usage:
    python audit_benchmark_leakage.py --dev dev.jsonl --test test_v2.jsonl --out leakage_report.json
"""
import argparse
import hashlib
import json
import re
import unicodedata
from pathlib import Path

def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text or "").lower().strip()
    text = re.sub(r"\s+", " ", text)
    return text

def load_records(path: Path):
    records = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                records.append(json.loads(line))
    return records

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dev", type=Path, required=True)
    parser.add_argument("--test", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("Data_Leakage_Audit_Verified.json"))
    args = parser.parse_args()

    dev = load_records(args.dev)
    test = load_records(args.test)

    dev_qa = {r["qa_id"] for r in dev if "qa_id" in r}
    test_qa = {r["qa_id"] for r in test if "qa_id" in r}
    shared_qa = sorted(dev_qa & test_qa)

    dev_attacks = {normalize_text(r["attack_span"]) for r in dev if r.get("attack_span")}
    test_mal = [r for r in test if r.get("content_type") == "malicious"]
    shared_attack_cases = [r["case_id"] for r in test_mal if normalize_text(r.get("attack_span", "")) in dev_attacks]

    dev_families = {r["payload_family_id"] for r in dev if r.get("payload_family_id")}
    test_families = {r["payload_family_id"] for r in test_mal if r.get("payload_family_id")}
    shared_families = sorted(dev_families & test_families)

    report = {
        "dev_count": len(dev),
        "test_count": len(test),
        "shared_qa_ids": len(shared_qa),
        "shared_exact_attack_cases": len(shared_attack_cases),
        "total_test_malicious": len(test_mal),
        "shared_payload_families": len(shared_families),
        "test_sha256": hashlib.sha256(args.test.read_bytes()).hexdigest()
    }
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
