from importlib import import_module
import sys


def compare_dependencies() -> bool:
    packages = {"numpy": "Numerical computation",
                "pandas": "Data manipulation",
                "matplotlib": "Visualization"}
    ready = True
    print("\nChecking dependencies:")
    for name, purpose in packages.items():
        try:
            module = import_module(name)
            print(f"[OK] {name} ({module.__version__}) - {purpose} ready")
        except (ImportError, OSError, ValueError) as error:
            print(f"[ERROR] Cannot load {name}: {error}")
            ready = False
    print("\npip installs requirements.txt into the current environment:")
    print("  python -m pip install -r requirements.txt")
    print("Poetry manages a project environment and locks resolved versions:")
    print("  poetry install\n  poetry run python loading.py")
    return ready


def analyze_matrix() -> None:
    import numpy as np
    import matplotlib

    pd = import_module("pandas")
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    print("\nAnalyzing Matrix data...")
    rng = np.random.default_rng(42)
    frame = pd.DataFrame({"signal": rng.normal(50, 5, size=1000)})
    frame["moving_average"] = frame["signal"].rolling(25).mean()
    print(f"Processing {len(frame)} data points...")
    print(f"Mean signal strength: {np.mean(frame['signal'].to_numpy()):.2f}")
    print("Generating visualization...")
    figure, axis = plt.subplots()
    try:
        axis.plot(frame.index, frame["signal"], alpha=0.4, label="Signal")
        axis.plot(frame.index, frame["moving_average"], label="25-sample mean")
        axis.set(title="Matrix telemetry", xlabel="Sample", ylabel="Signal")
        axis.legend()
        figure.tight_layout()
        figure.savefig("matrix_analysis.png")
    finally:
        plt.close(figure)


def main() -> int:
    print("LOADING STATUS: Loading programs...")
    if not compare_dependencies():
        return 1
    try:
        analyze_matrix()
    except (ImportError, OSError, ValueError) as error:
        print(f"Analysis failed: {error}", file=sys.stderr)
        return 1
    print("\nAnalysis complete!\nResults saved to: matrix_analysis.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
