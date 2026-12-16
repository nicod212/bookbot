def count_words(book_text: str) -> int:
    words = book_text.split()
    return len(words)

def count_characters(book_text: str) -> dict[str, int]:
    char_counts = {}

    for char in book_text.lower():
        char_counts[char] = char_counts.get(char, 0) + 1

    return char_counts

def sort_on(character: tuple[str, int]) -> int:
    return character[1]

def chars_dict_to_sorted_list(
    count_chars: dict[str, int]
) -> list[tuple[str, int]]:
    return sorted(
        count_chars.items(),
        key=sort_on,
        reverse=True
    )