import importlib


def load_import() -> bool:
    print("\nREAGENT STATUS: Loading reagents...\n")

    check: bool = False
    print("Checking dependencies:")
    try:
        pandas = importlib.import_module("pandas")
        print(f" [OK] pandas ({pandas.__version__}) - Data manipulation ready")
        numpy = importlib.import_module("numpy")
        print(f" [OK] numpy ({numpy.__version__})"
              " - Numerical computation ready")
        check = True
    except (ImportError) as error:
        print(f" [KO] Error in import: {error}")
        check = False
    return check


def print_diff() -> None:
    print("\npip vs Poetry:")
    print("  requirements.txt declares what to install;"
          "pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints,"
          "and Poetry pins the resolved")
    print("  versions in poetry.lock so every install is identical.")


def main() -> None:
    check: bool = load_import()
    print_diff()
    if (check):
        print("\nAll reagents present and accounted for.")
    else:
        print("\nSome reagents are present and duly listed."
              "Others are not available. Please retry...")


if __name__ == "__main__":
    main()
