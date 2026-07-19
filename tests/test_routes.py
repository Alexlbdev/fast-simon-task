import pytest
from main import app
from config import (
    VARIABLES_KIND,
    NOT_EXIST_MSG,
)
import db


@pytest.fixture
def client(monkeypatch):
    """
    Flask test client with fake datastore patched on db.py.
    """
    store = {
        VARIABLES_KIND: {},
    }

    class FakeKey:
        def __init__(self, name):
            self.name = name

    class FakeEntity(dict):
        def __init__(self, key, data):
            super().__init__(data)
            self.key = key

    def fake_get_entity(kind, id):
        entity_data = store[kind].get(id)
        if entity_data is None:
            return None
        return FakeEntity(FakeKey(id), entity_data)

    def fake_put_entity(kind, id, data):
        store[kind][id] = dict(data)
        return FakeEntity(FakeKey(id), dict(data))

    def fake_delete_entity(kind, id):
        store[kind].pop(id, None)

    monkeypatch.setattr(db, "get_entity", fake_get_entity)
    monkeypatch.setattr(db, "put_entity", fake_put_entity)
    monkeypatch.setattr(db, "delete_entity", fake_delete_entity)

    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_route_get_and_set(client):
    res = client.get("/get?name=a")
    assert res.status_code == 200
    assert res.data.decode("utf-8") == NOT_EXIST_MSG

    res = client.get("/set?name=a&value=10")
    assert res.status_code == 200
    assert res.data.decode("utf-8") == "a = 10"

    res = client.get("/get?name=a")
    assert res.status_code == 200
    assert res.data.decode("utf-8") == "10"


def test_route_validation(client):
    res = client.get("/get")
    assert res.status_code == 400

    res = client.get("/set?name=a")
    assert res.status_code == 400
    res = client.get("/set?value=10")
    assert res.status_code == 400
