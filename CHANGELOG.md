# Changelog

All notable engineering changes to **NeuroScan AI** are documented in this file.

## [2.1.0] - 2026-12-08

### Added
- Stateless HMAC-SHA256 Bearer token authentication helpers and `/api/*` token support
- Multi-class model evaluation utility (`compute_classification_metrics`) and Shannon entropy metrics
- Configurable `DATA_DIR` dataset loading and `smoke_test.py` synthetic PNG CLI runner
- GitHub Actions CI workflow (`.github/workflows/ci.yml`) running `compileall` and `pytest`

### Fixed
- Invoked `init_db(app)` after ORM model declarations so SQLite tables initialize reliably on import
- Replaced hardcoded `D:` drive paths in `utils/data_preprocessing.py` and `main.py`
- Added `.catch()` and `role="alert"` error banners to chat and history UI views

### Security
- Added `SESSION_IDLE_TIMEOUT` enforcement and 401 JSON API responses for expired sessions
- Hardened `/register` name/email bounds and alphanumeric password complexity
- Added `role="tablist"` ARIA semantics and `:focus-visible` accessibility rules
