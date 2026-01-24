from typing import List, Dict
import pandas as pd

FIELDS_TO_COMPARE = [
    "name",
    "lat_dms",
    "lon_dms",
    "elev_m",
    "status"
]

def compare_airac(
    prev: pd.DataFrame,
    curr: pd.DataFrame,
    airac_from: str,
    airac_to: str
) -> List[Dict]:

    changes = []

    prev = prev.set_index("icao")
    curr = curr.set_index("icao")

    prev_ids = set(prev.index)
    curr_ids = set(curr.index)

    # ADD
    for icao in curr_ids - prev_ids:
        changes.append({
            "change_type": "ADD",
            "entity": "AIRPORT",
            "icao": icao,
            "field": None,
            "old_value": None,
            "new_value": curr.loc[icao].to_dict(),
            "airac_from": airac_from,
            "airac_to": airac_to
        })

    # REMOVE
    for icao in prev_ids - curr_ids:
        changes.append({
            "change_type": "REMOVE",
            "entity": "AIRPORT",
            "icao": icao,
            "field": None,
            "old_value": prev.loc[icao].to_dict(),
            "new_value": None,
            "airac_from": airac_from,
            "airac_to": airac_to
        })

    # MODIFY
    for icao in prev_ids & curr_ids:
        for field in FIELDS_TO_COMPARE:
            old = prev.loc[icao, field]
            new = curr.loc[icao, field]

            if pd.isna(old) and pd.isna(new):
                continue

            if old != new:
                changes.append({
                    "change_type": "MODIFY",
                    "entity": "AIRPORT",
                    "icao": icao,
                    "field": field,
                    "old_value": old,
                    "new_value": new,
                    "airac_from": airac_from,
                    "airac_to": airac_to
                })
    return changes
