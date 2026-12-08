"""
Integration tests for GET /api/scans/export CSV download endpoint.
"""
import json
import uuid
from chatbot.app import app, db, User, Scan


def test_api_export_scans_csv_scoped_and_sanitized():
    app.config['TESTING'] = True
    with app.app_context():
        db.create_all()
        u = User(name="CSV Doc", email=f"csv_{uuid.uuid4().hex[:8]}@clinic.org", password="Password123!")
        db.session.add(u)
        db.session.commit()
        uid = u.id
        scan = Scan(
            user_id=uid,
            prediction="NonDemented",
            confidence=91.2,
            all_probs=json.dumps({"NonDemented": 91.2}),
            model_version="=evil_formula"
        )
        db.session.add(scan)
        db.session.commit()

    with app.test_client() as client:
        with client.session_transaction() as sess:
            sess['user_id'] = uid
        resp = client.get('/api/scans/export')
        assert resp.status_code == 200
        assert 'text/csv' in resp.content_type
        body = resp.data.decode('utf-8')
        assert 'scan_id,prediction,confidence,risk_tier,model_version,created_at' in body
        assert "'=evil_formula" in body

    with app.app_context():
        Scan.query.filter_by(user_id=uid).delete()
        User.query.filter_by(id=uid).delete()
        db.session.commit()
