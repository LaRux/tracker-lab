"""Command-line entry point for tracker_lab."""

from importlib.metadata import version


def main() -> None:
    package_name = "tracker-lab"
    pkg_version = version(package_name)
    print(f"{package_name} version: {pkg_version}")
