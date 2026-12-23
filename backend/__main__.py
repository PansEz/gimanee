"""Start the site: python -m backend"""

import argparse

from backend.app import create_app, load_models


def main():
    parser = argparse.ArgumentParser(description="Run the GIMANEE website.")
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()
    create_app(*load_models()).run(host="127.0.0.1", port=args.port)


if __name__ == "__main__":
    main()
