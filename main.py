import sys

from app.controller.app_controller import AppController


def main() -> None:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdin.reconfigure(encoding="utf-8")
    AppController().run()


if __name__ == "__main__":
    main()
