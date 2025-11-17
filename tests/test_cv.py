import pytest
from app import create_app
from app.models.cv import get_cv_data

@pytest.fixture
def client():
    app = create_app({"TESTING": True})
    with app.test_client() as c:
        yield c

def test_cv_page_status_and_content(client):
    data = get_cv_data()
    resp = client.get("/cv")
    assert resp.status_code == 200
    assert (data["name"]).encode() in resp.data
