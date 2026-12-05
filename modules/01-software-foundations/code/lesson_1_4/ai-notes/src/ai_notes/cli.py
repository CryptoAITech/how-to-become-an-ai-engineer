import sys


def word_count(text: str) -> int:
    return len(text.split())


def main() -> None:
    print(word_count(" ".join(sys.argv[1:])))


if __name__ == "__main__":
    main()
