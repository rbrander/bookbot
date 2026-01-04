import sys
from stats import get_num_words, get_char_counts, get_sorted_char_counts

def get_book_text(file_path):
  with open(file_path) as f:
    return f.read()

def main():
  if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

  book_file_path = sys.argv[1]
  book_text = get_book_text(book_file_path)
  num_words = get_num_words(book_text)
  char_counts = get_char_counts(book_text)
  sorted_char_counts = get_sorted_char_counts(char_counts)

  """
  ============ BOOKBOT ============
  Analyzing book found at books/frankenstein.txt...
  ----------- Word Count ----------
  Found 75767 total words
  --------- Character Count -------
  e: 44538
  """

  print("============ BOOKBOT ============")
  print(f"Analyzing book found at {book_file_path}...")
  print("----------- Word Count ----------")
  print(f"Found {num_words} total words")
  print("--------- Character Count -------")
  for char_count in sorted_char_counts:
    if char_count["char"].isalpha():
      print(f"{char_count["char"]}: {char_count["num"]}")
  print("============= END ===============")

main()
