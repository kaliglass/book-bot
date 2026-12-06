from stats import chars_dict_to_sorted_list, count_char, count_words


def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    num_words = count_words(text)
    print(f"Found {num_words} total words")
    char_count_dict = count_char(text)
    print(chars_dict_to_sorted_list(char_count_dict))


def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents


if __name__ == "__main__":
    main()
