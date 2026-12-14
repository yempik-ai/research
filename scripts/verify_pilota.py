#!/usr/bin/env python3
"""
Yempik Research - Verification script for:
"Manifattura italiana su commessa 2025 (Pilota 10 bilanci, v1.0.2)"

Zero external dependencies (Python 3.9+ stdlib only).
Works on both the GitHub repository layout (`datasets/2026-manifattura-su-commessa/`)
and the Hugging Face dataset mirror layout (`data/` + `metadata/`).

Checks what the public files allow:
1. CSV schema, allowed values, exact rounding (Decimal ROUND_HALF_UP), and explicit
   headcount residual map.
2. Recomputes from the public CSV every headcount aggregate, district headcount share,
   inventory-days median/range, accounting-standard split, and AI classification count.
3. Field-by-field parity across all 120 cells between the CSV and JSON distributions.
4. Internal arithmetic consistency of the economic aggregates declared in the JSON
   (revenues, YoY change, inventory share, inventory days within rounding bounds,
   Brescia+Bergamo EBITDA margin, and like-for-like 9-company advances coverage).

It does NOT recompute economic aggregates from company-level euro values because
company-level revenues, inventories, EBITDA, and advances are intentionally omitted
from the public CSV (derived from the private statutory filing extraction).
"""

from __future__ import annotations

import csv
import json
import statistics
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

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

# Exact headcount residual map: dipendenti_medi_art2427 - (colletti_bianchi + operai).
# Positive values = residual categories (apprentices / altri) in art. 2427 tables (6 heads total).
# Tiesse Robot (-1.0) = category split reported at 31/12/2025 (53 + 27 = 80) against annual avg 78.97 (~79.0).
HEADCOUNT_RESIDUAL = {
    "Buffoli Transfer S.p.A.": 2.0,
    "Belotti S.p.A.": 1.0,
    "Vigel S.p.A.": 3.0,
    "Tiesse Robot S.p.A.": -1.0,
}


def r_half_up(value: float, digits: int = 1) -> float:
    quant = Decimal(1).scaleb(-digits)
    return float(Decimal(str(value)).quantize(quant, rounding=ROUND_HALF_UP))


def day_bounds(inv_m: float, rev_m: float, eps: float = 0.05) -> tuple[int, int]:
    lo = int(r_half_up(((inv_m - eps) / (rev_m + eps)) * 365.0, 0))
    hi = int(r_half_up(((inv_m + eps) / (rev_m - eps)) * 365.0, 0))
    return lo, hi


def resolve_paths() -> tuple[Path, Path]:
    gh_csv = ROOT / "datasets" / "2026-manifattura-su-commessa" / "pilota-10-bilanci-2025.csv"
    gh_json = ROOT / "datasets" / "2026-manifattura-su-commessa" / "pilota-10-bilanci-2025.json"
    if gh_csv.exists() and gh_json.exists():
        return gh_csv, gh_json

    hf_csv = ROOT / "data" / "pilota-10-bilanci-2025.csv"
    hf_json = ROOT / "metadata" / "pilota-10-bilanci-2025.json"
    if hf_csv.exists() and hf_json.exists():
        return hf_csv, hf_json

    raise FileNotFoundError(
        f"Could not locate pilota-10-bilanci-2025 CSV/JSON under {ROOT} "
        "(expected either datasets/2026-manifattura-su-commessa/ or data/ + metadata/)."
    )


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != REQUIRED_COLUMNS:
            raise AssertionError(
                f"Schema mismatch.\nExpected: {REQUIRED_COLUMNS}\nGot:      {reader.fieldnames}"
            )
        return list(reader)


def _csv_val_matches_json(col: str, csv_raw: str, json_val: object) -> bool:
    if col in ("azienda", "provincia", "principio_contabile", "menzione_ai_relazione", "nota_pubblica"):
        return csv_raw.strip() == json_val
    if col in ("esercizio", "giorni_rimanenze"):
        return int(csv_raw) == json_val
    if col == "copertura_acconti_pct":
        if csv_raw.strip() == "N/D":
            return json_val is None
        return isinstance(json_val, (int, float)) and abs(float(csv_raw) - float(json_val)) < 1e-9
    return isinstance(json_val, (int, float)) and abs(float(csv_raw) - float(json_val)) < 1e-9


def verify(csv_path: Path, json_path: Path) -> dict:
    rows = load_rows(csv_path)
    assert len(rows) == 10, f"Expected 10 companies, got {len(rows)}"

    total_headcount = 0.0
    total_white = 0.0
    total_blue = 0.0
    white_outnumbers_blue_count = 0

    by_district = {
        "BS_BG": {"companies": 0, "headcount": 0.0, "white": 0.0, "blue": 0.0},
        "TO": {"companies": 0, "headcount": 0.0, "white": 0.0, "blue": 0.0},
    }
    ai_counts = {"si_operativo": 0, "solo_macro": 0, "no": 0}
    standards = {"OIC": 0, "IFRS": 0}
    inv_days_list: list[int] = []
    cov_values: list[float] = []
    over_100_advances: set[str] = set()

    # A. CSV row-level integrity & exact rounding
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

        expected_residual = HEADCOUNT_RESIDUAL.get(name, 0.0)
        actual_residual = round(hc - (wc + bc), 4)
        assert actual_residual == expected_residual, (
            f"Headcount residual mismatch for {name}: got {actual_residual}, expected {expected_residual}"
        )

        denom = (wc + bc) if name.startswith("Tiesse Robot") else hc
        computed_pct = r_half_up((wc / denom) * 100.0, 1)
        assert computed_pct == pct_wc, (
            f"White-collar % mismatch for {name}: computed {computed_pct} vs CSV {pct_wc}"
        )

        assert (adv_raw == "N/D") == name.startswith("Tiesse Robot"), (
            f"Unexpected N/D advances coverage state for {name}"
        )
        if adv_raw != "N/D":
            adv = float(adv_raw)
            assert adv >= 0.0, f"Negative advances coverage for {name}"
            cov_values.append(adv)
            if adv >= 100.0:
                over_100_advances.add(name)

        inv_days_list.append(inv_days)
        total_headcount += hc
        total_white += wc
        total_blue += bc
        if wc > bc:
            white_outnumbers_blue_count += 1

        bucket = "TO" if prov == "TO" else "BS_BG"
        by_district[bucket]["companies"] += 1
        by_district[bucket]["headcount"] += hc
        by_district[bucket]["white"] += wc
        by_district[bucket]["blue"] += bc

        ai_counts[ai] += 1
        standards[std] += 1

    # B. CSV aggregate recomputations
    wc_pct_agg = r_half_up((total_white / total_headcount) * 100.0, 1)
    bc_pct_agg = r_half_up((total_blue / total_headcount) * 100.0, 1)
    bs_bg_wc_pct = r_half_up((by_district["BS_BG"]["white"] / by_district["BS_BG"]["headcount"]) * 100.0, 1)
    to_wc_pct = r_half_up((by_district["TO"]["white"] / by_district["TO"]["headcount"]) * 100.0, 1)
    inv_days_median = float(statistics.median(inv_days_list))

    assert round(total_headcount, 1) == 1192.5, f"Expected 1192.5 headcount, got {total_headcount}"
    assert round(total_white, 1) == 707.5, f"Expected 707.5 white-collar, got {total_white}"
    assert round(total_blue, 1) == 480.0, f"Expected 480.0 blue-collar, got {total_blue}"
    assert round(total_headcount - total_white - total_blue, 1) == sum(HEADCOUNT_RESIDUAL.values()) == 5.0
    assert wc_pct_agg == 59.3, f"Expected 59.3% white-collar, got {wc_pct_agg}"
    assert bc_pct_agg == 40.3, f"Expected 40.3% blue-collar, got {bc_pct_agg}"
    assert white_outnumbers_blue_count == 9, f"Expected 9/10, got {white_outnumbers_blue_count}"
    assert bs_bg_wc_pct == 56.5, f"Expected 56.5% BS+BG white-collar, got {bs_bg_wc_pct}"
    assert to_wc_pct == 63.5, f"Expected 63.5% TO white-collar, got {to_wc_pct}"
    assert inv_days_median == 161.5, f"Expected 161.5 median days, got {inv_days_median}"
    assert (min(inv_days_list), max(inv_days_list)) == (56, 417)
    assert len(cov_values) == 9 and (min(cov_values), max(cov_values)) == (5.6, 153.7)
    assert over_100_advances == {"Faccin S.p.A.", "Eurotherm S.p.A."}
    assert ai_counts == {"si_operativo": 3, "solo_macro": 2, "no": 5}
    assert standards == {"OIC": 8, "IFRS": 2}

    # C. Full field-by-field CSV <-> JSON parity (120 cells) + aggregate parity
    payload = json.loads(json_path.read_text(encoding="utf-8"))
    assert payload.get("version") == "1.0.2", f"Expected JSON version 1.0.2, got {payload.get('version')}"
    json_companies = payload.get("companies", [])
    assert len(json_companies) == 10, "JSON export must contain 10 companies"

    for row, rec in zip(rows, json_companies):
        for col in REQUIRED_COLUMNS:
            assert col in rec, f"Missing field {col} in JSON record for {row['azienda']}"
            assert _csv_val_matches_json(col, row[col], rec[col]), (
                f"CSV/JSON mismatch on {row['azienda']}.{col}: CSV={row[col]!r} vs JSON={rec[col]!r}"
            )

    agg = payload["aggregates"]
    bb = agg["districts"]["brescia_bergamo"]
    to = agg["districts"]["torino"]

    assert agg["companies_count"] == 10
    assert agg["standards"] == standards
    assert agg["headcount_avg_total"] == round(total_headcount, 1)
    assert agg["white_collar_total"] == round(total_white, 1)
    assert agg["white_collar_pct"] == wc_pct_agg
    assert agg["blue_collar_total"] == round(total_blue, 1)
    assert agg["blue_collar_pct"] == bc_pct_agg
    assert agg["white_collar_outnumbering_blue_collar_companies"] == white_outnumbers_blue_count
    assert agg["inventory_days_median"] == inv_days_median
    assert agg["ai_mentions"] == ai_counts
    assert bb["companies"] == by_district["BS_BG"]["companies"]
    assert bb["white_collar_pct"] == bs_bg_wc_pct
    assert to["companies"] == by_district["TO"]["companies"]
    assert to["white_collar_pct"] == to_wc_pct

    # D. Internal arithmetic consistency of declared economic aggregates in JSON
    assert r_half_up(bb["revenues_2025_eur_m"] + to["revenues_2025_eur_m"], 1) == agg["revenues_2025_eur_m"]
    assert r_half_up(bb["inventory_eur_m"] + to["inventory_eur_m"], 1) == agg["inventory_2025_eur_m"]

    yoy_computed = r_half_up(
        ((agg["revenues_2025_eur_m"] - agg["revenues_2024_eur_m"]) / agg["revenues_2024_eur_m"]) * 100.0, 1
    )
    assert yoy_computed == agg["revenues_yoy_pct"], f"YoY mismatch: {yoy_computed} vs {agg['revenues_yoy_pct']}"

    inv_share_computed = r_half_up((agg["inventory_2025_eur_m"] / agg["revenues_2025_eur_m"]) * 100.0, 1)
    assert inv_share_computed == agg["inventory_share_of_revenues_pct"], (
        f"Inventory share mismatch: {inv_share_computed} vs {agg['inventory_share_of_revenues_pct']}"
    )

    lo_all, hi_all = day_bounds(agg["inventory_2025_eur_m"], agg["revenues_2025_eur_m"])
    assert lo_all <= agg["inventory_days_aggregate"] <= hi_all, (
        f"Aggregate inventory days {agg['inventory_days_aggregate']} outside [{lo_all}, {hi_all}]"
    )
    lo_bb, hi_bb = day_bounds(bb["inventory_eur_m"], bb["revenues_2025_eur_m"])
    assert lo_bb <= bb["inventory_days"] <= hi_bb, (
        f"BS+BG inventory days {bb['inventory_days']} outside [{lo_bb}, {hi_bb}]"
    )
    lo_to, hi_to = day_bounds(to["inventory_eur_m"], to["revenues_2025_eur_m"])
    assert lo_to <= to["inventory_days"] <= hi_to, (
        f"TO inventory days {to['inventory_days']} outside [{lo_to}, {hi_to}]"
    )

    bb_ebitda_pct = r_half_up((bb["ebitda_eur_m"] / bb["revenues_2025_eur_m"]) * 100.0, 1)
    assert bb_ebitda_pct == bb["ebitda_pct"], f"BS+BG EBITDA % mismatch: {bb_ebitda_pct} vs {bb['ebitda_pct']}"

    implied_rev24 = (
        bb["revenues_2025_eur_m"] / (1.0 + bb["revenues_yoy_pct"] / 100.0)
        + to["revenues_2025_eur_m"] / (1.0 + to["revenues_yoy_pct"] / 100.0)
    )
    assert 399.8 <= implied_rev24 <= 400.6, f"Implied 2024 revenue {implied_rev24:.2f} inconsistent with 400.4"

    assert agg["advances_coverage_companies"] == len(cov_values) == 9
    adv_cov_computed = r_half_up(
        (agg["advances_eur_m"] / agg["advances_coverage_inventory_base_eur_m"]) * 100.0, 1
    )
    assert adv_cov_computed == agg["advances_coverage_aggregate_pct"], (
        f"9-company advances coverage mismatch: {adv_cov_computed} vs {agg['advances_coverage_aggregate_pct']}"
    )

    return {
        "version": payload["version"],
        "csv_path": str(csv_path.relative_to(ROOT)),
        "json_path": str(json_path.relative_to(ROOT)),
        "companies": len(rows),
        "standards": standards,
        "headcount_recomputed": {
            "total": round(total_headcount, 1),
            "white_collar": round(total_white, 1),
            "white_collar_pct": wc_pct_agg,
            "blue_collar": round(total_blue, 1),
            "blue_collar_pct": bc_pct_agg,
            "white_collar_outnumbering_blue_collar": white_outnumbers_blue_count,
            "districts": {"BS_BG": bs_bg_wc_pct, "TO": to_wc_pct},
        },
        "economic_aggregates_consistency_checked": {
            "revenues_2025_eur_m": agg["revenues_2025_eur_m"],
            "revenues_yoy_pct": agg["revenues_yoy_pct"],
            "inventory_2025_eur_m": agg["inventory_2025_eur_m"],
            "inventory_share_of_revenues_pct": agg["inventory_share_of_revenues_pct"],
            "inventory_days_aggregate": agg["inventory_days_aggregate"],
            "inventory_days_median": inv_days_median,
            "advances_coverage_9_companies_pct": agg["advances_coverage_aggregate_pct"],
            "advances_over_100_pct": sorted(over_100_advances),
        },
        "ai_mentions_recomputed": ai_counts,
    }


def main() -> int:
    csv_path, json_path = resolve_paths()
    summary = verify(csv_path, json_path)
    print("Yempik Research v1.0.2 verification PASSED (CSV recomputation + 120-cell parity + JSON arithmetic checks)")
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
