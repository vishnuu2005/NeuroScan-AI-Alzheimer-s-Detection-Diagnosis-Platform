import os
import sys
import argparse
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Verify Groq LLaMA API connectivity.")
    parser.add_argument("--model", default="llama-3.3-70b-versatile", help="Groq model identifier")
    parser.add_argument("--prompt", default="Say hello.", help="Test prompt message")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    key = os.getenv('GROQ_API_KEY')
    print('GROQ_API_KEY present:', bool(key))
    if not key:
        print('GROQ_API_KEY is not configured; skipping live Groq request.')
        return 1

    try:
        client = Groq(api_key=key)
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": args.prompt}
        ]
        resp = client.chat.completions.create(
            model=args.model,
            messages=messages,
            max_tokens=20,
            timeout=15.0
        )
        print('Response type:', type(resp))
        return 0
    except Exception as e:
        print('Groq exception:', repr(e))
        return 1


if __name__ == '__main__':
    sys.exit(main())
