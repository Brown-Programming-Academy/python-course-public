def merge(left, right):
    """Merges two sorted lists into one new sorted list."""
    merged = []
    left_index = 0
    right_index = 0

    # Each step takes the smaller of the two current items.
    while left_index < len(left) and right_index < len(right):
        # On a tie, <= takes from the left, so equal items keep their order.
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    # One list is finished, so add what is left of the other.
    # The finished list gives an empty slice, which adds nothing.
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])

    return merged


def merge_sort(numbers):
    """Returns the items of numbers in sorted order, without changing numbers."""
    # Base case: a list of 0 or 1 items is already sorted.
    if len(numbers) <= 1:
        return numbers

    # Divide: sort each half separately.
    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])

    # Conquer: combine the two sorted halves.
    return merge(left, right)


def main():
    numbers = [5, -3, 8, -1, -7, 5, 2]
    sorted_numbers = merge_sort(numbers)
    print(sorted_numbers)


main()
