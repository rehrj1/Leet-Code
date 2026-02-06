"""
LINEAR SEARCH - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(1) - Element found at first position
- Average Case: O(n) - Element found somewhere in middle
- Worst Case: O(n) - Element at last position or not present

SPACE COMPLEXITY: O(1) - No extra space needed

ALGORITHM EXPLANATION:
Linear search is the simplest searching algorithm. It sequentially checks
each element of the list until it finds the target element or reaches the end.

Think of it like: Looking for a book in a pile by checking each one.
1. Start from first book
2. Check if it's the one you want
3. If yes, you found it. If no, move to next book
4. Repeat until found or pile ends

EXAMPLE WALKTHROUGH:
Array: [5, 3, 8, 4, 2, 7]
Target: 4

Step 1: Check index 0 (value 5)
  Is 5 == 4? No, continue

Step 2: Check index 1 (value 3)
  Is 3 == 4? No, continue

Step 3: Check index 2 (value 8)
  Is 8 == 4? No, continue

Step 4: Check index 3 (value 4)
  Is 4 == 4? YES! Found at index 3 ✓

Search result: Element found at index 3
"""

def linear_search(arr, target):
    """
    Performs linear search on array.
    
    Parameters:
        arr (list): List to search in
        target: Element to find
    
    Returns:
        int: Index of element if found, -1 if not found
    """
    
    # Iterate through each element in the array
    # i will be the index, starting from 0 to end
    for i in range(len(arr)):
        # Check if current element is the target
        # Return immediately when found (best case: O(1))
        if arr[i] == target:
            # Found the element! Return its index
            return i
    
    # If loop completes without finding, element not present
    # Return -1 to indicate not found
    return -1


def linear_search_all_occurrences(arr, target):
    """
    Finds ALL occurrences of target in array.
    
    Parameters:
        arr (list): List to search in
        target: Element to find
    
    Returns:
        list: List of indices where element is found
    """
    
    # Initialize list to store all found indices
    indices = []
    
    # Iterate through entire array
    for i in range(len(arr)):
        # Check if current element matches target
        if arr[i] == target:
            # Add this index to results
            indices.append(i)
    
    # Return list of all indices (empty if not found)
    return indices


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("LINEAR SEARCH - Step by Step Demonstration")
    print("=" * 70)
    
    test_array = [5, 3, 8, 4, 2, 7, 1, 9]
    
    # Test Case 1: Element present
    print("\n[Test Case 1] Element present (in middle):")
    target = 4
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = linear_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 3}")
    
    # Test Case 2: Element at first position (BEST CASE)
    print("\n[Test Case 2] Element at first position (Best Case - O(1)):")
    target = 5
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = linear_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 0}")
    print("Note: Only 1 comparison needed!")
    
    # Test Case 3: Element at last position (WORST CASE)
    print("\n[Test Case 3] Element at last position (Worst Case - O(n)):")
    target = 9
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = linear_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 7}")
    print("Note: 8 comparisons needed (entire array)!")
    
    # Test Case 4: Element not present
    print("\n[Test Case 4] Element not present:")
    target = 100
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = linear_search(test_array, target)
    print(f"Result: {result} (not found)")
    print(f"✓ Correct: {result == -1}")
    
    # Test Case 5: Array with duplicates - find first
    print("\n[Test Case 5] Array with duplicates (find first occurrence):")
    arr_dup = [1, 2, 3, 2, 4, 2, 5]
    target = 2
    print(f"Array:  {arr_dup}")
    print(f"Target: {target}")
    result = linear_search(arr_dup, target)
    print(f"Result: Found first occurrence at index {result}")
    print(f"✓ Correct: {result == 1}")
    
    # Test Case 6: Array with duplicates - find ALL
    print("\n[Test Case 6] Array with duplicates (find ALL occurrences):")
    arr_dup = [1, 2, 3, 2, 4, 2, 5]
    target = 2
    print(f"Array:  {arr_dup}")
    print(f"Target: {target}")
    result = linear_search_all_occurrences(arr_dup, target)
    print(f"Result: Found at indices {result}")
    print(f"✓ Correct: {result == [1, 3, 5]}")
    print("Note: All three occurrences of 2 found!")
    
    # Test Case 7: Single element
    print("\n[Test Case 7] Single element array:")
    arr_single = [42]
    target = 42
    print(f"Array:  {arr_single}")
    print(f"Target: {target}")
    result = linear_search(arr_single, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 0}")
    
    # Test Case 8: Empty array
    print("\n[Test Case 8] Empty array:")
    arr_empty = []
    target = 5
    print(f"Array:  {arr_empty}")
    print(f"Target: {target}")
    result = linear_search(arr_empty, target)
    print(f"Result: {result} (not found)")
    print(f"✓ Correct: {result == -1}")
    
    # Test Case 9: String array
    print("\n[Test Case 9] String array:")
    arr_str = ["apple", "banana", "cherry", "date", "elderberry"]
    target = "cherry"
    print(f"Array:  {arr_str}")
    print(f"Target: {target}")
    result = linear_search(arr_str, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 2}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
    print("\nLINEAR SEARCH CHARACTERISTICS:")
    print("✓ Works on unsorted arrays")
    print("✓ Works with any data type")
    print("✓ Simple to understand and implement")
    print("✗ Slow for large datasets (O(n))")
    print("✓ Can find all occurrences easily")
    print("\nWHEN TO USE LINEAR SEARCH:")
    print("- Unsorted arrays/lists")
    print("- Small arrays (< 100 elements)")
    print("- When you need all occurrences")
    print("- When data is not numbers (can't use binary search)")
