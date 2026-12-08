import argparse
import os
import requests
from pathlib import Path

BASE = os.getenv("NEUROSCAN_BASE_URL", "http://127.0.0.1:5000")


def build_parser():
    """Build CLI argument parser for the NeuroScan end-to-end smoke test."""
    parser = argparse.ArgumentParser(description="Run NeuroScan AI HTTP smoke test")
    parser.add_argument("--base-url", default=BASE, help="Target server base URL")
    parser.add_argument("--email", default="tester@example.com", help="Clinician test email")
    parser.add_argument("--password", default="password123", help="Clinician test password")
    parser.add_argument("--timeout", type=int, default=15, help="HTTP request timeout in seconds")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    base_url = args.base_url.rstrip("/")
    s = requests.Session()
    email = args.email
    password = args.password

    # 1) Register (ignore if already exists)
    try:
        r = s.post(f"{base_url}/register", data={
            'name': 'Smoke Tester', 'email': email, 'password': password
        }, allow_redirects=True, timeout=args.timeout)
        print('Register status:', r.status_code)
    except Exception as e:
        print('Register error:', e)

    # 2) Login
    r = s.post(f"{base_url}/login", data={'email': email, 'password': password}, allow_redirects=True, timeout=args.timeout)
    print('Login status:', r.status_code)
    if r.status_code != 200:
        print('Login failed, response length:', len(r.text))

    # 3) Upload sample image
    sample = Path(__file__).parents[1] / 'chatbot' / 'static' / 'uploads' / 'd2.avif'
    if not sample.exists():
        print('Sample image not found:', sample)
        return

    with open(sample, 'rb') as f:
        files = {'file': (sample.name, f, 'image/avif')}
        r = s.post(f"{base_url}/", files=files, allow_redirects=True, timeout=max(args.timeout, 60))
        print('Upload response status:', r.status_code)
        print('Upload response length:', len(r.text))

    # 4) Call chat
    try:
        r = s.post(f"{base_url}/chat", json={'message': 'Hello, I have questions about the scan.'}, timeout=args.timeout)
        print('/chat status:', r.status_code, 'json:', r.json())
    except Exception as e:
        print('Chat error:', e)

if __name__ == '__main__':
    main()
