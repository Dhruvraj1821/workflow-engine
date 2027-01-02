import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db import Base, get_db
from app.main import app

TEST_DATABASE_URL = 'sqlite:///./test.db'
test_engine = create_engine(TEST_DATABASE_URL, connect_args={'check_same_thread': False})
TestSessionLocal = sessionmaker(bind=test_engine)


@pytest.fixture()
def client():
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    Base.metadata.drop_all(bind=test_engine)
    app.dependency_overrides.clear()

def test_create_workflow_with_cycle_is_rejected(client):
    payload = {
        "name": "broken",
        "owner_id": "law",
        "steps": [
            {"type": "delay", "name": "a", "seconds": 1, "depends_on": ["b"]},
            {"type": "delay", "name": "b", "seconds": 1, "depends_on": ["a"]},
        ],
    }
    response = client.post("/workflows", json=payload)
    assert response.status_code == 422