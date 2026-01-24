from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {
    "icao",
    "name",
    "lat_dms",
    "lon_dms",
    "elev_m",
    "status"
}

BASE_DIR = Path(__file__).resolve().parent.parent
AIRAC_PATH = BASE_DIR / "data" / "normalized" / "airac_2402" / "airports.csv"


def load_airac(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="utf-8", sep=";")

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["icao"] = df["icao"].str.strip().str.upper()
    return df


df = load_airac(AIRAC_PATH)
