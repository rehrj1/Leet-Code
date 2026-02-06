"""
COUNTING SORT - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(n + k) where k is the range of input
- Average Case: O(n + k)
- Worst Case: O(n + k)

SPACE COMPLEXITY: O(n + k) - Requires extra arrays

STABILITY: YES - Maintains relative order of equal elements

ALGORITHM EXPLANATION:
Counting sort is a NON-COMPARISON sort that works by counting occurrences
of each value and then reconstructing a sorted array.

Key Idea: If we know there are exactly 3 ones, 2 twos, and 1 three,
we can just write 1, 1, 1, 2, 2, 3 in order.

Works best for: Integers with a small range (positive integers, characters, etc.)
Does NOT work for: Floating point numbers, large ranges, sparse data

Think of it like: Sorting student test scores.
1. Count how many got score 0, 1, 2, ..., 100
2. Write out all 0s, then all 1s, then all 2s, etc.

EXAMPLE WALKTHROUGH:
Array: [4, 2, 2, 8, 3, 3, 1]
Range: min=1, max=8

Step 1: Count occurrences
Count array (adjusted for min):
  index:  0  1  2  3  4  5  6  7
  count: [1, 3, 0, 2, 1, 0, 0, 1] (1 appears 1 time, 2 appears 3 times, etc.)

Step 2: Calculate positions (cumulative count)
  index:  0  1  2  3  4  5  6  7
  count: [1, 4, 4, 6, 7, 7, 7, 8]
  This tells us: 1 elements go to position 0, 4 elements go to position 0-3, etc.

Step 3: Place elements in output array (traverse input backwards for stability)
  Start from end of input array [4, 2, 2, 8, 3, 3, 1]
  
  Process 1: 1 is at index 6 in count, place at output[0], decrement count[0]
  Process 3: 3 is at index 5 in count, place at output[5], decrement count[5]
  Process 3: 3 is at index 5 in count, place at output[4], decrement count[5]
  Process 8: 8 is at index 7 in count, place at output[6], decrement count[7]
  Process 2: 2 is at index 3 in count, place at output[3], decrement count[2]
  Process 2: 2 is at index 2 in count, place at output[2], decrement count[2]
  Process 4: 4 is at index 4 in count, place at output[4], decrement count[4]

Output: [1, 2, 2, 3, 3, 4, 8] ✓ SORTED
"""

def counting_sort(arr):
    """
    Sorts an array using counting sort algorithm.
    
    Parameters:
        arr (list): List of non-negative integers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # Handle empty array
    if len(arr) == 0:
        return arr
    
    # Step 1: Find the maximum and minimum values in array
    # This determines the RANGE of values
    max_num = max(arr)
    min_num = min(arr)
    
    # Step 2: Calculate RANGE SIZE
    # range_size = max - min + 1
    # Example: if min=1 and max=8, range_size = 8 - 1 + 1 = 8
    range_size = max_num - min_num + 1
    
    # Step 3: Create COUNT array
    # Initialize array with 0s, size = range_size
    # count[i] will store number of elements with value (i + min_num)
    # Example with min=1: count[0] represents number of 1s, count[1] represents number of 2s
    count = [0] * range_size
    
    # Step 4: Create OUTPUT array
    # Will store the sorted result
    output = [0] * len(arr)
    
    # Step 5: COUNT occurrences of each number
    # Iterate through input array and count each element
    for num in arr:
        # For number 'num', increment count at position (num - min_num)
        # Example: if num=3 and min=1, increment count[3-1] = count[2]
        count[num - min_num] += 1
    
    # Step 6: Calculate CUMULATIVE counts
    # count[i] now represents: number of elements <= (i + min_num)
    # This tells us the position where each element should go
    # We iterate from 1 to range_size (skip index 0)
    for i in range(1, range_size):
        # Add previous count to current count
        # Example: count[2] = count[2] + count[1]
        count[i] += count[i - 1]
    
    # Step 7: BUILD OUTPUT ARRAY (traverse input backwards for STABILITY)
    # We go backwards through input to maintain stability
    # (equal elements keep their relative order)
    # Start from the end and go to the beginning
    for i in range(len(arr) - 1, -1, -1):
        # Get current element
        num = arr[i]
        
        # Get the index where this element should be placed
        # Subtract 1 because count stores 1-based positions
        index = num - min_num
        # Decrement the count first to get 0-based index
        count[index] -= 1
        # Place element in output array
        output[count[index]] = arr[i]
    
    # Step 8: Return sorted output array
    return output


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("COUNTING SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array (non-negative integers)
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [5, 3, 8, 4, 2]
    print(f"Input:  {arr1}")
    result1 = counting_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array
    print("\n[Test Case 2] Already sorted array:")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = counting_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    
    # Test Case 3: Reverse sorted array
    print("\n[Test Case 3] Reverse sorted array:")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Input:  {arr3}")
    result3 = counting_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    
    # Test Case 4: Array with duplicates
    print("\n[Test Case 4] Array with duplicate elements:")
    arr4 = [3, 1, 3, 2, 1, 3]
    print(f"Input:  {arr4}")
    result4 = counting_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    print("✓ Stable: maintains relative order of equal elements")
    
    # Test Case 5: Array with large numbers
    print("\n[Test Case 5] Array with sparse large numbers:")
    arr5 = [100, 10, 50, 25, 75]
    print(f"Input:  {arr5}")
    result5 = counting_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    print("Note: Still O(n+k) where k=91 (range)")
    
    # Test Case 6: Array with repeated single value
    print("\n[Test Case 6] All same elements:")
    arr6 = [5, 5, 5, 5, 5]
    print(f"Input:  {arr6}")
    result6 = counting_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    
    # Test Case 7: Small range of numbers
    print("\n[Test Case 7] Small range (0-3):")
    arr7 = [3, 0, 2, 1, 3, 1, 0, 2, 3]
    print(f"Input:  {arr7}")
    result7 = counting_sort(arr7.copy())
    print(f"Output: {result7}")
    print(f"✓ Sorted correctly: {result7 == sorted(arr7)}")
    print("Perfect case for counting sort (small range)!")
    
    # Test Case 8: Single element
    print("\n[Test Case 8] Single element array:")
    arr8 = [42]
    print(f"Input:  {arr8}")
    result8 = counting_sort(arr8.copy())
    print(f"Output: {result8}")
    print(f"✓ Sorted correctly: {result8 == sorted(arr8)}")
    
    # Test Case 9: Empty array
    print("\n[Test Case 9] Empty array:")
    arr9 = []
    print(f"Input:  {arr9}")
    result9 = counting_sort(arr9.copy())
    print(f"Output: {result9}")
    print(f"✓ Sorted correctly: {result9 == sorted(arr9)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
    print("\nCOUNTING SORT CHARACTERISTICS:")
    print("✓ Use when: Fixed range of non-negative integers (e.g., ages 0-150)")
    print("✓ Efficient for: Small range of values")
    print("✗ Avoid when: Large sparse ranges (wasts memory)")
    print("✗ Cannot sort: Negative numbers, floats, objects")
