import sys

from stats import chars_dict_to_sorted_list, count_char, count_words


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = count_words(text)
    char_count_dict = count_char(text)
    sorted_list = chars_dict_to_sorted_list(char_count_dict)
    print_report(sorted_list=sorted_list, filepath=book_path, num_words=num_words)


def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents


def print_report(
    sorted_list: list[tuple[str, int]], filepath: str, num_words: int
) -> str:
    print("=" * 10 + "BOOKBOT" + "=" * 10)
    print(f"Analyzing book found at {filepath}...")
    print("-" * 10 + " Word Count " + "-" * 10)
    print(f"Found {num_words} total words")
    print("-" * 5 + " Character Count " + "-" * 5)
    for tup in sorted_list:
        if tup[0].isalpha():
            print(f"{tup[0]}: {tup[1]}")
    print("=" * 10 + "END" + "=" * 10)


if __name__ == "__main__":
    main()
