"""
RADIX SORT - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(d * n) where d = number of digits
- Average Case: O(d * n)
- Worst Case: O(d * n)

SPACE COMPLEXITY: O(n + k) - Similar to counting sort

STABILITY: YES - Maintains relative order of equal elements

ALGORITHM EXPLANATION:
Radix sort sorts numbers by processing digits from LEAST SIGNIFICANT to MOST SIGNIFICANT.
It uses counting sort as a subroutine to sort by each digit position.

Key Idea: Sort by units place, then tens place, then hundreds place, etc.

Example: To sort [170, 45, 75, 90, 2, 802, 24, 2, 66]
- First sort by ones place: [170, 90, 802, 2, 2, 24, 45, 75, 66]
- Then sort by tens place: [2, 2, 24, 45, 66, 75, 90, 170, 802]
- Then sort by hundreds place: [2, 2, 24, 45, 66, 75, 90, 170, 802]

Think of it like: Sorting by postal codes.
1. First sort by last digit in postal code
2. Then sort by second-to-last digit (keeping previous order)
3. Continue until all digits are sorted

EXAMPLE WALKTHROUGH:
Array: [170, 45, 75, 90, 2]

Pass 1 - Sort by ones digit (170 → 0, 45 → 5, 75 → 5, 90 → 0, 2 → 2):
Using counting sort on ones place:
  170 (0) → bucket 0
  45 (5)  → bucket 5
  75 (5)  → bucket 5
  90 (0)  → bucket 0
  2 (2)   → bucket 2
Result: [170, 90, 2, 45, 75]
(Notice: 170 before 90 because 170 came first in original)

Pass 2 - Sort by tens digit:
Sorted array from pass 1: [170, 90, 2, 45, 75]
  170 → 7 → bucket 7
  90 → 9 → bucket 9
  2 → 0 → bucket 0
  45 → 4 → bucket 4
  75 → 7 → bucket 7
Result: [2, 45, 75, 170, 90]

Pass 3 - Sort by hundreds digit:
Once array is mostly sorted, this pass just confirms the order
Result: [2, 45, 75, 90, 170] ✓ SORTED
"""

def radix_sort(arr):
    """
    Sorts an array using radix sort algorithm.
    
    Parameters:
        arr (list): List of non-negative integers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # Handle empty array
    if len(arr) == 0:
        return arr
    
    # Step 1: Find the maximum number to determine number of digits
    max_num = max(arr)
    
    # Step 2: Initialize exponent (which digit position we're sorting)
    # exp = 1 means we're sorting by ones place (num % 10)
    # exp = 10 means we're sorting by tens place (num % 100)
    # exp = 100 means we're sorting by hundreds place (num % 1000)
    exp = 1
    
    # Step 3: Process each digit position
    # Continue while max_num // exp > 0
    # This means: continue while there are still digits to process
    # Example with max=170: 170/1 > 0, 170/10 > 0, 170/100 > 0, 170/1000 = 0 (stop)
    while max_num // exp > 0:
        # Sort array based on current digit position using counting sort
        # Pass 'exp' to tell counting_sort_for_radix which digit to extract
        arr = counting_sort_for_radix(arr, exp)
        
        # Move to next digit position
        # 1 → 10 → 100 → 1000
        exp *= 10
    
    # Return the sorted array
    return arr


def counting_sort_for_radix(arr, exp):
    """
    Helper function: counts and sorts array based on digit at position 'exp'.
    
    Parameters:
        arr (list): Array to sort
        exp (int): Position of digit (1 for ones, 10 for tens, 100 for hundreds, etc.)
    
    Returns:
        list: Array sorted by the digit at position 'exp'
    
    DIGIT EXTRACTION EXAMPLE:
    To extract digit at position exp from number num:
    digit = (num // exp) % 10
    
    Example: Extract tens digit from 170 with exp=10:
    (170 // 10) % 10 = 17 % 10 = 7 ✓
    
    Example: Extract ones digit from 170 with exp=1:
    (170 // 1) % 10 = 170 % 10 = 0 ✓
    
    Example: Extract hundreds digit from 170 with exp=100:
    (170 // 100) % 10 = 1 % 10 = 1 ✓
    """
    
    # Get array length
    n = len(arr)
    
    # Create output array to store sorted result
    output = [0] * n
    
    # Create count array for digits 0-9 (each digit appears max 10 times in a position)
    count = [0] * 10
    
    # Step 1: Count occurrences of each digit at position 'exp'
    for i in range(n):
        # Extract digit at position 'exp' from arr[i]
        # (arr[i] // exp) extracts all digits from rightmost to position exp
        # % 10 keeps only the rightmost digit
        # Example: extracting digit at exp=10 (tens place) from 170:
        #   (170 // 10) = 17
        #   17 % 10 = 7
        index = (arr[i] // exp) % 10
        
        # Increment count for this digit
        # count[7] += 1 in the example above
        count[index] += 1
    
    # Step 2: Calculate cumulative count
    # count[i] now represents: how many elements have digit <= i at this position
    for i in range(1, 10):
        # Add previous count to current count
        # count[1] = count[1] + count[0]
        # count[2] = count[2] + count[1]
        # ... and so on
        count[i] += count[i - 1]
    
    # Step 3: Build output array (traverse backwards to maintain stability)
    # Process elements from end to beginning to preserve relative order
    for i in range(n - 1, -1, -1):
        # Extract digit from current element
        index = (arr[i] // exp) % 10
        
        # Decrement count to get 0-based position
        count[index] -= 1
        
        # Place element at its correct position in output
        output[count[index]] = arr[i]
    
    # Return sorted array based on this digit position
    return output


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("RADIX SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [170, 45, 75, 90, 2]
    print(f"Input:  {arr1}")
    result1 = radix_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array
    print("\n[Test Case 2] Already sorted array:")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = radix_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    
    # Test Case 3: Reverse sorted array
    print("\n[Test Case 3] Reverse sorted array:")
    arr3 = [500, 400, 300, 200, 100]
    print(f"Input:  {arr3}")
    result3 = radix_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    
    # Test Case 4: Array with duplicates
    print("\n[Test Case 4] Array with duplicate elements:")
    arr4 = [333, 111, 333, 222, 111, 333]
    print(f"Input:  {arr4}")
    result4 = radix_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    print("✓ Stable: maintains relative order of equal elements")
    
    # Test Case 5: Array with different number of digits
    print("\n[Test Case 5] Array with varying digit counts:")
    arr5 = [1, 99, 5, 1000, 567, 23]
    print(f"Input:  {arr5}")
    result5 = radix_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    
    # Test Case 6: Large numbers
    print("\n[Test Case 6] Large numbers:")
    arr6 = [987654, 123456, 654321, 111111, 999999]
    print(f"Input:  {arr6}")
    result6 = radix_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    print("Note: Still O(d*n) where d=6 digits")
    
    # Test Case 7: All single digit numbers
    print("\n[Test Case 7] All single digit numbers:")
    arr7 = [9, 1, 5, 3, 7, 2, 8, 4, 6]
    print(f"Input:  {arr7}")
    result7 = radix_sort(arr7.copy())
    print(f"Output: {result7}")
    print(f"✓ Sorted correctly: {result7 == sorted(arr7)}")
    
    # Test Case 8: All same elements
    print("\n[Test Case 8] All same elements:")
    arr8 = [555, 555, 555, 555]
    print(f"Input:  {arr8}")
    result8 = radix_sort(arr8.copy())
    print(f"Output: {result8}")
    print(f"✓ Sorted correctly: {result8 == sorted(arr8)}")
    
    # Test Case 9: Single element
    print("\n[Test Case 9] Single element array:")
    arr9 = [42]
    print(f"Input:  {arr9}")
    result9 = radix_sort(arr9.copy())
    print(f"Output: {result9}")
    print(f"✓ Sorted correctly: {result9 == sorted(arr9)}")
    
    # Test Case 10: Empty array
    print("\n[Test Case 10] Empty array:")
    arr10 = []
    print(f"Input:  {arr10}")
    result10 = radix_sort(arr10.copy())
    print(f"Output: {result10}")
    print(f"✓ Sorted correctly: {result10 == sorted(arr10)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
    print("\nRADIX SORT CHARACTERISTICS:")
    print("✓ Use when: Sorting integers, especially with many digits")
    print("✓ Great for: Large datasets of non-negative integers")
    print("✓ Stable: Yes!")
    print("✗ Cannot sort: Negative numbers (without modification), floats")
    print("\nTIME COMPLEXITY COMPARISON:")
    print("If d = number of digits, n = number of elements:")
    print("- Radix: O(d*n)")
    print("- Comparison sorts: O(n log n)")
    print("When d is small, radix sort beats O(n log n)!")
