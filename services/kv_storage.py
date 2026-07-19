from __future__ import annotations

import db
from config import (
    VARIABLES_KIND,
    NOT_EXIST_MSG,
)


def get(key: str) -> str | None:
    entity = db.get_entity(VARIABLES_KIND, key)
    return entity.get("value") if entity else None


def save(key: str, target_value: str | None) -> None:
    if target_value is None:
        db.delete_entity(VARIABLES_KIND, key)
    else:
        db.put_entity(VARIABLES_KIND, key, {"value": target_value})


def formated_response(key: str, value: str | None) -> str:
    rendered_value = value if value is not None else NOT_EXIST_MSG
    return f"{key} = {rendered_value}"
