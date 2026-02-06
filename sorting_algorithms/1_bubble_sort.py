"""
BUBBLE SORT - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(n) - When array is already sorted
- Average Case: O(n²) - Random order
- Worst Case: O(n²) - When array is reverse sorted

SPACE COMPLEXITY: O(1) - No extra space needed, sorts in place

STABILITY: YES - Maintains relative order of equal elements

ALGORITHM EXPLANATION:
Bubble sort works by repeatedly stepping through the list, comparing adjacent
elements and swapping them if they're in the wrong order. After each pass,
the largest element "bubbles up" to its correct position at the end.

Think of it like: Imagine water with air bubbles. The biggest bubbles rise to
the top. Similarly, the largest values keep moving to the right side.

EXAMPLE WALKTHROUGH:
Array: [5, 3, 8, 4, 2]

Pass 1 (comparing all adjacent pairs):
  [5, 3, 8, 4, 2]  -> Compare 5 and 3: 5 > 3, swap
  [3, 5, 8, 4, 2]  -> Compare 5 and 8: 5 < 8, no swap
  [3, 5, 8, 4, 2]  -> Compare 8 and 4: 8 > 4, swap
  [3, 5, 4, 8, 2]  -> Compare 8 and 2: 8 > 2, swap
  [3, 5, 4, 2, 8]  -> 8 is now in correct position (rightmost)

Pass 2 (now we know 8 is sorted, compare 0 to 3):
  [3, 5, 4, 2, 8]  -> Compare 3 and 5: 3 < 5, no swap
  [3, 5, 4, 2, 8]  -> Compare 5 and 4: 5 > 4, swap
  [3, 4, 5, 2, 8]  -> Compare 5 and 2: 5 > 2, swap
  [3, 4, 2, 5, 8]  -> 5 is now in correct position

Pass 3:
  [3, 4, 2, 5, 8]  -> Compare 3 and 4: 3 < 4, no swap
  [3, 4, 2, 5, 8]  -> Compare 4 and 2: 4 > 2, swap
  [3, 2, 4, 5, 8]  -> 4 is now in correct position

Pass 4:
  [3, 2, 4, 5, 8]  -> Compare 3 and 2: 3 > 2, swap
  [2, 3, 4, 5, 8]  -> 3 is now in correct position

Final array: [2, 3, 4, 5, 8] ✓ SORTED
"""

def bubble_sort(arr):
    """
    Sorts an array using bubble sort algorithm.
    
    Parameters:
        arr (list): List of numbers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # Get the length of array
    # Example: [5, 3, 8, 4, 2] has length 5
    n = len(arr)
    
    # Outer loop: runs n times for n passes
    # Each pass moves one element to its correct position
    # i represents which pass we're on
    for i in range(n):
        # Flag to optimize: if no swaps happen in a pass, array is sorted
        # This improves best-case complexity from O(n²) to O(n)
        swapped = False
        
        # Inner loop: compares adjacent pairs
        # range(0, n - i - 1) because last i elements are already sorted
        # Example on pass 0: range(0, 5-0-1) = range(0, 4) -> compares indices 0-1, 1-2, 2-3, 3-4
        # Example on pass 1: range(0, 5-1-1) = range(0, 3) -> compares indices 0-1, 1-2, 2-3
        for j in range(0, n - i - 1):
            # Compare current element with next element
            # If current > next, they're in wrong order
            if arr[j] > arr[j + 1]:
                # Swap them using Python's tuple unpacking
                # arr[j], arr[j+1] = arr[j+1], arr[j] exchanges values
                # Example: if arr[j] = 5 and arr[j+1] = 3
                #          after swap: arr[j] = 3 and arr[j+1] = 5
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                
                # Mark that we made a swap
                swapped = True
        
        # If no swaps occurred in this pass, the array is sorted
        # We can exit early and save unnecessary iterations
        if not swapped:
            # Array is completely sorted, exit outer loop
            break
    
    # Return the sorted array
    return arr


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("BUBBLE SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [5, 3, 8, 4, 2]
    print(f"Input:  {arr1}")
    result1 = bubble_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array (BEST CASE)
    print("\n[Test Case 2] Already sorted array (Best Case - O(n)):")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = bubble_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    
    # Test Case 3: Reverse sorted array (WORST CASE)
    print("\n[Test Case 3] Reverse sorted array (Worst Case - O(n²)):")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Input:  {arr3}")
    result3 = bubble_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    
    # Test Case 4: Array with duplicates
    print("\n[Test Case 4] Array with duplicate elements:")
    arr4 = [3, 1, 3, 2, 1, 3]
    print(f"Input:  {arr4}")
    result4 = bubble_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    
    # Test Case 5: Single element
    print("\n[Test Case 5] Single element array:")
    arr5 = [42]
    print(f"Input:  {arr5}")
    result5 = bubble_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    
    # Test Case 6: Empty array
    print("\n[Test Case 6] Empty array:")
    arr6 = []
    print(f"Input:  {arr6}")
    result6 = bubble_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
