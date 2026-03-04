def insertion_sort_desc(arr):
    """
    Sorting an array in monotonically decreasing order using Insertion Sort.
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Move elements smaller than key to the right
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# Example usage
if __name__ == "__main__":
    my_array = [5, 2, 9, 1, 5, 6]
    insertion_sort_desc(my_array)
    print("Sorted array (decreasing):", my_array)