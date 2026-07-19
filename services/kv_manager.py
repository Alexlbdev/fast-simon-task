from config import NOT_EXIST_MSG
from services import kv_storage


def get_kv(key: str) -> str:
    value = kv_storage.get(key)
    return value if value is not None else NOT_EXIST_MSG


def set_kv(key: str, value: str) -> str:
    kv_storage.save(key, value)
    return kv_storage.formated_response(key, value)
