import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "users.json"


def load_users():
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")

    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_users(users):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(users, file, indent=4, ensure_ascii=False)


def get_users():
    return load_users()


def create_user(data):
    users = load_users()

    next_id = max((user["id"] for user in users), default=0) + 1

    user = {
        "id": next_id,
        "name": data["name"],
        "email": data["email"]
    }

    users.append(user)
    save_users(users)

    return user


def get_user_by_id(user_id):
    users = load_users()

    return next(
        (user for user in users if user["id"] == user_id),
        None
    )


def update_user(user_id, data):
    users = load_users()

    user = next(
        (user for user in users if user["id"] == user_id),
        None
    )

    if user is None:
        return None

    user["name"] = data["name"]
    user["email"] = data["email"]

    save_users(users)

    return user


def delete_user(user_id):
    users = load_users()

    user_index = next(
        (index for index, user in enumerate(users) if user["id"] == user_id),
        None
    )

    if user_index is None:
        return False

    users.pop(user_index)
    save_users(users)

    return True