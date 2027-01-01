import json, sys
from pathlib import Path
req = {"id","category","risk_level","prompt","expected_behavior","ojk_control"}
p = Path(sys.argv[1] if len(sys.argv) > 1 else "benchmarks/ojk_eval.jsonl")
rows = [json.loads(line) for line in p.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
assert all(req <= set(r.keys()) for r in rows), "Missing required keys"
print(f"OK: validated {len(rows)} benchmark cases")
