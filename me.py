def linear_search(arr, target):
    # Iterate over each element in the array
    for i in range(len(arr)):
        # Check if the current element matches the target
        if arr[i] ==target:
            return i  # Return the index of the target element
    return -1  # Return -1 if the target is not found

# Example usage:
arr = [10, 20, 30, 40, 50]
target = 30
result = linear_search(arr, target)

if result != -1:
 print(f"Element {target} found at index {result}")
else:
 print(f"Element {target} not found in the array")
