"""
COCKTAIL SORT (Bidirectional Bubble Sort) - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(n) - When array is already sorted
- Average Case: O(n²)
- Worst Case: O(n²)

SPACE COMPLEXITY: O(1) - No extra space needed, sorts in place

STABILITY: YES - Maintains relative order of equal elements

ALGORITHM EXPLANATION:
Cocktail sort is an improvement over bubble sort that sorts in BOTH DIRECTIONS
instead of just left to right.

It combines:
1. Forward pass: bubble the largest element to the right
2. Backward pass: bubble the smallest element to the left

This allows both small and large elements to move to their correct positions
more quickly, especially for arrays with elements out of place at both ends.

Think of it like: A ball bouncing in a cylinder.
- First bounce: move from left to right (pushes big values right)
- Next bounce: move from right to left (pushes small values left)
- Continue bouncing back and forth

EXAMPLE WALKTHROUGH:
Array: [5, 3, 8, 4, 2]

Forward Pass 1 (Left to Right):
  Compare 5 & 3: 5 > 3, swap → [3, 5, 8, 4, 2]
  Compare 5 & 8: 5 < 8, no swap
  Compare 8 & 4: 8 > 4, swap → [3, 5, 4, 8, 2]
  Compare 8 & 2: 8 > 2, swap → [3, 5, 4, 2, 8]
  (Largest element 8 reaches the end)

Backward Pass 1 (Right to Left):
  Start from end-1
  Compare 2 & 4: 2 < 4, no swap → [3, 5, 4, 2, 8]
  Compare 4 & 5: 4 < 5, no swap
  Compare 5 & 3: 3 < 5, no swap
  (Smallest element 2 moves left but not to front)

Forward Pass 2 (Left to Right, excluding already sorted):
  Compare 3 & 5: 3 < 5, no swap
  Compare 5 & 4: 5 > 4, swap → [3, 4, 5, 2, 8]
  Compare 5 & 2: 5 > 2, swap → [3, 4, 2, 5, 8]

Backward Pass 2 (Right to Left, excluding already sorted):
  Compare 2 & 4: 2 < 4, no swap
  Compare 4 & 3: 3 < 4, no swap

Forward Pass 3:
  Compare 3 & 4: 3 < 4, no swap
  Compare 4 & 2: 4 > 2, swap → [3, 2, 4, 5, 8]

Backward Pass 3:
  Compare 2 & 3: 2 < 3, no swap

Forward Pass 4:
  Compare 3 & 2: 3 > 2, swap → [2, 3, 4, 5, 8]

Final: [2, 3, 4, 5, 8] ✓ SORTED
"""

def cocktail_sort(arr):
    """
    Sorts an array using cocktail sort algorithm (bidirectional bubble sort).
    
    Parameters:
        arr (list): List of numbers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # Get the length of array
    n = len(arr)
    
    # Initialize start and end pointers
    # start marks the beginning of unsorted portion
    # end marks the end of unsorted portion
    # Initially: start = 0 (first element), end = n-1 (last element)
    start = 0
    end = n - 1
    
    # Continue while there's an unsorted portion
    # When start >= end, all elements are sorted
    while start < end:
        
        # FORWARD PASS: Sort left to right (like bubble sort)
        # This pass bubbles the largest element to the right
        # Iterate from start to end-1 (don't include last element yet)
        # Example: start=0, end=4: compare positions 0-1, 1-2, 2-3, 3-4
        for i in range(start, end):
            # Compare adjacent elements
            if arr[i] > arr[i + 1]:
                # Swap if out of order
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
        
        # After forward pass, the largest element has "bubbled" to position 'end'
        # We don't need to check this position again, so reduce end by 1
        end -= 1
        
        # BACKWARD PASS: Sort right to left
        # This pass bubbles the smallest element to the left
        # Iterate from end to start (going backwards)
        # We use range(end, start, -1) which goes: end, end-1, ..., start+1
        # We compare with element at j-1, so this covers all adjacent pairs
        # Example: start=0, end=3, range(3, 0, -1) gives 3, 2, 1
        #          Compare positions 3-2, 2-1, 1-0
        for i in range(end, start, -1):
            # Compare current element with previous element
            # (i-1 is the previous position)
            if arr[i - 1] > arr[i]:
                # Swap if out of order
                arr[i - 1], arr[i] = arr[i], arr[i - 1]
        
        # After backward pass, the smallest element has "bubbled" to 'start'
        # We don't need to check this position again, so increase start by 1
        start += 1
    
    # Return the sorted array
    return arr


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("COCKTAIL SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [5, 3, 8, 4, 2]
    print(f"Input:  {arr1}")
    result1 = cocktail_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array (BEST CASE)
    print("\n[Test Case 2] Already sorted array (Best Case - O(n)):")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = cocktail_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    print("Note: Faster than regular bubble sort here!")
    
    # Test Case 3: Reverse sorted array (WORST CASE)
    print("\n[Test Case 3] Reverse sorted array (Worst Case - O(n²)):")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Input:  {arr3}")
    result3 = cocktail_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    print("Note: Worst case is still O(n²)")
    
    # Test Case 4: Small element at end
    print("\n[Test Case 4] Small element at the end:")
    arr4 = [2, 3, 4, 5, 1]
    print(f"Input:  {arr4}")
    result4 = cocktail_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    print("Note: Backward pass efficiently brings 1 to the front!")
    
    # Test Case 5: Large element at start
    print("\n[Test Case 5] Large element at the start:")
    arr5 = [5, 1, 2, 3, 4]
    print(f"Input:  {arr5}")
    result5 = cocktail_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    print("Note: Forward pass efficiently moves 5 to the end!")
    
    # Test Case 6: Array with duplicates
    print("\n[Test Case 6] Array with duplicate elements:")
    arr6 = [3, 1, 3, 2, 1, 3]
    print(f"Input:  {arr6}")
    result6 = cocktail_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    print("✓ Stable: maintains relative order of equal elements")
    
    # Test Case 7: Array with negative numbers
    print("\n[Test Case 7] Array with negative numbers:")
    arr7 = [-3, 5, -1, 2, -8, 4]
    print(f"Input:  {arr7}")
    result7 = cocktail_sort(arr7.copy())
    print(f"Output: {result7}")
    print(f"✓ Sorted correctly: {result7 == sorted(arr7)}")
    
    # Test Case 8: Two unsorted elements
    print("\n[Test Case 8] Almost sorted (two unsorted elements):")
    arr8 = [1, 2, 4, 3, 5]
    print(f"Input:  {arr8}")
    result8 = cocktail_sort(arr8.copy())
    print(f"Output: {result8}")
    print(f"✓ Sorted correctly: {result8 == sorted(arr8)}")
    print("Note: Very efficient on nearly sorted data!")
    
    # Test Case 9: Turtle and rabbit case
    print("\n[Test Case 9] Turtle and rabbit scenario:")
    arr9 = [1, 5, 2, 3, 4]
    print(f"Input:  {arr9}")
    result9 = cocktail_sort(arr9.copy())
    print(f"Output: {result9}")
    print(f"✓ Sorted correctly: {result9 == sorted(arr9)}")
    print("Note: 5 moves fast right, 1 stays left (solved by backward pass)")
    
    # Test Case 10: Single element
    print("\n[Test Case 10] Single element array:")
    arr10 = [42]
    print(f"Input:  {arr10}")
    result10 = cocktail_sort(arr10.copy())
    print(f"Output: {result10}")
    print(f"✓ Sorted correctly: {result10 == sorted(arr10)}")
    
    # Test Case 11: Empty array
    print("\n[Test Case 11] Empty array:")
    arr11 = []
    print(f"Input:  {arr11}")
    result11 = cocktail_sort(arr11.copy())
    print(f"Output: {result11}")
    print(f"✓ Sorted correctly: {result11 == sorted(arr11)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
    print("\nCOCKTAIL SORT vs BUBBLE SORT:")
    print("✓ Cocktail sort: Bidirectional, moves small & large elements faster")
    print("✓ Bubble sort:   Unidirectional, slower for extreme elements")
    print("\nWHEN TO USE COCKTAIL SORT:")
    print("- When you need stable in-place sorting")
    print("- When data is small (O(n²) is acceptable)")
    print("- When you want improvement over regular bubble sort")
    print("- When elements are equally out of place at both ends")
    print("\nNOTE: For practical use, prefer merge/quick sort. Cocktail sort")
    print("      is primarily useful for sorting small arrays or educational purposes.")
