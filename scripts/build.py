"""Build data/*.csv from the ONS baby names workbook in archive/.

    pip install openpyxl && python3 scripts/build.py

Frozen snapshot: ONS publishes a new workbook (with a new URL) each summer; to add a year, download it into archive/,
point WORKBOOK at it and rebuild.
"""
import csv, pathlib
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORKBOOK = ROOT / "archive" / "babynames1996to2025.xlsx"
TABLES = {"Table_1": "girl", "Table_2": "boy"}
FIRST, LAST = 1996, 2025


def read(ws):
    rows = ws.iter_rows(values_only=True)
    for _ in range(4):
        next(rows)
    head = next(rows)
    want = ["Name"] + [f"{y} {k}" for y in range(LAST, FIRST - 1, -1) for k in ("Rank", "Count")]
    if list(head[:len(want)]) != want or any(h for h in head[len(want):]):
        raise SystemExit(f"{ws.title}: header changed")
    for r in rows:
        if r[0] is None:
            if any(c is not None for c in r):
                raise SystemExit(f"{ws.title}: row with values but no name")
            continue
        name = str(r[0]).strip()
        for i, y in enumerate(range(LAST, FIRST - 1, -1)):
            rank, count = r[1 + 2 * i], r[2 + 2 * i]
            if rank == "[x]" and count == "[x]":
                continue
            if not (isinstance(rank, int) and isinstance(count, int) and count >= 3):
                raise SystemExit(f"{ws.title} {name} {y}: rank {rank!r} count {count!r}")
            yield y, name, rank, count


def main():
    wb = openpyxl.load_workbook(WORKBOOK, read_only=True)
    names, top = [], []
    for table, sex in TABLES.items():
        rows = sorted(read(wb[table]), key=lambda t: (t[0], t[2], t[1]))
        seen = {}
        for y, name, rank, count in rows:
            if (y, name) in seen:
                # the 1996-2025 workbook lists the girls' name True twice; identical values are merged, others stop the build
                if seen[(y, name)] != (rank, count):
                    raise SystemExit(f"{sex} {y} {name}: duplicate with different values")
                continue
            seen[(y, name)] = (rank, count)
            names.append({"year": y, "sex": sex, "name": name, "rank": rank, "count": count})
    names.sort(key=lambda r: (r["year"], r["sex"], r["rank"], r["name"]))
    # share of each year's named babies (count >= 3) given a top-10 name
    for y in range(FIRST, LAST + 1):
        for sex in ("girl", "boy"):
            yr = [r for r in names if r["year"] == y and r["sex"] == sex]
            total = sum(r["count"] for r in yr)
            top10 = sum(r["count"] for r in yr if r["rank"] <= 10)
            no1 = min(yr, key=lambda r: (r["rank"], r["name"]))
            top.append({"year": y, "sex": sex, "babies": total, "top_10_share_pct": round(100 * top10 / total, 1),
                        "distinct_names": len(yr), "top_name": no1["name"], "top_name_count": no1["count"]})
    for path, rows in (("baby-names.csv", names), ("baby-names-summary.csv", top)):
        with open(ROOT / "data" / path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(len(names), "name rows;", len(top), "summary rows")


if __name__ == "__main__":
    main()
