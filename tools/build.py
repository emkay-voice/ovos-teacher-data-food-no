"""Build food.json from Matvaretabellen's open API (Mattilsynet).

    python tools/build.py

Each food the teacher knows is one chosen food (its foodId), so a number can
always be traced back to matvaretabellen.no.
"""
import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import convert, write  # noqa: E402

API = "https://matvaretabellen.no/api/en/foods.json"
OUT = Path(__file__).resolve().parents[1] / "ovos_teacher_data_food_no" / "data" / "food.json"

FOODS = {
    "carrot": "06.036", "broccoli": "06.748", "cucumber": "06.010", "lettuce": "06.059", "onion": "06.042",
    "tomato": "06.069", "apple": "06.529", "banana": "06.525", "orange": "06.520", "pear": "06.760",
    "bread": "05.060", "rye_bread": "05.273", "rice": "05.289", "potato": "06.096", "chicken": "03.481",
    "fish": "04.347", "egg": "02.001", "beans": "06.252", "lentils": "06.105", "milk": "01.231",
    "cheese": "01.027", "yoghurt": "01.011", "butter": "08.005", "oil": "08.235", "sweets": "09.106",
    "cake": "05.111", "fizzy_drink": "13.045", "salmon": "04.220", "beef": "03.138", "nuts": "06.107",
    "peas": "06.027", "spinach": "06.064", "kiwi": "06.539", "blueberries": "06.502", "avocado": "06.524",
    "chocolate": "09.133", "milk_chocolate": "09.017", "crisps": "06.007", "orange_juice": "06.568", "honey": "09.003",
    "liver_paste": "03.471", "peanut_butter": "06.559",
}
CODES = {"Protein": "protein", "Fett": "fat", "Karbo": "carbohydrate", "Fiber": "fibre", "Mono+Di": "sugar",
         "Vit C": "vitamin_c", "Vit A": "vitamin_a", "Vit D": "vitamin_d", "Vit B12": "vitamin_b12",
         "Folat": "folate", "Ca": "calcium", "Fe": "iron", "K": "potassium", "Na": "sodium",
         "Mg": "magnesium", "Zn": "zinc"}


def main(path=None):
    if path:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    else:
        req = urllib.request.Request(API, headers={"User-Agent": "emkay-voice data build"})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.load(r)
    by_id = {f["foodId"]: f for f in data["foods"]}
    foods = {}
    for food, fid in FOODS.items():
        f = by_id[fid]
        values = {"energy_kcal": convert(f["calories"]["quantity"], "kcal", "energy_kcal"),
                  "energy_kj": convert(f["energy"]["quantity"], "kJ", "energy_kj")}
        for c in f["constituents"]:
            if c["nutrientId"] in CODES and c.get("quantity") is not None:
                values[CODES[c["nutrientId"]]] = convert(c["quantity"], c.get("unit"), CODES[c["nutrientId"]])
        entry = {"code": fid, "name": f["foodName"], "per_100g": values}
        stk = [p for p in f.get("portions", []) if p.get("portionUnit") == "stk"]
        if stk:
            entry["piece"] = {"kind": "piece", "grams": round(stk[0]["quantity"])}
        foods[food] = entry
    write(OUT, META, foods)


META = json.loads(Path(__file__).with_name("meta.json").read_text(encoding="utf-8"))

if __name__ == "__main__":
    main(*sys.argv[1:])
