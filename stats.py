from collections import Counter

def get_num_words(book):
    """Returns the number of words in the given book text."""
    words = book.split()
    return len(words)

def letter_count(book):
    """Returns the number of letters in the given book text."""
 
    # Convert to lowercase
    book = book.lower()
    
    # Counter does the heavy lifting
    counts = Counter(book)
    entries = dict(counts) # Convert Counter object back to a standard dictionary
    # Sort the items and convert the resulting list of tuples back to a dictionary
    sorted_entries = dict(sorted(entries.items(), reverse=True, key=lambda item: item[1]))
    return sorted_entries
