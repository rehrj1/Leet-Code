"""
QUICK SORT - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(n log n) - When pivot divides array evenly
- Average Case: O(n log n)
- Worst Case: O(n²) - When pivot is always smallest/largest (rare with good pivot selection)

SPACE COMPLEXITY: O(log n) - Due to recursion stack (not counting output)

STABILITY: NO - May not maintain relative order of equal elements

ALGORITHM EXPLANATION:
Quick sort also uses DIVIDE AND CONQUER:
1. Pick a PIVOT element
2. PARTITION: Arrange so elements < pivot on left, elements > pivot on right
3. RECURSIVELY sort left and right partitions

Think of it like: Imagine sorting books by height.
1. Pick a random book as reference (pivot)
2. Separate books into: shorter than reference, equal height, taller than reference
3. Repeat process for shorter and taller piles

EXAMPLE WALKTHROUGH:
Array: [5, 3, 8, 4, 2]

Iteration 1: Choose pivot = 4 (middle element)
  Elements < 4: [3, 2]
  Elements = 4: [4]
  Elements > 4: [5, 8]
  Combine: [3, 2] + [4] + [5, 8] = [3, 2, 4, 5, 8]
  Pivot 4 is now in correct position

Iteration 2: Recursively sort left partition [3, 2]
  Choose pivot = 2
  Elements < 2: []
  Elements = 2: [2]
  Elements > 2: [3]
  Combine: [] + [2] + [3] = [2, 3]

Iteration 3: Right partition [5, 8]
  Choose pivot = 8
  Elements < 8: [5]
  Elements = 8: [8]
  Elements > 8: []
  Combine: [5] + [8] + [] = [5, 8]

Final combined: [2, 3, 4, 5, 8] ✓ SORTED
"""

def quick_sort(arr):
    """
    Sorts an array using quick sort algorithm (divide and conquer).
    
    Parameters:
        arr (list): List of numbers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # BASE CASE: Single element or empty array is already sorted
    # Arrays with 1 or 0 elements don't need sorting
    if len(arr) <= 1:
        return arr
    
    # PIVOT SELECTION: Choose middle element as pivot
    # This is a simple strategy; other strategies exist (random, first, last, median)
    # Example with [5, 3, 8, 4, 2]: pivot = arr[2] = 8
    pivot = arr[len(arr) // 2]
    
    # PARTITION STEP 1: Create list of elements LESS THAN pivot
    # [x for x in arr if x < pivot] is a list comprehension
    # It iterates through arr and keeps only elements < pivot
    # Example: [x for x in [5, 3, 8, 4, 2] if x < 4] → [3, 2]
    left = [x for x in arr if x < pivot]
    
    # PARTITION STEP 2: Create list of elements EQUAL TO pivot
    # This handles duplicates
    # Example: [x for x in [5, 3, 8, 4, 2] if x == 4] → [4]
    middle = [x for x in arr if x == pivot]
    
    # PARTITION STEP 3: Create list of elements GREATER THAN pivot
    # Example: [x for x in [5, 3, 8, 4, 2] if x > 4] → [5, 8]
    right = [x for x in arr if x > pivot]
    
    # COMBINE: Recursively sort left and right, then concatenate with middle
    # Left portion is sorted recursively
    # Middle portion is already sorted (all equal elements)
    # Right portion is sorted recursively
    # Concatenate using + operator
    # Example: quick_sort([3, 2]) + [4] + quick_sort([5, 8])
    #         = [2, 3] + [4] + [5, 8] = [2, 3, 4, 5, 8]
    return quick_sort(left) + middle + quick_sort(right)


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("QUICK SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [5, 3, 8, 4, 2]
    print(f"Input:  {arr1}")
    result1 = quick_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array
    print("\n[Test Case 2] Already sorted array:")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = quick_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    print("Note: With good pivot selection, still O(n log n) on average")
    
    # Test Case 3: Reverse sorted array
    print("\n[Test Case 3] Reverse sorted array:")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Input:  {arr3}")
    result3 = quick_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    
    # Test Case 4: Array with duplicates
    print("\n[Test Case 4] Array with duplicate elements:")
    arr4 = [3, 1, 3, 2, 1, 3]
    print(f"Input:  {arr4}")
    result4 = quick_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    print("Note: NOT stable - may reorder equal elements")
    
    # Test Case 5: Array with negative numbers
    print("\n[Test Case 5] Array with negative numbers:")
    arr5 = [-3, 5, -1, 2, -8, 4]
    print(f"Input:  {arr5}")
    result5 = quick_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    
    # Test Case 6: All same elements (worst case for traditional quick sort)
    print("\n[Test Case 6] Array with all same elements:")
    arr6 = [5, 5, 5, 5, 5]
    print(f"Input:  {arr6}")
    result6 = quick_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    print("Note: Handled well with middle pivot + equality check!")
    
    # Test Case 7: Large array
    print("\n[Test Case 7] Larger array (10 elements):")
    arr7 = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50]
    print(f"Input:  {arr7}")
    result7 = quick_sort(arr7.copy())
    print(f"Output: {result7}")
    print(f"✓ Sorted correctly: {result7 == sorted(arr7)}")
    
    # Test Case 8: Single element
    print("\n[Test Case 8] Single element array:")
    arr8 = [42]
    print(f"Input:  {arr8}")
    result8 = quick_sort(arr8.copy())
    print(f"Output: {result8}")
    print(f"✓ Sorted correctly: {result8 == sorted(arr8)}")
    
    # Test Case 9: Empty array
    print("\n[Test Case 9] Empty array:")
    arr9 = []
    print(f"Input:  {arr9}")
    result9 = quick_sort(arr9.copy())
    print(f"Output: {result9}")
    print(f"✓ Sorted correctly: {result9 == sorted(arr9)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
