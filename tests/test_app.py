import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    '''Test that home page loads'''
    response = client.get('/')
    assert response.status_code == 200
    assert b'Vulnerable Flask App' in response.data

def test_login_page_loads(client):
    '''Test that login page loads'''
    response = client.get('/login')
    assert response.status_code == 200

def test_search_endpoint(client):
    '''Test search endpoint exists'''
    response = client.get('/search?q=test')
    assert response.status_code == 200
