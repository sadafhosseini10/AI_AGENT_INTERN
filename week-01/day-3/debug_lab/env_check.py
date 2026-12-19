import sys


def in_virtualenv(prefix, base_prefix):
    return prefix != base_prefix


def version_tuple(version):
    return tuple(int(part) for part in version.split("."))


def get_python_version():
    return sys.version.split()[0]


def check_version(required_version):
    current_version = get_python_version()

    return version_tuple(current_version) >= version_tuple(required_version)


if __name__ == "__main__":
    is_venv = in_virtualenv(sys.prefix, sys.base_prefix)

    print(f"venv active: {is_venv}")
    print(f"Python version: {get_python_version()}")
    print(f"Version check: {check_version('3.8.10')}")

