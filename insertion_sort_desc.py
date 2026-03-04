def insertion_sort_desc(arr):
    """
    Sorting an array in monotonically decreasing order using Insertion Sort.

    Parameters:
    arr (list): The list of numbers to be sorted.

    Returns:
    None: The list is sorted in-place.
    """
    # Loop through each element starting from index 1
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Move elements smaller than key to one position ahead
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# Example usage
if __name__ == "__main__":
    my_array = [5, 2, 9, 1, 5, 6]
    print("Original array:", my_array)
    insertion_sort_desc(my_array)
    print("Sorted array (decreasing):", my_array)

    # Test with another array
    another_array = [10, 3, 7, 4, 8]
    print("Original array:", another_array)
    insertion_sort_desc(another_array)
    print("Sorted array (decreasing):", another_array)