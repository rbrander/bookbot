def get_num_words(content):
  words = content.split()
  return len(words)

def get_char_counts(content):
  counts = {}
  for char in content:
    lowerChar = char.lower()
    newCount = counts.get(lowerChar, 0) + 1
    counts[lowerChar] = newCount
  return counts

def sort_on(items):
  return items["num"]

def get_sorted_char_counts(char_counts):
  sorted = []
  for char in char_counts:
    sorted.append({ "char": char, "num": char_counts[char] })
  sorted.sort(reverse=True, key=sort_on)
  return sorted