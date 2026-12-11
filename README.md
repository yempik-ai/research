# Yempik Research

Open datasets, machine-readable schemas, and reproducible methodology for **Yempik Research**, the applied industrial observatory of [Yempik](https://www.yempik.com) (Turin, Italy).

All public datasets in this repository are released under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](./LICENSE)** so journalists, researchers, industrial associations, and executives can verify every aggregate figure and reuse the tables with attribution.

## Active studies

| Version | Study | Scope | Interactive report | Dataset |
| --- | --- | --- | --- | --- |
| `v1.0` (2026-12-10) | **Manifattura italiana su commessa (Bilanci 2025)** | 10 official 31/12/2025 financial statements across Turin, Brescia, and Bergamo (359.3M EUR combined revenues, 1,192.5 avg employees) | [yempik.com/ricerca/commesse-manifattura](https://www.yempik.com/ricerca/commesse-manifattura) | [pilota-10-bilanci-2025.csv](./datasets/2026-manifattura-su-commessa/pilota-10-bilanci-2025.csv) |

---

## Key findings: Custom-order manufacturing 2025 (Pilot, v1.0)

*Sintesi in italiano e inglese della prima tranche su 10 costruttori italiani di macchine e impianti su commessa (Torino, Brescia, Bergamo), estratta da 9 fascicoli integrali depositati al Registro Imprese (InfoCamere) e dalla Relazione Finanziaria Annuale 2025 pubblica di Fidia S.p.A.*

1. **59.3% white-collar workforce (art. 2427 c.c.):** Across 1,192.5 average employees, 707.5 are executives, managers, or white-collar engineering/office staff versus 480 shop-floor workers (40.3%). Office and technical staff outnumber blue-collar workers in **9 out of 10 companies** (peaking at 81.0% in Automha, 76.7% in Saet, 73.2% in Fidia, and 66.2% in Tiesse Robot).
2. **202.3M EUR tied up in inventory and work-in-progress (205 days of revenues):** Equivalent to 56% of combined 2025 revenues. Cash resilience depends on customer advances coverage (OIC balance sheet line D.6): Eurotherm holds 56 inventory days covered at **153.7%** by advances, and Faccin holds 132 days covered at **107.3%**.
3. **Sharp district divergence and 6x EBITDA spread at equal scale:** The 6 Lombardy builders (Brescia and Bergamo) grew **+4.4% YoY** to 261.6M EUR with **35.3M EUR aggregate EBITDA (13.5%)**, while the 4 Turin builders contracted **-34.7% YoY** due to the automotive slowdown (with Eurotherm bucking the trend at +23.0%). Within the 31-33M EUR revenue tier, EBITDA ranges up to sixfold, led by Belotti S.p.A. at **31.6% EBITDA** (10.17M EUR, 6.83M EUR net profit, 178,587 EUR value added per employee).
4. **Operational AI adoption in 2025 management reports (3 out of 10):** Only three companies document concrete AI systems in their 2025 *Relazione sulla Gestione*: **Saet S.p.A.** (`InduAgent AI` offline/online technical assistants on induction machines and `DocAI` for 50+ language technical translation across Word manuals, PLC Excel alarm lists, and CAD DXF files), **Fidia S.p.A.** (`ASK FIDIA (AI)` secure generative knowledge base with EKR), and **Buffoli Transfer S.p.A.** (industrial AI and integrated software in R&D). Two cite AI only in macroeconomic GDP context; five make no mention of AI.

### Pilot dataset summary (FY 2025)

| Company | Prov. | Standard | Avg employees | Office & eng. (%) | Inventory days | Advances coverage | AI in 2025 report |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| Automha S.p.A. | BG | OIC | 126.0 | 81.0% | 417 | 78.6% | No reference |
| Saet S.p.A. | TO | OIC | 163.0 | 76.7% | 191 | 82.8% | Operational project |
| Fidia S.p.A. (Parent) | TO | IFRS | 89.5 | 73.2% | 79 | 38.7% | Operational project |
| Tiesse Robot S.p.A. | BS | IFRS | 79.0 | 66.2% | 77 | N/A (IFRS) | Macro context only |
| Faccin S.p.A. | BS | OIC | 107.0 | 58.9% | 132 | 107.3% | No reference |
| Buffoli Transfer S.p.A. | BS | OIC | 87.0 | 55.2% | 296 | 75.1% | Operational project |
| Belotti S.p.A. | BG | OIC | 85.0 | 51.8% | 80 | 69.2% | No reference |
| Eurotherm S.p.A. | TO | OIC | 72.0 | 51.4% | 56 | 153.7% | No reference |
| Vigel S.p.A. | TO | OIC | 160.0 | 50.0% | 347 | 5.6% | Macro context only |
| Gnutti Transfer S.p.A. | BS | OIC | 224.0 | 40.2% | 213 | 48.1% | No reference |
| **Aggregate (10 companies)** | **TO, BS, BG** | **8 OIC, 2 IFRS** | **1,192.5** | **59.3%** | **205** | **66.6%** | **3 operational / 10** |

Full methodological notes and machine-readable metadata live in [`datasets/2026-manifattura-su-commessa/`](./datasets/2026-manifattura-su-commessa/).

---

## Quickstart (Python / Pandas)

```python
import pandas as pd

url = "https://raw.githubusercontent.com/yempik-ai/research/main/datasets/2026-manifattura-su-commessa/pilota-10-bilanci-2025.csv"
df = pd.read_csv(url)
print(df[["azienda", "provincia", "pct_colletti_bianchi", "giorni_rimanenze", "menzione_ai_relazione"]])
```

## How to cite (CC BY 4.0)

GitHub exposes structured APA and BibTeX citations via [`CITATION.cff`](./CITATION.cff). Standard text attribution:

> Yempik Research (2026), "Manifattura su commessa: sei addetti su dieci lavorano in ufficio. Analisi su 10 bilanci ufficiali 2025 tra Torino, Brescia e Bergamo (v1.0)", edited by Raffaele Zarrelli, https://www.yempik.com/ricerca/commesse-manifattura

## Editorial policy, scope limits, and rectifications

All figures and project descriptions derive exclusively from public statutory financial statements for FY 2025 extracted on 10 December 2026 from Registro Imprese (InfoCamere) and Fidia S.p.A. Investor Relations. Raw purchased PDF filings remain outside this public repository. This research is strictly informational and industrial in nature: it does not constitute financial advice, credit evaluation, or commercial judgment on individual companies.

Any cited company wishing to provide context notes, clarifications, or project updates can write to **founders@yempik.ai**.

## About Yempik

- Interactive report and Part 2 anonymous field survey: [https://www.yempik.com/ricerca/commesse-manifattura](https://www.yempik.com/ricerca/commesse-manifattura)
- Yempik website: [https://www.yempik.com](https://www.yempik.com)
- Research lead: [Raffaele Zarrelli](https://www.yempik.com/raffaele-zarrelli) (AI Architect & Founder) with [Simone Bova](https://www.yempik.com/simone-bova) (CTO & Founder)
