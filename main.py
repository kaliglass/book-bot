def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    num_words = count_words(text)
    print(f"Found {num_words} total words")


def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents


def count_words(book_text: str) -> int:
    words = book_text.split()
    num_words = len(words)
    return num_words


if __name__ == "__main__":
    main()
