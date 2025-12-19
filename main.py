import sys
from stats import get_book_text, get_words_count, get_characters_count, get_sorted_dicts, print_book_info 

def main():
    if len(sys.argv) != 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    words_count = get_words_count(book_text)
    characters_count = get_characters_count(book_text)

    print_book_info(book_path, words_count, characters_count)

main()
