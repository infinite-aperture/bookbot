def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
        return(file_contents)

def count_words(text):
    words = text.split()
    counter = 0
    for word in words:
        counter += 1
    return counter

def count_chars(text):
    dict = {}
    for char in text:
        char = char.lower()
        if char in dict:
            dict[char] +=1
        else:
            dict[char] = 1
    return(dict)

def sort_on(count: tuple[str,int])->int:
    return count[1]

def chars_dict_to_sorted_list(chardict):
    tlist = []
    for key, val in chardict.items():
        tlist.append((key, val))
    sorted_tlist = sorted(tlist, reverse=True, key=sort_on)
    return sorted_tlist

def print_report(bpath: str, wcount: int, slist: list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {bpath}")
    print("----------- Word Count ----------")
    print(f"Found {wcount} total words")
    print("--------- Character Count -------")
    for item in slist:
        if item[0].isalpha():
            print(f"{item[0]}: {item[1]}")
        else:
            continue
    print("============= END ===============")
