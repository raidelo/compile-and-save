import tomllib
from os import getenv
from pathlib import Path
from subprocess import Popen
from typing import Any


def build_as_release() -> None:
    run("cargo build --release")


def copy_to_common_path() -> None:
    run(f"cp target/release/{get_binary_name()} {get_binaries_folder()}")


def run(command: str) -> None:
    cmd = command.split()
    Popen(
        cmd,
        stdin=None,
        stdout=None,
        stderr=None,
    ).wait()


def get_binary_name() -> str:
    return get_project_metadata()["package"]["name"]


def get_project_metadata() -> dict[str, Any]:
    with open("Cargo.toml", "rb") as f:
        return tomllib.load(f)


def get_binaries_folder() -> Path:
    return Path.home().parent / "usr" / "bin"


def in_rust_project() -> bool:
    for file in Path().iterdir():
        if file.name == "Cargo.toml":
            return True
    return False


def in_termux() -> bool:
    return True if getenv("TERMUX_VERSION") is not None else False
