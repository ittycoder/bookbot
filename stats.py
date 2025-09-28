
def get_num_words(sentences):
    words = sentences.split()
    return len(words)

def get_char_counts(text):
    letters = {}
    for letter in text:
        if letter.isalpha():
            if letter.lower() in letters.keys():
                letters[letter.lower()] += 1
            else:
                letters[letter.lower()] = 1
    return letters


def sort_on(items):
    return items["num"]


def sort_letters(letters):
    with_nums = []
    for entry in letters:
        with_nums.append({"char": entry, "num": letters[entry]})
    with_nums.sort(reverse=True, key=sort_on)
    return with_nums
