def calculate_word_count(text: str) -> int:
    return len(text.split())

def converted(text: str) -> dict[str,int]:
    new_dict = {}
    lowercased = text.lower()

    for character in lowercased:
        if character in new_dict:
            new_dict[character] += 1
        else:
            new_dict[character] = 1
    return new_dict

def sort_on(a: tuple[str, int])->int:
    return a[1]

def chars_dict_to_sorted_list(characters_dictionary:dict[str,int])->list[tuple[str,int]]:
    empty = []
    for key, value in characters_dictionary.items():
        empty_tuple = (key, value)
        empty.append(empty_tuple)
    sorted_list = sorted(empty, reverse=True, key=sort_on)
    return sorted_list
