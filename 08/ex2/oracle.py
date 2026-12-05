import os
import sys


def main() -> int:
    print("ORACLE STATUS: Reading the Matrix...\n")
    try:
        from dotenv import load_dotenv
    except ImportError:
        print("Install python-dotenv with: python -m pip install "
              "-r requirements.txt")
        return 1

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    try:
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as settings:
                load_dotenv(stream=settings, override=False)
            print("Loaded .env (environment variables take precedence).")
        else:
            print("No .env file. Reading the process environment.")
    except (OSError, UnicodeError):
        print("Could not read the .env file.", file=sys.stderr)
        return 1

    mode = os.getenv("MATRIX_MODE", "development").strip().lower()
    if mode not in {"development", "production"}:
        print("MATRIX_MODE must be development or production.")
        return 1
    default_level = "DEBUG" if mode == "development" else "WARNING"
    level = os.getenv("LOG_LEVEL", default_level).strip().upper()
    if level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
        print("LOG_LEVEL must be DEBUG, INFO, WARNING, ERROR or CRITICAL.")
        return 1

    print(f"\nMode: {mode}\nLog Level: {level}")
    print("Diagnostics: local development" if mode == "development"
          else "Diagnostics: minimal production output")
    required = ("DATABASE_URL", "API_KEY", "ZION_ENDPOINT")
    missing = [key for key in required if not os.getenv(key, "").strip()]
    if missing:
        print(f"Missing configuration: {', '.join(missing)}")
        print("Set the variables or copy .env.example to .env and edit it.")
        return 1
    print("Database: configured\nAPI key: configured\nZion endpoint: set")
    print("\nThe Oracle sees all configurations.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
