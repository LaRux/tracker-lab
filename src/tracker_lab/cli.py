"""Command-line entry point for tracker_lab."""

from importlib.metadata import version


def main() -> None:
    # TODO: get the installed version of this package from its metadata
    # TODO: print "<package name> <version>"
    package_name = "tracker-lab"
    pkg_version = version(package_name)
    print(f"{package_name} version: {pkg_version}")
