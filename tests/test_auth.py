import uuid
import pytest
from chatbot.app import app, db, User

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_login_page_renders(client):
    res = client.get('/login')
    assert res.status_code == 200
    assert b"Sign In" in res.data or b"Login" in res.data or b"password" in res.data

def test_register_invalid_email(client):
    res = client.post('/register', data={
        'name': 'Clinician User',
        'email': 'not-an-email',
        'password': 'ValidPassword123!'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"valid clinical email" in res.data or b"error" in res.data

def test_register_short_password(client):
    res = client.post('/register', data={
        'name': 'Clinician User',
        'email': 'doc@hospital.org',
        'password': 'short'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"at least 8 characters" in res.data

def test_register_and_login_success(client):
    email = f"neurologist_{uuid.uuid4().hex[:8]}@hospital.org"
    password = "StrongPassword2026!"
    
    # Register
    res = client.post('/register', data={
        'name': 'Dr. Test Neurologist',
        'email': email,
        'password': password
    }, follow_redirects=True)
    assert res.status_code == 200
    
    # Login
    res = client.post('/login', data={
        'email': email,
        'password': password
    }, follow_redirects=True)
    assert res.status_code == 200
    assert res.request.path == "/dashboard"

    with app.app_context():
        User.query.filter_by(email=email).delete()
        db.session.commit()

def test_protected_routes_redirect_unauthenticated(client):
    # Unauthenticated GET / should redirect to login
    res = client.get('/', follow_redirects=False)
    assert res.status_code == 302
    assert "/login" in res.headers["Location"]
    
    # Unauthenticated GET /dashboard should redirect to login
    res = client.get('/dashboard', follow_redirects=False)
    assert res.status_code == 302
    assert "/login" in res.headers["Location"]


def test_register_enforces_name_length_and_password_complexity(client):
    long_name_email = f"long_{uuid.uuid4().hex[:8]}@hospital.org"
    res_long = client.post('/register', data={
        'name': 'A' * 105,
        'email': long_name_email,
        'password': 'ValidPassword1!'
    }, follow_redirects=True)
    assert res_long.status_code == 200
    assert b"must not exceed 100 characters" in res_long.data

    alpha_only_email = f"alpha_{uuid.uuid4().hex[:8]}@hospital.org"
    res_weak = client.post('/register', data={
        'name': 'Dr. Weak Password',
        'email': alpha_only_email,
        'password': 'onlyalphabeticchars'
    }, follow_redirects=True)
    assert res_weak.status_code == 200
    assert b"include both letters and numbers" in res_weak.data
    with app.app_context():
        assert User.query.filter_by(email=alpha_only_email).first() is None
