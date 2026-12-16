import sys
from stats import count_words, count_characters, chars_dict_to_sorted_list

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_path = sys.argv[1]
    book_text = get_book_text(file_path)
    word_count = count_words(book_text)
    sorted_char_counts = chars_dict_to_sorted_list(count_characters(book_text))
    print_report(file_path, word_count, sorted_char_counts)

def get_book_text(file_path: str) -> str:
    with open(file_path, encoding="utf-8") as file:
        return file.read()

def print_report(book_path: str, word_count: int, sorted_list: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for tuple1 in sorted_list:
        if tuple1[0].isalpha():
            print(f"{tuple1[0]}: {tuple1[1]}")
    print("============= END ===============")

if __name__ == "__main__":
    main()