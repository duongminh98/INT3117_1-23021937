# run_tests.py
import pandas as pd
import argparse
import datetime
from pathlib import Path
from Solution_phase3 import shipping_rates  

def convert_number(val):
    if isinstance(val, datetime.datetime):
        return (val - datetime.datetime(1899, 12, 30)).days
    try:
        return float(val)
    except Exception:
        return val

def run_tests(in_file, out_file):
    df = pd.read_excel(in_file, header=None)

    actual, review = [], []

    for _, r in df.iterrows():
        d = convert_number(r[1])   # distance
        w = convert_number(r[0])   # weight
        m = r[2]                   # membership
        e = r[3]                   # expected
        exp_kind, exp_val = None, None
        if pd.notna(e):
            s = str(e).strip().lower()
            if "invalid" in s:
                exp_kind = "invalid"
            else:
                try:
                    exp_val = int(round(float(s.replace(",", "").split()[0])))
                    exp_kind = "value"
                except Exception:
                    exp_kind, exp_val = None, None

        try:
            act = shipping_rates(d, w, m)
            actual.append(act)
            if exp_kind == "invalid":
                review.append("Failed")
            elif exp_kind == "value":
                review.append("Passed" if act == exp_val else "Failed")
            else:
                review.append("")
        except ValueError:
            actual.append("invalid")
            if exp_kind == "invalid":
                review.append("Passed")
            elif exp_kind == "value":
                review.append("Failed")
            else:
                review.append("")

    df["Actual Output"] = actual
    df["Review"] = review
    df.to_excel(out_file, index=False, header=False)
    print(f"✅ Đã xuất file: {out_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--in", dest="in_file", required=True, help="Input Excel file (Testcase.xlsx)")
    parser.add_argument("--out", dest="out_file", default="test_results.xlsx", help="Output Excel file")
    args = parser.parse_args()

    run_tests(Path(args.in_file), Path(args.out_file))
