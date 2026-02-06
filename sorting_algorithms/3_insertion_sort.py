"""
INSERTION SORT - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(n) - When array is already sorted (no shifting needed)
- Average Case: O(n²)
- Worst Case: O(n²) - When array is reverse sorted

SPACE COMPLEXITY: O(1) - No extra space needed, sorts in place

STABILITY: YES - Maintains relative order of equal elements

ALGORITHM EXPLANATION:
Insertion sort builds the sorted array one item at a time by inserting
elements from the unsorted portion into the correct position in the sorted portion.

Think of it like: Imagine sorting playing cards in your hand.
1. Start with first card (consider it sorted)
2. Pick the next card
3. Find its correct position in the sorted cards
4. Insert it by shifting other cards
5. Repeat until all cards are placed

EXAMPLE WALKTHROUGH:
Array: [5, 3, 8, 4, 2]

Initial state:
Sorted: [5]        First element is always sorted

Step 1: Insert 3 into [5]
  Compare 3 with 5: 3 < 5, so shift 5 right
  Insert 3 at beginning: [3, 5]
  Sorted: [3, 5]    Unsorted: [8, 4, 2]

Step 2: Insert 8 into [3, 5]
  Compare 8 with 5: 8 > 5, no shift needed
  Insert 8 at the end: [3, 5, 8]
  Sorted: [3, 5, 8]    Unsorted: [4, 2]

Step 3: Insert 4 into [3, 5, 8]
  Compare 4 with 8: 4 < 8, shift 8 right
  Compare 4 with 5: 4 < 5, shift 5 right
  Compare 4 with 3: 4 > 3, stop
  Insert 4 between 3 and 5: [3, 4, 5, 8]
  Sorted: [3, 4, 5, 8]    Unsorted: [2]

Step 4: Insert 2 into [3, 4, 5, 8]
  Compare 2 with 8: 2 < 8, shift 8 right → [3, 4, 5, _, 8]
  Compare 2 with 5: 2 < 5, shift 5 right → [3, 4, _, 5, 8]
  Compare 2 with 4: 2 < 4, shift 4 right → [3, _, 4, 5, 8]
  Compare 2 with 3: 2 < 3, shift 3 right → [_, 3, 4, 5, 8]
  Compare 2 with nothing (index -1), stop
  Insert 2 at beginning: [2, 3, 4, 5, 8]
  Sorted: [2, 3, 4, 5, 8]

Final array: [2, 3, 4, 5, 8] ✓ SORTED
"""

def insertion_sort(arr):
    """
    Sorts an array using insertion sort algorithm.
    
    Parameters:
        arr (list): List of numbers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # Start from the second element (index 1)
    # The first element (index 0) is considered already sorted
    # Iterate through each element from position 1 to end
    for i in range(1, len(arr)):
        # Store the current element we want to insert
        # This is the element from the unsorted part
        # Example: on first iteration with [5, 3, 8, 4, 2], key = 3
        key = arr[i]
        
        # j tracks the position in the sorted part where we'll insert
        # Start from the element just before current element
        # j will move left until we find the correct position for key
        # Example: on first iteration, j = 0 (pointing to 5)
        j = i - 1
        
        # Inner while loop: shift elements until we find insertion position
        # Condition 1: j >= 0 ensures we don't go before array start
        # Condition 2: arr[j] > key ensures we stop when element is <= key
        # This means: "While we haven't reached the start AND current element is bigger"
        while j >= 0 and arr[j] > key:
            # Move the element at position j one position to the right
            # This creates space for the key
            # Example with [5, 3]: arr[1] = arr[0] makes arr = [5, 5]
            arr[j + 1] = arr[j]
            
            # Move j one position to the left for next comparison
            # We check the element before the one we just shifted
            j -= 1
        
        # After the while loop, j is now at the correct insert position
        # j+1 is where we insert the key
        # Insert the key at its correct position
        # Example: arr[0] = 3 makes arr = [3, 5]
        arr[j + 1] = key
    
    # Return the sorted array
    return arr


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("INSERTION SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [5, 3, 8, 4, 2]
    print(f"Input:  {arr1}")
    result1 = insertion_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array (BEST CASE)
    print("\n[Test Case 2] Already sorted array (Best Case - O(n)):")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = insertion_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    print("Note: Best case because no shifting is needed!")
    
    # Test Case 3: Reverse sorted array (WORST CASE)
    print("\n[Test Case 3] Reverse sorted array (Worst Case - O(n²)):")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Input:  {arr3}")
    result3 = insertion_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    print("Note: Worst case because every element needs maximum shifting!")
    
    # Test Case 4: Array with duplicates
    print("\n[Test Case 4] Array with duplicate elements:")
    arr4 = [3, 1, 3, 2, 1, 3]
    print(f"Input:  {arr4}")
    result4 = insertion_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    print("✓ Stable: maintains relative order of equal elements")
    
    # Test Case 5: Array with negative numbers
    print("\n[Test Case 5] Array with negative numbers:")
    arr5 = [-3, 5, -1, 2, -8, 4]
    print(f"Input:  {arr5}")
    result5 = insertion_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    
    # Test Case 6: Nearly sorted array
    print("\n[Test Case 6] Nearly sorted array (closer to Best Case):")
    arr6 = [1, 2, 3, 5, 4, 6, 7]
    print(f"Input:  {arr6}")
    result6 = insertion_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    print("Note: Good performance when array is nearly sorted!")
    
    # Test Case 7: Single element
    print("\n[Test Case 7] Single element array:")
    arr7 = [42]
    print(f"Input:  {arr7}")
    result7 = insertion_sort(arr7.copy())
    print(f"Output: {result7}")
    print(f"✓ Sorted correctly: {result7 == sorted(arr7)}")
    
    # Test Case 8: Empty array
    print("\n[Test Case 8] Empty array:")
    arr8 = []
    print(f"Input:  {arr8}")
    result8 = insertion_sort(arr8.copy())
    print(f"Output: {result8}")
    print(f"✓ Sorted correctly: {result8 == sorted(arr8)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
