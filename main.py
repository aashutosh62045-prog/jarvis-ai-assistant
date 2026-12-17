from dotenv import load_dotenv

from jarvis import Jarvis


def main() -> None:
    load_dotenv()

    try:
        Jarvis().run()
    except RuntimeError as exc:
        print(f"Configuration error: {exc}")
    except KeyboardInterrupt:
        print("\nJARVIS stopped.")


if __name__ == "__main__":
    main()
