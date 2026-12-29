def reverse_dict(d):
    """Return a new dictionary with the keys and values of d swapped.

    A value that appears more than once becomes a single key,
    and all of its original keys are collected in a tuple.
    The values of d must be hashable.
    """
    grouped = {}
    for key, value in d.items():
        if value not in grouped:
            grouped[value] = []
        grouped[value].append(key)

    result = {}
    for value, keys in grouped.items():
        if len(keys) == 1:
            result[value] = keys[0]
        else:
            result[value] = tuple(keys)

    return result


def main():
    grades = {"Dana": 90, "Yossi": 85, "Noa": 90, "Avi": 70}

    print("Original:", grades)
    print("Reversed:", reverse_dict(grades))


if __name__ == "__main__":
    main()
