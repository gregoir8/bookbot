from stats import get_num_words, get_char_counts, get_sorted_counts
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()
    
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1]
    text = get_book_text(filepath)
    word_count = get_num_words(text)
    char_counts = get_char_counts(text)
    sorted_counts = get_sorted_counts(char_counts)
    print(f"""============ BOOKBOT ============
Analyzing book found at {filepath}...
----------- Word Count ----------
Found {word_count} total words
--------- Character Count -------""")
    for d in sorted_counts:
        char, num = d["char"], d["num"]
        if char.isalpha():
            print(f"{char}: {num}")
    print("============= END ===============")
    

main()