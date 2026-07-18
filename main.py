from stats import chars_dict_to_sorted_list, get_book_text, count_words, count_chars, print_report
import sys

def main():
    if len(sys.argv) >=2:
        text = get_book_text(sys.argv[1])

        counter = count_words(text)
        slist = chars_dict_to_sorted_list(count_chars(text))

        print_report(sys.argv[1], counter, slist)
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
main()
