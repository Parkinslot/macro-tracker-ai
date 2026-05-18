import json
from pathlib import Path


PROFILE_FILE = Path("user_profiles.json")


def load_profiles():
    if not PROFILE_FILE.exists():
        return {}

    try:
        with open(PROFILE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return {}


def save_profiles(profiles):
    with open(PROFILE_FILE, "w", encoding="utf-8") as file:
        json.dump(profiles, file, indent=4, ensure_ascii=False)


def save_user_micro_profile(user_id, profile):
    profiles = load_profiles()
    profiles[str(user_id)] = {
        "micro_goals": profile["goals"],
        "active_micro_keys": profile["active_keys"],
    }
    save_profiles(profiles)


def get_user_micro_profile(user_id):
    profiles = load_profiles()
    return profiles.get(str(user_id))