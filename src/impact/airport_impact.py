from typing import Dict

def classify_airport_change(change: Dict) -> str:
    change_type = change["change_type"]

    if change_type == "ADD":
        return "MEDIUM"

    if change_type == "REMOVE":
        return "HIGH"

    if change_type == "MODIFY":
        field = change["field"]
        old = change["old_value"]
        new = change["new_value"]

        if field == "status":
            if old == "OPEN" and new == "CLOSED":
                return "CRITICAL"
            if old == "CLOSED" and new == "OPEN":
                return "MEDIUM"
            if old == "CLOSED" and new == "RESTRICTED":
                return "MEDIUM"

        if field in {"lat_dms", "lon_dms"}:
            return "HIGH"

        if field == "elev_m":
            try:
                if abs(float(new) - float(old)) > 5:
                    return "MEDIUM"
            except Exception:
                pass

        if field == "name":
            return "LOW"

    return "LOW"
