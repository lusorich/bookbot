def get_book_text(filepath):
    file_contents = ""
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def get_words_count(text):
    words = text.split()
    return len(words)

def sort_chars(items):
    return items["num"]
        
def get_sorted_dicts(dict):
    dicts = []
    for key in dict:
        dicts.append({"char": key, "num": dict[key]})
    dicts.sort(reverse=True, key=sort_chars)
    return dicts

def get_characters_count(text):
    words = text.split()
    chars_count = {}
    for word in words:
        for char in word:
            char_lowercase = char.lower()
            if char_lowercase.isalpha():
                if (char_lowercase in chars_count):
                  chars_count[char_lowercase] += 1
                else:
                  chars_count[char_lowercase] = 1

    sorted_dicts = get_sorted_dicts(chars_count)
    
    return '\n'.join(f"{item['char']}: {item['num']}" for item in sorted_dicts)

def print_book_info(book_path, words_count, characters_count):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {words_count} total words")
    print("--------- Character Count -------")
    print(characters_count)
    print("============= END ===============")
