import sys
from collections import Counter


def count_words(text):
    """Return a Counter of lowercase word frequencies in text."""
    words = text.lower().split()
    return Counter(words)


def main():
    if len(sys.argv) != 2:
        print("Usage: python wordcount.py <file>")
        sys.exit(1)

    with open(sys.argv[1], encoding="utf-8") as f:
        text = f.read()

    counts = count_words(text)
    for word, n in counts.most_common(10):
        print(f"{word}: {n}")


if __name__ == "__main__":
    main()
