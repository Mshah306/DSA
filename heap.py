# This function makes sure the heap property is maintained
# for the element at index 'i' (so parent is greater than children)
def heapify(arr, n, i):
    Largest = i              # assume the current element is the largest
    Left = 2 * i + 1         # index of left child
    right = 2 * i + 2        # index of right child

    # check if left child exists and is greater than the parent
    if Left < n and arr[Left] > arr[Largest]:
        Largest = Left

    # check if right child exists and is greater than the current largest
    if right < n and arr[right] > arr[Largest]:
        Largest = right

    # if the largest is not the parent, swap them
    if Largest != i:
        arr[i], arr[Largest] = arr[Largest], arr[i]
        # recursively heapify the affected subtree
        heapify(arr, n, Largest)


# this function actually performs heap sort
def heap_sort(arr):
    n = len(arr)

    # step 1: build a max heap (so the largest element is at the root)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # step 2: remove the largest element one by one from the heap
    for i in range(n - 1, 0, -1):
        # move current root (largest) to the end of the array
        arr[i], arr[0] = arr[0], arr[i]
        # call heapify on the reduced heap to fix the structure
        heapify(arr, i, 0)


# just a helper function to print the array with a message
def display_arr(arr, message="array"):
    print(f"{message}: {arr}")


# main part of the program
if __name__ == "__main__":
    data = [12, 11, 13, 5, 6, 7]   # some random numbers
    display_arr(data, "Original array")  # show before sorting
    heap_sort(data)                       # call the sorting function
    display_arr(data, "Sorted array")     # show after sorting
