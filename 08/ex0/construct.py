import os
import site
import sys


def show_packages(label: str, prefix: str) -> None:
    print(f"\n{label} package locations:")
    for path in site.getsitepackages([prefix]):
        print(path)


def main() -> None:
    in_venv = sys.prefix != sys.base_prefix
    status = ("Welcome to the construct" if in_venv
              else "You're still plugged in")
    print(f"MATRIX STATUS: {status}\n")
    print(f"Current Python: {sys.executable}")
    if in_venv:
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You're in a virtual environment!")
        show_packages("Virtual environment", sys.prefix)
    else:
        print("Virtual Environment: None detected")
        print("\nWARNING: You're in the global environment!")
        print("\nTo enter the construct, run:")
        print("python3 -m venv matrix_env")
        print("source matrix_env/bin/activate  # Unix")
        print(r"matrix_env\Scripts\activate.bat  # Windows Command Prompt")
        print("Then run this program again.")
    show_packages("Global", sys.base_prefix)


if __name__ == "__main__":
    main()
