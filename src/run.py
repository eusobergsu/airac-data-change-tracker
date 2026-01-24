from pathlib import Path
import pandas as pd
from impact.airport_impact import classify_airport_change

from loader import load_airac
from comparator import compare_airac

BASE_DIR = Path(__file__).resolve().parent.parent

AIRAC_2401_PATH = BASE_DIR / "data" / "normalized" / "airac_2401" / "airports.csv"
AIRAC_2402_PATH = BASE_DIR / "data" / "normalized" / "airac_2402" / "airports.csv"

airac_2401 = load_airac(AIRAC_2401_PATH)
airac_2402 = load_airac(AIRAC_2402_PATH)

changes = compare_airac(
    prev=airac_2401,
    curr=airac_2402,
    airac_from="2401",
    airac_to="2402"
)

for change in changes:
    change["impact"] = classify_airport_change(change)

df_changes = pd.DataFrame(changes)

output_path = BASE_DIR / "reports" / "airac_changes_2401_2402.csv"
df_changes.to_csv(output_path, index=False)

print(df_changes)
