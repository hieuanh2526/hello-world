"""fetch_oecd_sdmx.py

OECD via the Data Explorer SDMX API (https://sdmx.oecd.org/public/rest).
The old OECD.Stat service (stats.oecd.org) was shut down on 1 July 2024,
together with its dataset codes (QNA, MEI, ...).

To find another series: open https://data-explorer.oecd.org, filter the
table, click "Developer API", and copy the agency, dataflow, version and
key. The number of dots in the key is part of the API contract.
OECD limits data downloads to 60 per hour, so keep the cache.
"""

from __future__ import annotations

import io
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

BASE = "https://sdmx.oecd.org/public/rest/data"
# Quarterly real GDP growth, OECD countries
FLOW = "OECD.SDD.NAD,DSD_NAMAIN1@DF_QNA_EXPENDITURE_GROWTH_OECD,1.1"
KEY = "Q..{countries}...B1GQ......G1."   # G1 = growth on previous quarter


def fetch_oecd_qna(out_dir: Path, vintage: str,
                   countries: list[str] | None = None,
                   start: str = "2000-Q1") -> Path:
    """Quarterly real GDP growth, % on previous quarter (NOT annualized)."""
    out_dir.mkdir(parents = True, exist_ok = True)
    target = out_dir / f"oecd_qna_{vintage}.parquet"
    if target.exists():
        return target

    countries = countries or ["USA", "GBR", "DEU", "FRA", "JPN"]
    url = f"{BASE}/{FLOW}/{KEY.format(countries = '+'.join(countries))}"
    resp = requests.get(url, timeout = 60, params = {
        "startPeriod": start,
        "dimensionAtObservation": "AllDimensions",
        "format": "csvfile",
    })
    resp.raise_for_status()   # 404 = no data for this key, 429 = rate limit
    df = pd.read_csv(io.StringIO(resp.text))

    need = {"REF_AREA", "TIME_PERIOD", "OBS_VALUE"}
    if not need <= set(df.columns):
        raise ValueError(f"[oecd] missing columns: {need - set(df.columns)}")
    if missing := set(countries) - set(df["REF_AREA"]):
        raise ValueError(f"[oecd] no data returned for: {sorted(missing)}")
    if df.duplicated(["REF_AREA", "TIME_PERIOD"]).any():
        raise ValueError("[oecd] several series per country; tighten KEY")

    df.to_parquet(target, index = False)
    print(f"[oecd] {len(df):>5} rows -> {target.name}"
          f"  (retrieved {datetime.now(timezone.utc).isoformat(timespec='seconds')})")
    return target


if __name__ == "__main__":
    fetch_oecd_qna(out_dir = Path("data/raw/oecd"),
                   vintage = datetime.now(timezone.utc).date().isoformat())
