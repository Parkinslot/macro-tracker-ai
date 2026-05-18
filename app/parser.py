import re


def parse_macros(text: str):
    lower = text.lower().strip()

    calories = 0
    protein = 0
    carbs = 0
    fats = 0

    cal_match = re.search(r"(\d+(?:[.,]\d+)?)\s*(cal|kcal|calorias|calorías)", lower)
    protein_match = re.search(r"(\d+(?:[.,]\d+)?)\s*(p|prote|proteina|proteína)", lower)
    carbs_match = re.search(r"(\d+(?:[.,]\d+)?)\s*(c|carb|carbs|carbohidratos)", lower)
    fats_match = re.search(r"(\d+(?:[.,]\d+)?)\s*(g|grasa|grasas|fat|fats)", lower)

    if cal_match:
        calories = float(cal_match.group(1).replace(",", "."))

    if protein_match:
        protein = float(protein_match.group(1).replace(",", "."))

    if carbs_match:
        carbs = float(carbs_match.group(1).replace(",", "."))

    if fats_match:
        fats = float(fats_match.group(1).replace(",", "."))

    clean = lower
    clean = re.sub(r"\d+(?:[.,]\d+)?\s*(cal|kcal|calorias|calorías)", "", clean)
    clean = re.sub(r"\d+(?:[.,]\d+)?\s*(p|prote|proteina|proteína)", "", clean)
    clean = re.sub(r"\d+(?:[.,]\d+)?\s*(c|carb|carbs|carbohidratos)", "", clean)
    clean = re.sub(r"\d+(?:[.,]\d+)?\s*(g|grasa|grasas|fat|fats)", "", clean)
    clean = re.sub(r"\s+", " ", clean).strip()

    if calories == 0 and protein == 0 and carbs == 0 and fats == 0:
        return None

    return {
        "description": clean or "comida",
        "calories": calories,
        "protein": protein,
        "carbs": carbs,
        "fats": fats,
    }