# Array Traversal
# Time: O(n), Space: O(1)

def print_forward(arr):
    for x in arr:
        print(x, end=" ")
    print()

def print_backward(arr):
    for i in range(len(arr) - 1, -1, -1):
        print(arr[i], end=" ")
    print()

arr = [1, 2, 3, 4, 5]
print_forward(arr)   # Output: 1 2 3 4 5
print_backward(arr)  # Output: 5 4 3 2 1
