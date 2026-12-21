import sys
import os
import site


def if_env_active(v_e: str, c_p: str) -> bool:
    in_env: bool = False
    print("\nLABORATORY STATUS:", end=" ")
    if (not v_e or not c_p):
        print("Error retrieving paths")
    elif (not v_e == c_p):
        in_env = True
        print("The laboratory is sealed")
    else:
        print("You are working in the open")
    return in_env


def print_path(in_env: bool, v_e: str, c_p: str) -> None:
    print(f"\nCurrent Python: {c_p}")
    print("Virtual Environment:", end=" ")
    if (in_env):
        print(os.path.basename(v_e))
        print(f"Environment Path: {v_e}")
    else:
        print("None detected")
    print()


def print_state(in_env: bool) -> None:
    if (in_env):
        print("SUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting\nthe global system.")
    else:
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.")
    print()


def print_exit(in_env: bool) -> None:
    if (not in_env):
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print("lab_env\\Scripts\\activate # On Windows")
        print("\nThen run this program again.")
    else:
        print("Reagent installation path:")
        print(site.getsitepackages()[0])


def main() -> None:
    v_e: str = sys.prefix
    c_p: str = sys.base_prefix
    in_env: bool = if_env_active(v_e, c_p)
    print_path(in_env, v_e, c_p)
    print_state(in_env)
    print_exit(in_env)


if __name__ == "__main__":
    main()
