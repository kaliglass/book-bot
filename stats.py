def count_words(book_text: str) -> int:
    words = book_text.split()
    num_words = len(words)
    return num_words


def count_char(book_text: str) -> dict[str, int]:
    char_count: dict[str, int] = {}
    for char in book_text:
        char = char.lower()
        char_count[char] = char_count.get(char, 0) + 1
    return char_count
