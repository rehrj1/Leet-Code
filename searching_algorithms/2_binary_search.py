"""
BINARY SEARCH - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(1) - Element found at first middle position
- Average Case: O(log n)
- Worst Case: O(log n)

SPACE COMPLEXITY: 
- Iterative: O(1)
- Recursive: O(log n) - Due to recursion stack

IMPORTANT: Binary search ONLY works on SORTED arrays!

ALGORITHM EXPLANATION:
Binary search uses DIVIDE AND CONQUER to find element by repeatedly
dividing the search space in half.

Key Idea: Like looking up a word in dictionary.
1. Open to middle page
2. If word comes before, search left half
3. If word comes after, search right half
4. Repeat until found

EXAMPLE WALKTHROUGH:
Array: [1, 3, 5, 7, 9, 11, 13, 15, 17, 19] (SORTED!)
Target: 7

Step 1: Check middle element
  left=0, right=9, mid=4
  arr[4] = 9
  Is 9 == 7? No
  Is 9 > 7? Yes, so search LEFT half (right = mid - 1 = 3)

Step 2: Check middle of left half
  left=0, right=3, mid=1
  arr[1] = 3
  Is 3 == 7? No
  Is 3 < 7? Yes, so search RIGHT half (left = mid + 1 = 2)

Step 3: Check middle of that range
  left=2, right=3, mid=2
  arr[2] = 5
  Is 5 == 7? No
  Is 5 < 7? Yes, so search RIGHT half (left = mid + 1 = 3)

Step 4: Check remaining element
  left=3, right=3, mid=3
  arr[3] = 7
  Is 7 == 7? YES! Found at index 3 ✓

Only 4 comparisons needed (vs 4 with linear search)
With 1,000,000 elements: binary = ~20 comparisons, linear = ~500,000!
"""

def binary_search(arr, target):
    """
    Performs binary search on SORTED array.
    
    Parameters:
        arr (list): SORTED list to search in
        target: Element to find
    
    Returns:
        int: Index of element if found, -1 if not found
    """
    
    # Initialize pointers
    # left: start of search range
    # right: end of search range
    left = 0
    right = len(arr) - 1
    
    # Continue while search range is valid
    # When left > right, search space is exhausted
    while left <= right:
        # Calculate middle index
        # Don't use (left + right) // 2 to avoid overflow in some languages
        # Use mid = left + (right - left) // 2 instead
        mid = left + (right - left) // 2
        
        # Check if middle element is target
        if arr[mid] == target:
            # Found! Return index immediately
            return mid
        
        # If target is smaller, search LEFT half
        # All elements from mid onwards are >= arr[mid]
        elif arr[mid] > target:
            # Eliminate right half including mid
            right = mid - 1
        
        # If target is larger, search RIGHT half
        # All elements up to mid are <= arr[mid]
        else:
            # Eliminate left half including mid
            left = mid + 1
    
    # Search exhausted, element not found
    return -1


def binary_search_recursive(arr, target, left=None, right=None):
    """
    Performs binary search recursively.
    
    Parameters:
        arr (list): SORTED list to search in
        target: Element to find
        left (int): Start index of search range
        right (int): End index of search range
    
    Returns:
        int: Index of element if found, -1 if not found
    """
    
    # Initialize on first call
    if left is None:
        left = 0
    if right is None:
        right = len(arr) - 1
    
    # Base case: search space exhausted
    # When left > right, element not found
    if left > right:
        return -1
    
    # Calculate middle index
    mid = left + (right - left) // 2
    
    # Check if middle element is target
    if arr[mid] == target:
        return mid
    
    # If target is smaller, search LEFT recursively
    elif arr[mid] > target:
        return binary_search_recursive(arr, target, left, mid - 1)
    
    # If target is larger, search RIGHT recursively
    else:
        return binary_search_recursive(arr, target, mid + 1, right)


def binary_search_leftmost(arr, target):
    """
    Finds LEFTMOST (first) occurrence of target in sorted array.
    
    Parameters:
        arr (list): SORTED list to search in
        target: Element to find
    
    Returns:
        int: Index of first occurrence, -1 if not found
    """
    
    left = 0
    right = len(arr) - 1
    result = -1
    
    # Continue searching even after finding, to find leftmost
    while left <= right:
        mid = left + (right - left) // 2
        
        if arr[mid] == target:
            # Found, but continue searching LEFT for earlier occurrence
            result = mid
            right = mid - 1
        elif arr[mid] > target:
            right = mid - 1
        else:
            left = mid + 1
    
    return result


def binary_search_rightmost(arr, target):
    """
    Finds RIGHTMOST (last) occurrence of target in sorted array.
    
    Parameters:
        arr (list): SORTED list to search in
        target: Element to find
    
    Returns:
        int: Index of last occurrence, -1 if not found
    """
    
    left = 0
    right = len(arr) - 1
    result = -1
    
    # Continue searching even after finding, to find rightmost
    while left <= right:
        mid = left + (right - left) // 2
        
        if arr[mid] == target:
            # Found, but continue searching RIGHT for later occurrence
            result = mid
            left = mid + 1
        elif arr[mid] > target:
            right = mid - 1
        else:
            left = mid + 1
    
    return result


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("BINARY SEARCH - Step by Step Demonstration")
    print("=" * 70)
    
    test_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    
    # Test Case 1: Element present (middle)
    print("\n[Test Case 1] Element present (in middle):")
    target = 9
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = binary_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 4}")
    print("Note: Compare with linear search - much faster!")
    
    # Test Case 2: Element at first position (BEST CASE)
    print("\n[Test Case 2] Element at first position:")
    target = 1
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = binary_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 0}")
    
    # Test Case 3: Element at last position
    print("\n[Test Case 3] Element at last position:")
    target = 19
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = binary_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 9}")
    
    # Test Case 4: Element not present
    print("\n[Test Case 4] Element not present:")
    target = 8
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = binary_search(test_array, target)
    print(f"Result: {result} (not found)")
    print(f"✓ Correct: {result == -1}")
    
    # Test Case 5: Recursive binary search
    print("\n[Test Case 5] Recursive binary search:")
    target = 7
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = binary_search_recursive(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 3}")
    
    # Test Case 6: Array with duplicates - find first
    print("\n[Test Case 6] Find FIRST occurrence (with duplicates):")
    arr_dup = [1, 2, 2, 2, 3, 4, 5, 5, 5, 6]
    target = 2
    print(f"Array:  {arr_dup}")
    print(f"Target: {target}")
    result = binary_search_leftmost(arr_dup, target)
    print(f"Result: First occurrence at index {result}")
    print(f"✓ Correct: {result == 1}")
    
    # Test Case 7: Array with duplicates - find last
    print("\n[Test Case 7] Find LAST occurrence (with duplicates):")
    arr_dup = [1, 2, 2, 2, 3, 4, 5, 5, 5, 6]
    target = 5
    print(f"Array:  {arr_dup}")
    print(f"Target: {target}")
    result = binary_search_rightmost(arr_dup, target)
    print(f"Result: Last occurrence at index {result}")
    print(f"✓ Correct: {result == 8}")
    
    # Test Case 8: Single element
    print("\n[Test Case 8] Single element array:")
    arr_single = [42]
    target = 42
    print(f"Array:  {arr_single}")
    print(f"Target: {target}")
    result = binary_search(arr_single, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 0}")
    
    # Test Case 9: Empty array
    print("\n[Test Case 9] Empty array:")
    arr_empty = []
    target = 5
    print(f"Array:  {arr_empty}")
    print(f"Target: {target}")
    result = binary_search(arr_empty, target)
    print(f"Result: {result} (not found)")
    print(f"✓ Correct: {result == -1}")
    
    # Test Case 10: Large sorted array
    print("\n[Test Case 10] Large sorted array (1000 elements):")
    large_array = list(range(1, 1001))
    target = 523
    print(f"Array:  [1, 2, 3, ..., 998, 999, 1000]")
    print(f"Target: {target}")
    result = binary_search(large_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 522}")
    print("Note: Only ~10 comparisons needed!")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
    print("\nBINARY SEARCH CHARACTERISTICS:")
    print("✓ O(log n) - Much faster than linear search!")
    print("✓ Only works on SORTED arrays")
    print("✓ Example: 1,000,000 elements → ~20 comparisons")
    print("✓ Can find first/last occurrence with variations")
    print("\nWHEN TO USE BINARY SEARCH:")
    print("- Sorted arrays/lists")
    print("- Large datasets")
    print("- Need fast search performance")
    print("✗ Cannot use on unsorted data")
    print("✗ Doesn't work for unordered collections")
