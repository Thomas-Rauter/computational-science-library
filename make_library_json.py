#!/usr/bin/env python3
"""
Generate library.json from library.ods (robust ODS reader).

Usage:
python3 make_library_json.py library.ods -o library.json

Rules:
- Each sheet name is the top-level directory under root="pdf".
- Each sheet has a header row with columns (case-insensitive):
    REQUIRED: title, type, relpath   (or file)
    OPTIONAL: meta, tags
- Each non-empty row becomes a document entry.

Output:
{
  "title": "...",
  "subtitle": "...",
  "root": "pdf",
  "documents": [ ... ]
}

Requires:
  pip install ezodf
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Dict, List, Optional

import ezodf


REQUIRED = {"title", "type"}
PATH_ALIASES = ["relpath", "file"]  # accept either
OPTIONAL = {"meta", "tags"}
ROOT_SHEETS = {"__ROOT__", "ROOT", "_ROOT_", "_", "TOP"}



def norm(s: str) -> str:
    return str(s).strip().lower()


def cell_str(cell) -> str:
    # ezodf: text written as <text:p> is accessible via plaintext()
    try:
        txt = cell.plaintext()
        if txt is not None:
            return str(txt).strip()
    except Exception:
        pass

    # fallback to value (used if office:value is set)
    v = getattr(cell, "value", None)
    if v is None:
        return ""
    return str(v).strip()


def is_blank(x: str) -> bool:
    return x is None or str(x).strip() == ""


def build_file(root: str, sheet: str, rel: str) -> str:
    rel = rel.strip().lstrip("/")

    # If user already provided full pdf path, respect it
    if rel.startswith(f"{root}/"):
        return rel

    # Special sheet = top-level under root (no sheet prefix)
    if sheet.strip().upper() in {s.upper() for s in ROOT_SHEETS}:
        return f"{root}/{rel}"

    # Normal behavior: pdf/<sheet>/<rel>
    sheet = sheet.strip().strip("/")
    return f"{root}/{sheet}/{rel}"


def read_sheet_as_rows(sheet) -> List[List[str]]:
    rows: List[List[str]] = []
    nrows = sheet.nrows()
    ncols = sheet.ncols()
    for r in range(nrows):
        row = [cell_str(sheet[r, c]) for c in range(ncols)]
        rows.append(row)
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ods", help="Path to library.ods")
    ap.add_argument("-o", "--out", default="library.json", help="Output JSON path")
    ap.add_argument("--title", default="Bioinformatics Methods Library")
    ap.add_argument(
        "--subtitle",
        default="Open-access PDF documents on methods for data analysis and modelling in bioinformatics and computational biology.",
    )
    ap.add_argument("--root", default="pdf")
    ap.add_argument("--debug", action="store_true", help="Print parsed sheets/columns")
    args = ap.parse_args()

    doc = ezodf.opendoc(args.ods)

    documents: List[Dict[str, str]] = []
    warnings: List[str] = []

    for sheet in doc.sheets:
        sheet_name = sheet.name

        # Optionally skip an info sheet if present
        if sheet_name.strip().upper() == "__INFO__":
            continue

        rows = read_sheet_as_rows(sheet)
        if not rows:
            continue

        # Find header row (first non-empty row)
        header_row: Optional[List[str]] = None
        header_idx = None
        for i, row in enumerate(rows):
            if any(not is_blank(x) for x in row):
                header_row = row
                header_idx = i
                break

        if header_row is None:
            continue

        headers = [norm(h) for h in header_row]
        if args.debug:
            print(f"[DEBUG] Sheet '{sheet_name}' headers: {headers}")

        # Map header -> column index (first occurrence)
        col_idx: Dict[str, int] = {}
        for j, h in enumerate(headers):
            if h and h not in col_idx:
                col_idx[h] = j

        # Check required columns
        missing_req = [c for c in REQUIRED if c not in col_idx]
        path_col = next((c for c in PATH_ALIASES if c in col_idx), None)

        if missing_req or path_col is None:
            warnings.append(
                f"Sheet '{sheet_name}': missing columns. "
                f"Required={sorted(REQUIRED)} missing={missing_req}; "
                f"need one of {PATH_ALIASES}."
            )
            continue

        # Parse data rows after header
        for r in rows[(header_idx + 1) :]:
            # skip fully empty rows
            if all(is_blank(x) for x in r):
                continue

            def get(col: str) -> str:
                j = col_idx.get(col)
                return "" if j is None or j >= len(r) else str(r[j]).strip()

            title = get("title")
            typ = get("type")
            rel = get(path_col)

            if is_blank(title) and is_blank(typ) and is_blank(rel):
                continue

            if is_blank(title) or is_blank(typ) or is_blank(rel):
                warnings.append(
                    f"Sheet '{sheet_name}': row missing title/type/{path_col} "
                    f"(title='{title}', type='{typ}', {path_col}='{rel}')"
                )
                continue

            meta = get("meta") if "meta" in col_idx else ""
            tags = get("tags") if "tags" in col_idx else ""

            documents.append(
                {
                    "title": title,
                    "type": typ,
                    "file": build_file(args.root, sheet_name, rel),
                    "meta": meta,
                    "tags": tags,
                }
            )

    if warnings:
        sys.stderr.write("WARNINGS:\n")
        for w in warnings[:50]:
            sys.stderr.write(f"  - {w}\n")
        if len(warnings) > 50:
            sys.stderr.write(f"  ... ({len(warnings)-50} more)\n")
        sys.stderr.write("\n")

    out_obj = {
        "title": args.title,
        "subtitle": args.subtitle,
        "root": args.root,
        "documents": documents,
    }

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out_obj, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(documents)} documents to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

