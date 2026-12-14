#!/usr/bin/env python3
"""
Yempik Research - Reproducible verification script for:
"Manifattura italiana su commessa 2025 (Pilota 10 bilanci, v1.0)"

Zero external dependencies (Python 3.9+ stdlib only).
Validates schema integrity, recomputes all published aggregates from
datasets/2026-manifattura-su-commessa/pilota-10-bilanci-2025.csv, and
checks every figure published on https://www.yempik.com/ricerca/commesse-manifattura.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "datasets" / "2026-manifattura-su-commessa" / "pilota-10-bilanci-2025.csv"
JSON_PATH = ROOT / "datasets" / "2026-manifattura-su-commessa" / "pilota-10-bilanci-2025.json"

REQUIRED_COLUMNS = [
    "azienda",
    "provincia",
    "principio_contabile",
    "esercizio",
    "dipendenti_medi_art2427",
    "colletti_bianchi",
    "operai",
    "pct_colletti_bianchi",
    "giorni_rimanenze",
    "copertura_acconti_pct",
    "menzione_ai_relazione",
    "nota_pubblica",
]

ALLOWED_PROVINCES = {"TO", "BS", "BG"}
ALLOWED_STANDARDS = {"OIC", "IFRS"}
ALLOWED_AI_STATUS = {"si_operativo", "solo_macro", "no"}


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != REQUIRED_COLUMNS:
            raise AssertionError(
                f"Schema mismatch.\nExpected: {REQUIRED_COLUMNS}\nGot:      {reader.fieldnames}"
            )
        return list(reader)


def verify(rows: list[dict[str, str]]) -> dict:
    assert len(rows) == 10, f"Expected 10 companies, got {len(rows)}"

    total_headcount = 0.0
    total_white = 0.0
    total_blue = 0.0
    white_majority_count = 0

    by_district = {
        "BS_BG": {"companies": 0, "headcount": 0.0, "white": 0.0, "blue": 0.0},
        "TO": {"companies": 0, "headcount": 0.0, "white": 0.0, "blue": 0.0},
    }
    ai_counts = {"si_operativo": 0, "solo_macro": 0, "no": 0}
    standards = {"OIC": 0, "IFRS": 0}
    over_100_advances: list[str] = []

    for r in rows:
        name = r["azienda"].strip()
        prov = r["provincia"].strip()
        std = r["principio_contabile"].strip()
        fy = int(r["esercizio"])
        hc = float(r["dipendenti_medi_art2427"])
        wc = float(r["colletti_bianchi"])
        bc = float(r["operai"])
        pct_wc = float(r["pct_colletti_bianchi"])
        inv_days = int(r["giorni_rimanenze"])
        adv_raw = r["copertura_acconti_pct"].strip()
        ai = r["menzione_ai_relazione"].strip()

        assert name, "Empty company name"
        assert prov in ALLOWED_PROVINCES, f"Unexpected province {prov} for {name}"
        assert std in ALLOWED_STANDARDS, f"Unexpected accounting standard {std} for {name}"
        assert fy == 2025, f"Unexpected fiscal year {fy} for {name}"
        assert ai in ALLOWED_AI_STATUS, f"Unexpected AI status {ai} for {name}"
        assert inv_days > 0, f"Non-positive inventory days for {name}"

        # Tiesse Robot reports point-in-time 31/12/2025 headcount split (53 + 27 = 80; annual avg 78.97 -> 79.0)
        # Other companies may include minor residual categories (apprendisti/altri) in total headcount.
        assert abs((wc + bc) - hc) <= 3.5, (
            f"Headcount mix check failed for {name}: white({wc}) + blue({bc}) vs total({hc})"
        )
        denom = 80.0 if name.startswith("Tiesse Robot") else hc
        computed_pct = round((wc / denom) * 100.0, 1)
        assert abs(computed_pct - pct_wc) <= 0.2, (
            f"White-collar % mismatch for {name}: computed {computed_pct} vs CSV {pct_wc}"
        )

        if adv_raw != "N/D":
            adv = float(adv_raw)
            assert adv >= 0, f"Negative advances coverage for {name}"
            if adv >= 100.0:
                over_100_advances.append(f"{name} ({adv:.1f}%)")

        total_headcount += hc
        total_white += wc
        total_blue += bc
        if wc > bc:
            white_majority_count += 1

        bucket = "TO" if prov == "TO" else "BS_BG"
        by_district[bucket]["companies"] += 1
        by_district[bucket]["headcount"] += hc
        by_district[bucket]["white"] += wc
        by_district[bucket]["blue"] += bc

        ai_counts[ai] += 1
        standards[std] += 1

    wc_pct_agg = round((total_white / total_headcount) * 100.0, 1)
    bc_pct_agg = round((total_blue / total_headcount) * 100.0, 1)
    bs_bg_wc_pct = round((by_district["BS_BG"]["white"] / by_district["BS_BG"]["headcount"]) * 100.0, 1)
    to_wc_pct = round((by_district["TO"]["white"] / by_district["TO"]["headcount"]) * 100.0, 1)

    # Assertions matching published v1.0 report figures
    assert round(total_headcount, 1) == 1192.5, f"Expected 1192.5 headcount, got {total_headcount}"
    assert round(total_white, 1) == 707.5, f"Expected 707.5 white-collar, got {total_white}"
    assert round(total_blue, 1) == 480.0, f"Expected 480.0 blue-collar, got {total_blue}"
    assert wc_pct_agg == 59.3, f"Expected 59.3% white-collar, got {wc_pct_agg}"
    assert bc_pct_agg == 40.3, f"Expected 40.3% blue-collar, got {bc_pct_agg}"
    assert white_majority_count == 9, f"Expected 9/10 white-collar majority, got {white_majority_count}"
    assert bs_bg_wc_pct == 56.5, f"Expected 56.5% BS+BG white-collar (400.0 / 708.0), got {bs_bg_wc_pct}"
    assert to_wc_pct == 63.5, f"Expected 63.5% TO white-collar, got {to_wc_pct}"
    assert ai_counts == {"si_operativo": 3, "solo_macro": 2, "no": 5}, f"Unexpected AI counts: {ai_counts}"
    assert standards == {"OIC": 8, "IFRS": 2}, f"Unexpected standards: {standards}"

    # Verify JSON export matches CSV if present
    if JSON_PATH.exists():
        payload = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        assert len(payload.get("companies", [])) == 10, "JSON export must contain 10 companies"
        assert [c["azienda"] for c in payload["companies"]] == [r["azienda"] for r in rows], (
            "JSON company order/names must match CSV"
        )

    return {
        "companies": len(rows),
        "standards": standards,
        "headcount_total": round(total_headcount, 1),
        "white_collar_total": round(total_white, 1),
        "blue_collar_total": round(total_blue, 1),
        "white_collar_pct": wc_pct_agg,
        "blue_collar_pct": bc_pct_agg,
        "white_collar_majority_companies": white_majority_count,
        "districts": {
            "BS_BG": {
                "companies": by_district["BS_BG"]["companies"],
                "white_collar_pct": bs_bg_wc_pct,
            },
            "TO": {
                "companies": by_district["TO"]["companies"],
                "white_collar_pct": to_wc_pct,
            },
        },
        "advances_over_100_pct": over_100_advances,
        "ai_mentions": ai_counts,
    }


def main() -> int:
    rows = load_rows(CSV_PATH)
    summary = verify(rows)
    print("Yempik Research v1.0 verification PASSED")
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
