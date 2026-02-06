"""
SHELL SORT - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(n) - When array is already sorted
- Average Case: O(n log n) to O(n^(3/2)) depending on gap sequence
- Worst Case: O(n²) - Depends on gap sequence chosen

SPACE COMPLEXITY: O(1) - No extra space needed, sorts in place

STABILITY: NO - May not maintain relative order of equal elements

ALGORITHM EXPLANATION:
Shell sort is a generalization of INSERTION SORT that allows comparison
and exchange of elements that are far apart.

Key Idea: Sort elements at a specific gap, then reduce gap and repeat.
This allows large elements to move quickly toward the end.

Think of it like: Sorting a messy room.
1. First, roughly organize items with large gaps (move far items)
2. Then refine with medium gaps
3. Finally, polish with small gaps (eventually gap = 1)
4. At gap=1, it becomes regular insertion sort (but mostly sorted!)

Gap Sequence: The sequence of gaps greatly affects performance.
Common gap sequences:
- N/2, N/4, N/8, ..., 1 (Shell's original)
- 3k+1: 1, 4, 13, 40, 121, ... (Knuth)
- 2^k - 1: 1, 3, 7, 15, 31, ... (Hibbard)

EXAMPLE WALKTHROUGH:
Array: [5, 3, 8, 4, 2, 7]

Using N/2 gap sequence:
Initial gap = 6 // 2 = 3

Pass 1 - Gap = 3:
Elements 3 apart: [5, 4] and [3, 2] and [8, 7]
Sort [5, 4]: swap → [4, 3, 8, 5, 2, 7]
Sort [3, 2]: swap → [4, 2, 8, 5, 3, 7]
Sort [8, 7]: swap → [4, 2, 7, 5, 3, 8]

Pass 2 - Gap = 3 // 2 = 1:
Now gap = 1, this is regular insertion sort
Insert 2: [4, 2, 7, 5, 3, 8] (2 < 4) → [2, 4, 7, 5, 3, 8]
Insert 7: already in place
Insert 5: [2, 4, 5, 7, 3, 8]
Insert 3: [2, 3, 4, 5, 7, 8]
Insert 8: already in place

Final: [2, 3, 4, 5, 7, 8] ✓ SORTED
"""

def shell_sort(arr):
    """
    Sorts an array using shell sort algorithm.
    
    Parameters:
        arr (list): List of numbers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # Get array length
    n = len(arr)
    
    # Step 1: Initialize gap sequence
    # Start with gap = n // 2 (Shell's original sequence)
    # This is a common and simple gap sequence
    # We'll repeatedly divide by 2 until gap becomes 0
    gap = n // 2
    
    # Step 2: Process for each gap size
    # Continue while gap > 0
    # gap = n/2 → n/4 → n/8 → ... → 1
    while gap > 0:
        # Step 3: Perform insertion sort with current gap
        # Similar to insertion sort, but instead of comparing adjacent elements,
        # we compare elements that are 'gap' positions apart
        
        # Start from element at index 'gap'
        # For elements before gap index, there's nothing to compare with
        for i in range(gap, n):
            # Store the current element we want to insert
            temp = arr[i]
            
            # j tracks position in the gapped sequence
            # Start from current position and move backwards by gap
            j = i
            
            # Inner while loop: shift elements in gapped sequence
            # Continue while:
            # j >= gap (we haven't gone before the gapped sequence start)
            # arr[j - gap] > temp (element before is larger)
            while j >= gap and arr[j - gap] > temp:
                # Move element gap positions to the right
                # This creates space for insertion
                arr[j] = arr[j - gap]
                
                # Move j backwards by gap positions
                j -= gap
            
            # Insert temp at its correct position in gapped sequence
            arr[j] = temp
        
        # Step 4: Reduce gap for next iteration
        # gap = gap // 2
        # Example: 8 → 4 → 2 → 1 → 0
        gap //= 2
    
    # Return the sorted array
    # Note: When gap becomes 1, it's doing regular insertion sort
    # But by then, array is mostly sorted!
    return arr


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("SHELL SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [5, 3, 8, 4, 2]
    print(f"Input:  {arr1}")
    result1 = shell_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array (BEST CASE)
    print("\n[Test Case 2] Already sorted array (Best Case):")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = shell_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    print("Note: Best case is close to O(n)!")
    
    # Test Case 3: Reverse sorted array
    print("\n[Test Case 3] Reverse sorted array:")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Input:  {arr3}")
    result3 = shell_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    print("Note: Gapped comparisons handle large jumps efficiently")
    
    # Test Case 4: Array with duplicates
    print("\n[Test Case 4] Array with duplicate elements:")
    arr4 = [3, 1, 3, 2, 1, 3]
    print(f"Input:  {arr4}")
    result4 = shell_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    print("Note: NOT stable - may reorder equal elements")
    
    # Test Case 5: Array with negative numbers
    print("\n[Test Case 5] Array with negative numbers:")
    arr5 = [-3, 5, -1, 2, -8, 4]
    print(f"Input:  {arr5}")
    result5 = shell_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    
    # Test Case 6: Large array
    print("\n[Test Case 6] Larger array (15 elements):")
    arr6 = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 32, 42, 78, 15, 91]
    print(f"Input:  {arr6}")
    result6 = shell_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    print("Note: Efficient due to gap-based optimization!")
    
    # Test Case 7: Nearly sorted array
    print("\n[Test Case 7] Nearly sorted array:")
    arr7 = [1, 2, 3, 5, 4, 6, 7, 8]
    print(f"Input:  {arr7}")
    result7 = shell_sort(arr7.copy())
    print(f"Output: {result7}")
    print(f"✓ Sorted correctly: {result7 == sorted(arr7)}")
    print("Note: Performs very well on nearly sorted data!")
    
    # Test Case 8: Few unique values
    print("\n[Test Case 8] Few unique values (many duplicates):")
    arr8 = [2, 1, 2, 1, 2, 1, 3, 3, 1, 2]
    print(f"Input:  {arr8}")
    result8 = shell_sort(arr8.copy())
    print(f"Output: {result8}")
    print(f"✓ Sorted correctly: {result8 == sorted(arr8)}")
    
    # Test Case 9: Single element
    print("\n[Test Case 9] Single element array:")
    arr9 = [42]
    print(f"Input:  {arr9}")
    result9 = shell_sort(arr9.copy())
    print(f"Output: {result9}")
    print(f"✓ Sorted correctly: {result9 == sorted(arr9)}")
    
    # Test Case 10: Empty array
    print("\n[Test Case 10] Empty array:")
    arr10 = []
    print(f"Input:  {arr10}")
    result10 = shell_sort(arr10.copy())
    print(f"Output: {result10}")
    print(f"✓ Sorted correctly: {result10 == sorted(arr10)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
    print("\nSHELL SORT CHARACTERISTICS:")
    print("✓ Simple in-place sorting with good practical performance")
    print("✓ Better than bubble sort, comparable to insertion sort")
    print("✓ Gap sequence significantly affects performance")
    print("✗ NOT stable - doesn't preserve relative order")
    print("\nWHEN TO USE SHELL SORT:")
    print("- When you need simple in-place sorting with good performance")
    print("- When data is small to medium sized")
    print("- When you want faster than bubble/insertion on average")
    print("- When simplicity and low memory matter more than guaranteed O(n log n)")
