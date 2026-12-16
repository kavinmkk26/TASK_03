import csv, sys
from pathlib import Path
P=Path(__file__).with_name("input_practice_data.csv")
H=["event_id","asset","service","severity","event_type","decision"]
def validate(path):
    if not path.exists(): return False,"Input file is missing"
    with path.open(newline="",encoding="utf-8") as f:
        r=csv.DictReader(f)
        if r.fieldnames != H: return False,"Header/field constraint failed"
        rows=list(r)
    if not rows: return False,"Input contains no records"
    for n,x in enumerate(rows,2):
        if not all((x.get(k) or "").strip() for k in H): return False,f"Missing value at CSV row {n}"
        if x["severity"] not in {"low","medium","high"}: return False,f"Invalid severity at CSV row {n}"
        if x["decision"] not in {"allow","deny","review"}: return False,f"Invalid decision at CSV row {n}"
    return True,f"Accepted {len(rows)} records"
if __name__=="__main__":
    ok,msg=validate(P); print(("PASS: " if ok else "FAIL: ")+msg); sys.exit(0 if ok else 1)
