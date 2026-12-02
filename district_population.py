"""2020 Census block-based resident baselines for LAPD reporting districts."""

import csv
from pathlib import Path

from backend_analysis import district_key

SOURCE = "https://censusreporter.org/user_geo/6f83527dd768678b344024c770961fca/"
REFERENCE_FILE = Path(__file__).with_name("rd_population_2020.csv")


def load_district_population(path=REFERENCE_FILE):
    result = {}
    with path.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            code = row["district_id"]
            population = int(row["population_2020"])
            if len(code) != 4 or not code.isascii() or not code.isdigit() or code in result or population < 0:
                raise ValueError(f"Invalid district population entry for {code!r}")
            result[code] = population
    if not result:
        raise ValueError("District population reference is empty")
    return result


def add_district_rates(activity, populations, district_areas, selected_areas):
    """Attach denominators by exact ID and suppress invalid comparisons."""
    result = activity.copy()
    keys = result["Report_District_No"].map(district_key)
    result["population_2020"] = keys.map(populations).astype("Int64")
    selected_areas = set(selected_areas)
    partial = keys.map(lambda code: bool(district_areas.get(code, set()) - selected_areas))
    population = result["population_2020"]
    valid = population.fillna(0).gt(0) & ~partial
    result["offenses_per_100k"] = result["offense_rows"].mul(100_000).div(population.where(valid))
    result["population_note"] = ""
    result.loc[population.isna(), "population_note"] = "No matching 2020 population"
    result.loc[population.eq(0).fillna(False), "population_note"] = "Zero 2020 residents"
    result.loc[population.gt(0).fillna(False) & partial, "population_note"] = "Area filter covers only part of this district"
    return result
