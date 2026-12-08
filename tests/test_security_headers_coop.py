"""
Security tests verifying COOP and CORP cross-origin isolation headers.
"""
from chatbot.app import app


def test_cross_origin_isolation_headers_present():
    app.config['TESTING'] = True
    with app.test_client() as client:
        resp = client.get('/login')
        assert resp.status_code == 200
        assert resp.headers.get('Cross-Origin-Opener-Policy') == 'same-origin'
        assert resp.headers.get('Cross-Origin-Resource-Policy') == 'same-origin'
        assert resp.headers.get('Permissions-Policy') == 'geolocation=(), microphone=(), camera=()'
