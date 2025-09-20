def get_num_words(s):
    return len(s.split())

def get_char_counts(s):
    s = s.lower()
    char_to_counts = {}
    for char in s:
        char_to_counts[char] = char_to_counts.get(char, 0) + 1
    return char_to_counts

def sort_on(items):
    return items["num"]

def get_sorted_counts(d):
    result = []
    for char, count in d.items():
        result.append({"char": char, "num" : count})
    result.sort(reverse=True, key=sort_on)
    
    return result