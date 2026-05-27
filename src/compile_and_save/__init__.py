from compile_and_save.helpers import (
    build_as_release,
    copy_to_common_path,
    in_rust_project,
    in_termux,
)


def main() -> None:
    if not in_rust_project():
        print("You must be located in a rust project!")
        return

    if not in_termux():
        print("You are not in a termux environment!")
        print("This package is not implemented for yours.")
        return

    build_as_release()

    copy_to_common_path()
