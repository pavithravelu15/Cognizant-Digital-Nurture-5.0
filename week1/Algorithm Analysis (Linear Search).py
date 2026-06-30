def linear_search(arr, key):
    comparisons = 0

    for i in range(len(arr)):
        comparisons += 1

        if arr[i] == key:
            print("Element found at index", i)
            print("Comparisons:", comparisons)
            return

    print("Element not found")
    print("Comparisons:", comparisons)


numbers = [12, 45, 78, 23, 90]

linear_search(numbers, 23)