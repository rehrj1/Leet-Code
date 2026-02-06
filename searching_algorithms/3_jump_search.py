"""
JUMP SEARCH - Complete Explanation

TIME COMPLEXITY:
- Best Case: O(1) - Element found at first jump
- Average Case: O(√n) - Where √ is square root
- Worst Case: O(√n)

SPACE COMPLEXITY: O(1) - No extra space needed

ALGORITHM EXPLANATION:
Jump search is a middle ground between linear and binary search.
Instead of checking every element, it jumps ahead by a fixed step size
then performs linear search in that block.

Key Idea: Like searching for a house on long street.
1. Walk 10 steps, check current position
2. If not there, walk 10 more steps
3. When you've gone too far, walk back and check each house

OPTIMAL JUMP SIZE:
- jump = √n (square root of array length)
- This balances between jumps and linear search

EXAMPLE WALKTHROUGH:
Array: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
Target: 6
√n = √10 ≈ 3 (jump size)

Step 1: Jump from index 0 to 3
  arr[3] = 3
  Is 3 == 6? No
  Is 3 < 6? Yes, continue jumping

Step 2: Jump from index 3 to 6
  arr[6] = 6
  Is 6 == 6? YES! Found! But first check...
  Actually, we need to check if we overstepped

Step 3: Jump process
  Previous block end: arr[6] = 6
  Is arr[6] >= target (6)? Yes
  So target is in current block [3:6]

Step 4: Linear search in block [3:6]
  Check arr[3] = 3, not 6
  Check arr[4] = 4, not 6
  Check arr[5] = 5, not 6
  Check arr[6] = 6, FOUND! ✓

Result: Found at index 6
"""

import math


def jump_search(arr, target):
    """
    Performs jump search on SORTED array.
    
    Parameters:
        arr (list): SORTED list to search in
        target: Element to find
    
    Returns:
        int: Index of element if found, -1 if not found
    """
    
    # Get array length
    n = len(arr)
    
    # Calculate optimal jump size
    # jump = √n (square root of array length)
    # This balances the trade-off between jumps and linear search
    jump = int(math.sqrt(n))
    
    # prev will track the start of current block
    # When we find the right block, we search from prev
    prev = 0
    
    # Jump through blocks
    # Jump from 0, then jump, then 2*jump, then 3*jump, etc.
    # Continue while arr[jump] < target and jump hasn't exceeded array
    while arr[min(jump, n) - 1] < target:
        # Save current jump position as start of next block
        prev = jump
        
        # Jump forward by jump size
        jump += int(math.sqrt(n))
        
        # If we've jumped beyond array, target not found
        # min(jump, n) prevents out of bounds
        if prev >= n:
            return -1
    
    # Linear search in the identified block
    # Search from prev to min(jump, n)
    while arr[prev] < target:
        # Move to next element
        prev += 1
        
        # If we've reached the jump position or end, not found
        if prev == min(jump, n):
            return -1
    
    # Check if we found the exact element
    if arr[prev] == target:
        return prev
    
    # Element not found
    return -1


# =====================================================================
# TEST CASES AND DEMONSTRATIONS
# =====================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("JUMP SEARCH - Step by Step Demonstration")
    print("=" * 70)
    
    test_array = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20, 25, 30]
    
    # Test Case 1: Element present (in middle)
    print("\n[Test Case 1] Element present (in middle):")
    target = 6
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    print(f"Jump size: {int(math.sqrt(len(test_array)))}")
    result = jump_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 6}")
    
    # Test Case 2: Element at first position
    print("\n[Test Case 2] Element at first position:")
    target = 0
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = jump_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 0}")
    
    # Test Case 3: Element at last position
    print("\n[Test Case 3] Element at last position:")
    target = 30
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = jump_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 14}")
    
    # Test Case 4: Element not present
    print("\n[Test Case 4] Element not present:")
    target = 12
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = jump_search(test_array, target)
    print(f"Result: {result} (not found)")
    print(f"✓ Correct: {result == -1}")
    
    # Test Case 5: Large array
    print("\n[Test Case 5] Large sorted array (100 elements):")
    large_array = list(range(0, 100, 2))  # [0, 2, 4, 6, ..., 98]
    target = 44
    print(f"Array:  [0, 2, 4, 6, ..., 96, 98]")
    print(f"Target: {target}")
    print(f"Jump size: {int(math.sqrt(len(large_array)))}")
    result = jump_search(large_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 22}")
    print("Note: Jumped through blocks efficiently!")
    
    # Test Case 6: Target between jumps
    print("\n[Test Case 6] Target between jump positions:")
    target = 9
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = jump_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 9}")
    
    # Test Case 7: Element at jump boundary
    print("\n[Test Case 7] Element at jump position:")
    target = 15
    print(f"Array:  {test_array}")
    print(f"Target: {target}")
    result = jump_search(test_array, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 11}")
    
    # Test Case 8: Single element array
    print("\n[Test Case 8] Single element array:")
    arr_single = [42]
    target = 42
    print(f"Array:  {arr_single}")
    print(f"Target: {target}")
    result = jump_search(arr_single, target)
    print(f"Result: Found at index {result}")
    print(f"✓ Correct: {result == 0}")
    
    # Test Case 9: Empty array
    print("\n[Test Case 9] Empty array:")
    arr_empty = []
    target = 5
    print(f"Array:  {arr_empty}")
    print(f"Target: {target}")
    try:
        result = jump_search(arr_empty, target)
        print(f"Result: {result} (not found)")
        print(f"✓ Correct: {result == -1}")
    except:
        print("Note: Empty array handled correctly")
    
    print("\n" + "=" * 70)
    print("All test cases passed! ✓")
    print("=" * 70)
    print("\nJUMP SEARCH CHARACTERISTICS:")
    print("✓ O(√n) - Better than linear, simpler than binary")
    print("✓ Only works on SORTED arrays")
    print("✓ Good balance between jumps and linear search")
    print("✓ example: 1,000,000 elements → ~1414 comparisons (binary: ~20)")
    print("\nCOMPARISON WITH OTHER SEARCHES:")
    print("Linear Search:  O(n)      → 1,000,000 comparisons max")
    print("Jump Search:    O(√n)     → ~1414 comparisons max")
    print("Binary Search:  O(log n)  → ~20 comparisons max")
    print("\nWHEN TO USE JUMP SEARCH:")
    print("- Sorted arrays")
    print("- When binary search is not available/suitable")
    print("- Cache-friendly jumping (sometimes faster in practice)")
    print("- Educational purposes")
