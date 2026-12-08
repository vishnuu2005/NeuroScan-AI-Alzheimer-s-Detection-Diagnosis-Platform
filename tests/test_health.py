"""
Automated tests for NeuroScan AI /health and /api/health readiness probes.
"""
from chatbot.app import app


def test_health_endpoint_contract():
    app.config['TESTING'] = True
    with app.test_client() as client:
        resp = client.get('/health')
        assert resp.status_code in (200, 503)
        data = resp.get_json()
        assert data['status'] in ('healthy', 'degraded')
        assert 'database' in data
        assert 'model' in data
        assert 'clinical_ai_service' in data


def test_api_health_endpoint_alias():
    app.config['TESTING'] = True
    with app.test_client() as client:
        resp = client.get('/api/health')
        assert resp.status_code in (200, 503)
        assert 'version' in resp.get_json()
