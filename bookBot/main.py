from stats import calculate_word_count, converted, chars_dict_to_sorted_list
import sys


def get_book_text(filepath: str)->str:
    file_content = ""
    with open(filepath) as f:
        file_content = f.read()
    return file_content

def print_report(filepath: str, word_count: int, sorted_list:  list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for character in sorted_list:
        if character[0].isalpha():
            text = f"{character[0]}: {character[1]}"
            print(text)
    print("============= END ===============")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    filepath = sys.argv[1]
    content = get_book_text(filepath)
    calculated = calculate_word_count(content)
    converted_content = converted(content)
    sorted_list = chars_dict_to_sorted_list(converted_content)
    print_report(filepath, calculated, sorted_list)

main()
