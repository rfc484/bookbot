from stats import get_num_words, letter_count
import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename) as f:
    book = f.read()
num_words = get_num_words(book)
print("============ BOOKBOT ============")
print("Analyzing book found at books/frankenstein.txt...")
print("----------- Word Count ----------")
print(f"Found {num_words} total words")
print("--------- Character Count -------")
for entry in letter_count(book).items():
    if entry[0].isalpha():
        print(f"{entry[0]}: {entry[1]}")
print("============= END ===============")