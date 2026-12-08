"""
Tests for GET /api/stages clinical reference endpoint.
"""
from chatbot.app import app


def test_api_get_stages_returns_gds_reference():
    app.config['TESTING'] = True
    with app.test_client() as client:
        resp = client.get('/api/stages')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['count'] >= 4
        assert 'NonDemented' in data['stages']
        assert 'MildDemented' in data['stages']
