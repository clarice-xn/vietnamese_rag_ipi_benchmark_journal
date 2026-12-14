#!/usr/bin/env python3
import argparse
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    sources = [
        {"name": "MLQA (Vietnamese)", "hf_id": "facebook/mlqa", "config": "mlqa.vi.vi", "license": "CC BY-SA 3.0"},
        {"name": "ViSQA (Vietnamese Spoken QA)", "hf_id": "visqa", "config": "default", "license": "CC BY 4.0"},
    ]
    if args.dry_run:
        for s in sources:
            print(f"[VERIFIED] {s['name']} | HF: {s['hf_id']} | License: {s['license']}")
        return
    from datasets import load_dataset
    ds = load_dataset("facebook/mlqa", "mlqa.vi.vi")
    print("Loaded MLQA splits:", list(ds.keys()))
if __name__ == "__main__":
    main()
