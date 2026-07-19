from typing import Any
from google.cloud import datastore

_client = None


def get_client() -> datastore.Client:
    global _client
    if _client is None:
        _client = datastore.Client()
    return _client


def get_entity(kind: str, id: str | int) -> datastore.Entity | None:
    key = get_client().key(kind, id)
    return get_client().get(key)


def put_entity(kind: str, id: str | int, data: dict[str, Any]) -> datastore.Entity:
    key = get_client().key(kind, id)
    entity = datastore.Entity(key=key)
    entity.update(data)
    get_client().put(entity)
    return entity


def delete_entity(kind: str, id: str | int) -> None:
    key = get_client().key(kind, id)
    get_client().delete(key)
