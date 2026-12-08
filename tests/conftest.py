"""
Global Pytest Fixtures and Lifecycle Management for NeuroScan AI.
Ensures an isolated, consistent database schema and application context for all tests.
"""
import pytest
from chatbot.app import app, db


@pytest.fixture(autouse=True)
def ensure_database_schema():
    """
    Autouse fixture that runs before every test in the suite.
    Ensures database tables exist and truncates rows after each test for isolation.
    """
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    with app.app_context():
        db.create_all()
        yield
        try:
            db.session.rollback()
            for table in reversed(db.metadata.sorted_tables):
                db.session.execute(table.delete())
            db.session.commit()
        except Exception:
            try:
                db.session.rollback()
            except Exception:
                pass
