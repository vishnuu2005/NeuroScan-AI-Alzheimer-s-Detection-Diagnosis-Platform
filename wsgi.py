"""
Production WSGI Entrypoint for NeuroScan AI.
Serves the Flask application using Waitress on Windows and Unix environments.
"""
import os
import argparse
from waitress import serve
from chatbot.app import app


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Run NeuroScan AI WSGI server.")
    parser.add_argument("--host", default=os.getenv("HOST", "0.0.0.0"), help="Bind host address")
    parser.add_argument("--port", type=int, default=int(os.getenv("PORT", "5000")), help="Bind TCP port")
    parser.add_argument("--threads", type=int, default=int(os.getenv("WAITRESS_THREADS", "4")), help="Worker thread count")
    return parser.parse_args(argv)


application = app


if __name__ == "__main__":
    args = parse_args()
    print(f"Starting NeuroScan AI WSGI server on http://{args.host}:{args.port} (threads={args.threads})")
    serve(application, host=args.host, port=args.port, threads=args.threads)
