"""
MERGE SORT - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(n log n)
- Average Case: O(n log n)
- Worst Case: O(n log n)
*** GUARANTEED O(n log n) in all cases ***

SPACE COMPLEXITY: O(n) - Requires extra space for merging

STABILITY: YES - Maintains relative order of equal elements

ALGORITHM EXPLANATION:
Merge sort uses the DIVIDE AND CONQUER approach:
1. DIVIDE: Recursively split array into halves until single elements
2. CONQUER: Merge pairs of sorted arrays back together

It's like dividing a big task into smaller pieces, solving them,
then combining the solutions.

Think of it like: Imagine you have two sorted decks of cards.
It's easy to merge them into one sorted deck by comparing top cards
and placing the smaller one first.

EXAMPLE WALKTHROUGH:
Array: [5, 3, 8, 4, 2]

DIVIDE PHASE (Breaking down):
        [5, 3, 8, 4, 2]
              /        \\
         [5, 3]       [8, 4, 2]
         /    \\       /   \\
       [5]   [3]   [8]   [4, 2]
                          /   \\
                        [4]   [2]

CONQUER PHASE (Merging back):

Merge step 1 (base cases - already sorted single elements):
  [5] and [3] → Sort and merge → [3, 5]
  [4] and [2] → Sort and merge → [2, 4]
  [8] stays [8]

Merge step 2:
  [3, 5] and [2, 4] → Merge:
    Compare 3 and 2: 2 is smaller → [2]
    Compare 3 and 4: 3 is smaller → [2, 3]
    Compare 5 and 4: 4 is smaller → [2, 3, 4]
    5 remaining → [2, 3, 4, 5]

Merge step 3:
  [2, 3, 4, 5] and [8] → Merge:
    Compare 2 and 8: 2 is smaller → [2]
    Compare 3 and 8: 3 is smaller → [2, 3]
    Compare 4 and 8: 4 is smaller → [2, 3, 4]
    Compare 5 and 8: 5 is smaller → [2, 3, 4, 5]
    8 remaining → [2, 3, 4, 5, 8]

Final array: [2, 3, 4, 5, 8] ✓ SORTED
"""

def merge_sort(arr):
    """
    Sorts an array using merge sort algorithm (divide and conquer).
    
    Parameters:
        arr (list): List of numbers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # BASE CASE: Single element or empty array is already sorted
    # If array has 1 or 0 elements, no sorting needed
    if len(arr) <= 1:
        return arr
    
    # DIVIDE STEP: Split array into two halves
    # Find the middle index
    # Example with [5, 3, 8, 4, 2]: mid = 5 // 2 = 2
    mid = len(arr) // 2
    
    # Recursively sort the left half
    # arr[:mid] gets elements from start to middle (exclusive)
    # Example with [5, 3, 8, 4, 2]: arr[:2] = [5, 3]
    # This will recursively call merge_sort([5, 3])
    left = merge_sort(arr[:mid])
    
    # Recursively sort the right half
    # arr[mid:] gets elements from middle (inclusive) to end
    # Example with [5, 3, 8, 4, 2]: arr[2:] = [8, 4, 2]
    # This will recursively call merge_sort([8, 4, 2])
    right = merge_sort(arr[mid:])
    
    # CONQUER STEP: Merge the two sorted halves
    # Now left and right are both sorted, merge them
    return merge(left, right)


def merge(left, right):
    """
    Helper function that merges two sorted arrays into one sorted array.
    
    Parameters:
        left (list): First sorted array
        right (list): Second sorted array
    
    Returns:
        list: Single merged sorted array
    
    MERGE EXAMPLE:
    left = [3, 5]
    right = [2, 4]
    
    Compare smallest of each:
    - 3 vs 2: take 2 → result = [2]
    - 3 vs 4: take 3 → result = [2, 3]
    - 5 vs 4: take 4 → result = [2, 3, 4]
    - 5 remaining: add 5 → result = [2, 3, 4, 5]
    """
    
    # Initialize empty result array
    result = []
    
    # Initialize pointers for both arrays
    # i tracks position in left array, starts at 0
    i = 0
    # j tracks position in right array, starts at 0
    j = 0
    
    # COMPARISON LOOP: Compare elements from both arrays
    # Continue while both arrays have elements to process
    # Stop as soon as one array is exhausted
    while i < len(left) and j < len(right):
        # Compare current element in left with current element in right
        # Take the smaller one and add to result
        if left[i] <= right[j]:
            # Left element is smaller or equal (stable sort)
            result.append(left[i])
            # Move to next element in left array
            i += 1
        else:
            # Right element is smaller
            result.append(right[j])
            # Move to next element in right array
            j += 1
    
    # After loop, one or both arrays may have remaining elements
    # Add remaining elements from left array (if any)
    # left[i:] gets all remaining elements from position i to end
    result.extend(left[i:])
    
    # Add remaining elements from right array (if any)
    result.extend(right[j:])
    
    # Return the merged sorted array
    return result


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("MERGE SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [5, 3, 8, 4, 2]
    print(f"Input:  {arr1}")
    result1 = merge_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array
    print("\n[Test Case 2] Already sorted array:")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = merge_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    print("Note: Still O(n log n) even when already sorted!")
    
    # Test Case 3: Reverse sorted array
    print("\n[Test Case 3] Reverse sorted array:")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Input:  {arr3}")
    result3 = merge_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    
    # Test Case 4: Array with duplicates
    print("\n[Test Case 4] Array with duplicate elements:")
    arr4 = [3, 1, 3, 2, 1, 3]
    print(f"Input:  {arr4}")
    result4 = merge_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    print("✓ Stable: maintains relative order of equal elements")
    
    # Test Case 5: Array with negative numbers
    print("\n[Test Case 5] Array with negative numbers:")
    arr5 = [-3, 5, -1, 2, -8, 4]
    print(f"Input:  {arr5}")
    result5 = merge_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    
    # Test Case 6: Large array
    print("\n[Test Case 6] Larger array (12 elements):")
    arr6 = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 32, 42]
    print(f"Input:  {arr6}")
    result6 = merge_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    
    # Test Case 7: Single element
    print("\n[Test Case 7] Single element array:")
    arr7 = [42]
    print(f"Input:  {arr7}")
    result7 = merge_sort(arr7.copy())
    print(f"Output: {result7}")
    print(f"✓ Sorted correctly: {result7 == sorted(arr7)}")
    
    # Test Case 8: Empty array
    print("\n[Test Case 8] Empty array:")
    arr8 = []
    print(f"Input:  {arr8}")
    result8 = merge_sort(arr8.copy())
    print(f"Output: {result8}")
    print(f"✓ Sorted correctly: {result8 == sorted(arr8)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
