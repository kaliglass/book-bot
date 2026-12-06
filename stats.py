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


def sort_on(count_tuple: tuple[str, int]) -> int:
    return count_tuple[1]


def chars_dict_to_sorted_list(char_count: dict[str, int]) -> list[tuple[str, int]]:
    sorted_list = []
    for char, value in char_count.items():
        sorted_list.append((char, value))
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list
