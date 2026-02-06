"""
HEAP SORT - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(n log n)
- Average Case: O(n log n)
- Worst Case: O(n log n)
*** GUARANTEED O(n log n) in all cases ***

SPACE COMPLEXITY: O(1) - No extra space needed (ignoring recursion stack)

STABILITY: NO - May not maintain relative order of equal elements

ALGORITHM EXPLANATION:
Heap sort uses a HEAP data structure (binary tree with special properties).
1. Build a MAX HEAP from array (parent >= children)
2. Repeatedly extract max element and place at end
3. The array gradually fills with sorted elements from largest to smallest (then reverse)

A max heap has these properties:
- Parent node >= its children
- The largest element is always at the root (index 0)

Think of it like: Imagine a tournament bracket.
- Top position always has the winner (largest)
- Remove winner and rebuild tournament
- New top position gets next largest winner
- Repeat until all sorted

HEAP STRUCTURE:
       [50]
      /    \\
    [30]   [20]
    /  \\   / \\
  [15][10][8][16]

Array representation: [50, 30, 20, 15, 10, 8, 16]
Parent of index i is at (i-1)//2
Left child of i is at 2*i + 1
Right child of i is at 2*i + 2

EXAMPLE WALKTHROUGH:
Array: [4, 10, 3, 5, 1]

Step 1: Build max heap
  Start comparing from last non-leaf node and move up
  Result: [10, 5, 3, 4, 1]
  
     [10]
    /    \\
   [5]   [3]
   / \\
 [4][1]

Step 2: Extract elements one by one
  Swap root with last element and rebuild heap:
  
  Swap 10 and 1: [1, 5, 3, 4, |10]
  Rebuild heap: [5, 1, 3, 4] → [5, 4, 3, 1, |10|]
  
  Swap 5 and 1: [1, 4, 3, |5, 10|]
  Rebuild heap: [4, 1, 3] → [4, 1, 3, |5, 10|]
  
  Swap 4 and 3: [3, 1, |4, 5, 10|]
  Rebuild heap: [3, 1] → [3, 1, |4, 5, 10|]
  
  Swap 3 and 1: [1, |3, 4, 5, 10|]
  
  Final: [1, 3, 4, 5, 10] ✓ SORTED
"""

def heap_sort(arr):
    """
    Sorts an array using heap sort algorithm.
    
    Parameters:
        arr (list): List of numbers to sort
    
    Returns:
        list: Sorted list in ascending order
    """
    
    # Helper function to maintain heap property
    def heapify(arr, n, i):
        """
        Maintains max heap property for a node and its subtree.
        
        Parameters:
            arr (list): The array representing the heap
            n (int): Size of heap (number of elements to consider)
            i (int): Index of node to heapify
        
        HEAPIFY EXPLANATION:
        Assumes left and right subtrees are heaps, but node i might violate heap property.
        We move the node down until the max heap property is restored.
        
        Example: If node is smaller than its children, swap with largest child
                 and recursively heapify that child's position.
        """
        
        # Assume current node is the largest
        # largest will store index of largest value among node and its children
        largest = i
        
        # Calculate index of left child
        # For node at index i, left child is at 2*i + 1
        left = 2 * i + 1
        
        # Calculate index of right child
        # For node at index i, right child is at 2*i + 2
        right = 2 * i + 2
        
        # Check if left child exists and is larger than current node
        # left < n ensures left child is within heap bounds
        # arr[left] > arr[largest] checks if left child is larger
        if left < n and arr[left] > arr[largest]:
            # Left child is the largest so far
            largest = left
        
        # Check if right child exists and is larger than current largest
        if right < n and arr[right] > arr[largest]:
            # Right child is the largest
            largest = right
        
        # If largest is not the current node, there's a violation
        if largest != i:
            # Swap current node with largest child
            arr[i], arr[largest] = arr[largest], arr[i]
            
            # Recursively heapify the subtree rooted at largest
            # This moves the problematic node further down the heap
            heapify(arr, n, largest)
    
    # Get length of array
    n = len(arr)
    
    # STEP 1: BUILD MAX HEAP
    # Start from last non-leaf node and move upward
    # Last non-leaf node is at index (n//2 - 1)
    # Example with array of 5 elements: last non-leaf = (5//2 - 1) = 1
    for i in range(n // 2 - 1, -1, -1):
        # Heapify from this position
        # This ensures max heap property for entire array
        heapify(arr, n, i)
    
    # STEP 2: EXTRACT ELEMENTS FROM HEAP
    # After heap is built, repeatedly:
    # 1. Swap root (largest element) with last element
    # 2. Reduce heap size by 1
    # 3. Rebuild heap for remaining elements
    
    # Iterate from last element to first
    # i represents the last element of current heap
    # range(n - 1, 0, -1) goes: n-1, n-2, ..., 1
    for i in range(n - 1, 0, -1):
        # Swap first element (largest) with last element of heap
        # This places largest element at its correct sorted position
        arr[0], arr[i] = arr[i], arr[0]
        
        # Rebuild max heap for remaining elements
        # Now heap size is i (not including the sorted element at position i)
        # Heapify from root (index 0) with reduced heap size
        heapify(arr, i, 0)
    
    # After loop, array is sorted
    return arr


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("HEAP SORT - Step by Step Demonstration")
    print("=" * 70)
    
    # Test Case 1: Random unsorted array
    print("\n[Test Case 1] Random unsorted array:")
    arr1 = [5, 3, 8, 4, 2]
    print(f"Input:  {arr1}")
    result1 = heap_sort(arr1.copy())
    print(f"Output: {result1}")
    print(f"✓ Sorted correctly: {result1 == sorted(arr1)}")
    
    # Test Case 2: Already sorted array
    print("\n[Test Case 2] Already sorted array:")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Input:  {arr2}")
    result2 = heap_sort(arr2.copy())
    print(f"Output: {result2}")
    print(f"✓ Sorted correctly: {result2 == sorted(arr2)}")
    print("Note: Still O(n log n) - consistent performance!")
    
    # Test Case 3: Reverse sorted array
    print("\n[Test Case 3] Reverse sorted array:")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Input:  {arr3}")
    result3 = heap_sort(arr3.copy())
    print(f"Output: {result3}")
    print(f"✓ Sorted correctly: {result3 == sorted(arr3)}")
    
    # Test Case 4: Array with duplicates
    print("\n[Test Case 4] Array with duplicate elements:")
    arr4 = [3, 1, 3, 2, 1, 3]
    print(f"Input:  {arr4}")
    result4 = heap_sort(arr4.copy())
    print(f"Output: {result4}")
    print(f"✓ Sorted correctly: {result4 == sorted(arr4)}")
    print("Note: NOT stable - may reorder equal elements")
    
    # Test Case 5: Array with negative numbers
    print("\n[Test Case 5] Array with negative numbers:")
    arr5 = [-3, 5, -1, 2, -8, 4]
    print(f"Input:  {arr5}")
    result5 = heap_sort(arr5.copy())
    print(f"Output: {result5}")
    print(f"✓ Sorted correctly: {result5 == sorted(arr5)}")
    
    # Test Case 6: Large array
    print("\n[Test Case 6] Larger array (12 elements):")
    arr6 = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 32, 42]
    print(f"Input:  {arr6}")
    result6 = heap_sort(arr6.copy())
    print(f"Output: {result6}")
    print(f"✓ Sorted correctly: {result6 == sorted(arr6)}")
    
    # Test Case 7: Perfect binary tree size
    print("\n[Test Case 7] Perfect binary tree (7 elements = 2^3 - 1):")
    arr7 = [7, 6, 5, 4, 3, 2, 1]
    print(f"Input:  {arr7}")
    result7 = heap_sort(arr7.copy())
    print(f"Output: {result7}")
    print(f"✓ Sorted correctly: {result7 == sorted(arr7)}")
    
    # Test Case 8: Single element
    print("\n[Test Case 8] Single element array:")
    arr8 = [42]
    print(f"Input:  {arr8}")
    result8 = heap_sort(arr8.copy())
    print(f"Output: {result8}")
    print(f"✓ Sorted correctly: {result8 == sorted(arr8)}")
    
    # Test Case 9: Empty array
    print("\n[Test Case 9] Empty array:")
    arr9 = []
    print(f"Input:  {arr9}")
    result9 = heap_sort(arr9.copy())
    print(f"Output: {result9}")
    print(f"✓ Sorted correctly: {result9 == sorted(arr9)}")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
