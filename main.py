import os
from sys import argv
from stats import get_char_counts, get_num_words, sort_letters

def get_book_text(filepath):
    with open(filepath, 'r') as f:
        file_content = f.read()
    return file_content


def main(book_path):
    book_content = get_book_text(book_path)
    num_words = get_num_words(book_content)
    char_count = sort_letters(get_char_counts(book_content))
    print(char_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for entry in char_count:
        print(f"{entry['char']}: {entry['num']}")
    print("============= END ===============")


if __name__ == "__main__":
    print(argv)
    if len(argv) != 2:
        exit("Usage: python3 main.py <path_to_book>")

    if not (os.path.exists(argv[1])):
        exit("Book not found")
    main(argv[1])
