import io
import sys
import argparse
import requests
from PIL import Image

BASE = "http://127.0.0.1:5000"


def build_synthetic_mri_png(width=224, height=224):
    """Generates an in-memory grayscale PNG image for end-to-end smoke testing."""
    buf = io.BytesIO()
    img = Image.new("L", (width, height), color=128)
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Run NeuroScan AI HTTP smoke test.")
    parser.add_argument("--base-url", default=BASE, help="Target server base URL")
    parser.add_argument("--email", default="smoke_tester@example.com", help="Smoke test user email")
    parser.add_argument("--password", default="SmokePass123!", help="Smoke test user password")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    base_url = args.base_url.rstrip("/")
    s = requests.Session()

    # 1) Register (ignore if already exists)
    try:
        r = s.post(f"{base_url}/register", data={
            'name': 'Smoke Tester', 'email': args.email, 'password': args.password
        }, allow_redirects=True, timeout=15)
        print('Register status:', r.status_code)
    except Exception as e:
        print('Register error:', e)
        return 1

    # 2) Login
    r = s.post(f"{base_url}/login", data={'email': args.email, 'password': args.password}, allow_redirects=True, timeout=15)
    print('Login status:', r.status_code)
    if r.status_code != 200:
        print('Login failed, response length:', len(r.text))
        return 1

    # 3) Upload synthetic MRI PNG
    mri_buf = build_synthetic_mri_png()
    files = {'file': ('smoke_mri.png', mri_buf, 'image/png')}
    r = s.post(f"{base_url}/", files=files, allow_redirects=True, timeout=60)
    print('Upload response status:', r.status_code)
    if r.status_code != 200:
        return 1

    # 4) Call chat
    try:
        r = s.post(f"{base_url}/chat", json={'message': 'Hello, I have questions about the scan.'}, timeout=20)
        print('/chat status:', r.status_code)
        if r.status_code != 200:
            return 1
    except Exception as e:
        print('Chat error:', e)
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())
