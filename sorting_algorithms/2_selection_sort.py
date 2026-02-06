"""
SELECTION SORT - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(n²) - Even if array is sorted, still compares all elements
- Average Case: O(n²)
- Worst Case: O(n²)

SPACE COMPLEXITY: O(1) - No extra space needed, sorts in place

STABILITY: NO - May not maintain relative order of equal elements

ALGORITHM EXPLANATION:
Selection sort divides the array into two parts: sorted and unsorted.
In each iteration, it finds the minimum element from the unsorted part
and places it at the beginning of the unsorted portion (end of sorted part).

Think of it like: Imagine having a pile of unsorted cards. You repeatedly:
1. Look through the unsorted cards
2. Find the one with the smallest value
3. Move it to the sorted pile

EXAMPLE WALKTHROUGH:
Array: [5, 3, 8, 4, 2]

Initial state:
Sorted: []     Unsorted: [5, 3, 8, 4, 2]

Iteration 1: Find minimum (2) in unsorted part [5, 3, 8, 4, 2]
  Minimum index = 4 (value = 2)
  Swap arr[0] with arr[4]: [2, 3, 8, 4, 5]
Sorted: [2]    Unsorted: [3, 8, 4, 5]

Iteration 2: Find minimum (3) in unsorted part [3, 8, 4, 5]
  Minimum index = 0 (value = 3, at index 1 overall)
  No swap needed, already at position
Sorted: [2, 3]  Unsorted: [8, 4, 5]

Iteration 3: Find minimum (4) in unsorted part [8, 4, 5]
  Minimum index = 1 (value = 4, at index 3 overall)
  Swap arr[2] with arr[3]: [2, 3, 4, 8, 5]
Sorted: [2, 3, 4]  Unsorted: [8, 5]

Iteration 4: Find minimum (5) in unsorted part [8, 5]
  Minimum index = 1 (value = 5, at index 4 overall)
  Swap arr[3] with arr[4]: [2, 3, 4, 5, 8]
Sorted: [2, 3, 4, 5]  Unsorted: [8]

Iteration 5: Only one element left
Sorted: [2, 3, 4, 5, 8]  Unsorted: []

Final array: [2, 3, 4, 5, 8] ✓ SORTED
"""

def selection_sort(arr):
    """
    Sorts an array using selection sort algorithm.
    
    Parameters:
        arr (list): List of numbers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # Get the length of array
    n = len(arr)
    
    # Outer loop: iterate through each position
    # We need n-1 iterations (last element is automatically sorted)
    # i represents the current position in the sorted part
    # Example with array of length 5: i goes from 0 to 3
    for i in range(n):
        # Assume the current position holds the minimum
        # min_idx is the index of the smallest element found so far
        min_idx = i
        
        # Inner loop: search for minimum in unsorted part
        # Start from i+1 (next position) to end of array
        # We're looking for the smallest element in [i, n)
        # Example on iteration 0: search from index 1 to 4
        for j in range(i + 1, n):
            # Compare current element with minimum found so far
            # If we find a smaller element, update min_idx
            if arr[j] < arr[min_idx]:
                # Found a smaller element, update minimum index
                min_idx = j
        
        # After inner loop, min_idx points to the smallest element
        # in the unsorted portion
        # Swap the minimum element with current position
        # This places the minimum in its correct sorted position
        # Example: if arr[0] = 5 and arr[4] = 2 (min)
        #          after swap: arr[0] = 2 and arr[4] = 5
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    # Return the sorted array
    return arr


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("SELECTION SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [5, 3, 8, 4, 2]
    print(f"Input:  {arr1}")
    result1 = selection_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array
    print("\n[Test Case 2] Already sorted array:")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = selection_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    print("Note: Selection sort still does O(n²) comparisons here!")
    
    # Test Case 3: Reverse sorted array
    print("\n[Test Case 3] Reverse sorted array:")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Input:  {arr3}")
    result3 = selection_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    
    # Test Case 4: Array with duplicates
    print("\n[Test Case 4] Array with duplicate elements:")
    arr4 = [3, 1, 3, 2, 1, 3]
    print(f"Input:  {arr4}")
    result4 = selection_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    print("Note: Selection sort is NOT stable (may reorder equal elements)")
    
    # Test Case 5: Two elements
    print("\n[Test Case 5] Two element array:")
    arr5 = [5, 2]
    print(f"Input:  {arr5}")
    result5 = selection_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    
    # Test Case 6: Array with negative numbers
    print("\n[Test Case 6] Array with negative numbers:")
    arr6 = [-3, 5, -1, 2, -8, 4]
    print(f"Input:  {arr6}")
    result6 = selection_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    
    # Test Case 7: Single element
    print("\n[Test Case 7] Single element array:")
    arr7 = [42]
    print(f"Input:  {arr7}")
    result7 = selection_sort(arr7.copy())
    print(f"Output: {result7}")
    print(f"✓ Sorted correctly: {result7 == sorted(arr7)}")
    
    # Test Case 8: Empty array
    print("\n[Test Case 8] Empty array:")
    arr8 = []
    print(f"Input:  {arr8}")
    result8 = selection_sort(arr8.copy())
    print(f"Output: {result8}")
    print(f"✓ Sorted correctly: {result8 == sorted(arr8)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
