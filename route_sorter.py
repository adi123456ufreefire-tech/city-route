
# HEAP SORT
def heap_sort(routes, key):

    arr = routes.copy()
    n = len(arr)

    # Build max heap
    def heapify(size, root):

        largest = root
        left = 2 * root + 1
        right = 2 * root + 2

        if left < size and arr[left][key] > arr[largest][key]:
            largest = left

        if right < size and arr[right][key] > arr[largest][key]:
            largest = right

        if largest != root:

            arr[root], arr[largest] = (
                arr[largest],
                arr[root]
            )

            heapify(size, largest)

    # Build the heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    # Extract elements
    for i in range(n - 1, 0, -1):

        arr[0], arr[i] = arr[i], arr[0]

        heapify(i, 0)

    return arr


# MERGE SORT
def merge_sort(routes, key):

    if len(routes) <= 1:
        return routes.copy()

    middle = len(routes) // 2

    left = merge_sort(routes[:middle], key)
    right = merge_sort(routes[middle:], key)

    result = []

    i = 0
    j = 0

    # Merge two sorted lists
    while i < len(left) and j < len(right):

        if left[i][key] <= right[j][key]:

            result.append(left[i])
            i += 1

        else:

            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
