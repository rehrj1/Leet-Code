# Sorting Algorithms

A comprehensive collection of sorting algorithms implemented in Python with detailed explanations, complexity analysis, and test cases for each algorithm.

## 📚 Algorithms Included

| # | Algorithm | Time (Best) | Time (Avg) | Time (Worst) | Space | Stable | Type |
|---|-----------|-------------|------------|--------------|-------|--------|------|
| 1 | [Bubble Sort](1_bubble_sort.py) | O(n) | O(n²) | O(n²) | O(1) | ✅ Yes | Comparison |
| 2 | [Selection Sort](2_selection_sort.py) | O(n²) | O(n²) | O(n²) | O(1) | ❌ No | Comparison |
| 3 | [Insertion Sort](3_insertion_sort.py) | O(n) | O(n²) | O(n²) | O(1) | ✅ Yes | Comparison |
| 4 | [Merge Sort](4_merge_sort.py) | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ Yes | Divide & Conquer |
| 5 | [Quick Sort](5_quick_sort.py) | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ No | Divide & Conquer |
| 6 | [Heap Sort](6_heap_sort.py) | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ No | Comparison |
| 7 | [Counting Sort](7_counting_sort.py) | O(n+k) | O(n+k) | O(n+k) | O(n+k) | ✅ Yes | Non-Comparison |
| 8 | [Radix Sort](8_radix_sort.py) | O(d×n) | O(d×n) | O(d×n) | O(n+k) | ✅ Yes | Non-Comparison |
| 9 | [Shell Sort](9_shell_sort.py) | O(n) | O(n log n) | O(n²) | O(1) | ❌ No | Comparison |
| 10 | [Cocktail Sort](10_cocktail_sort.py) | O(n) | O(n²) | O(n²) | O(1) | ✅ Yes | Comparison |

## 🚀 Quick Start

### Run a specific algorithm:
```bash
python 1_bubble_sort.py
python 4_merge_sort.py
python 8_radix_sort.py
```

### Example output:
```
======================================================================
BUBBLE SORT - Step by Step Demonstration
======================================================================

[Test Case 1] Random unsorted array:
Input:  [5, 3, 8, 4, 2]
Output: [2, 3, 4, 5, 8]
✓ Sorted correctly: True
```

## 📖 Algorithm Categories

### Comparison-Based Sorts
These algorithms compare elements to determine their order.

1. **Bubble Sort** - Simple but slow. Good for learning.
2. **Selection Sort** - Always O(n²). Finds minimum repeatedly.
3. **Insertion Sort** - Great for small/nearly sorted arrays.
4. **Merge Sort** - Guaranteed O(n log n). Stable and reliable.
5. **Quick Sort** - Fast average case. Most practical choice.
6. **Heap Sort** - Guaranteed O(n log n) with O(1) space.
7. **Shell Sort** - Improved insertion sort with gaps.
8. **Cocktail Sort** - Bidirectional bubble sort. Better than bubble.

### Non-Comparison Sorts
These algorithms don't compare elements, using counting or digit-based methods.

9. **Counting Sort** - O(n+k) for integers in range [0, k].
10. **Radix Sort** - O(d×n) for d-digit numbers.

## 🎯 Algorithm Selection Guide

**Use Bubble Sort if:**
- Learning sorting algorithms
- Data size is very small (< 10 elements)

**Use Selection Sort if:**
- You need guaranteed O(n²) behavior
- Simplicity is more important than speed

**Use Insertion Sort if:**
- Data is small or nearly sorted
- Want stable sort with O(1) space

**Use Merge Sort if:**
- Need guaranteed O(n log n) performance
- Stability is required
- Memory isn't a concern

**Use Quick Sort if:**
- Want practical fast algorithm
- Average performance is more important than worst-case
- In-place sorting is desired

**Use Heap Sort if:**
- Need guaranteed O(n log n) with O(1) space
- Worst-case performance matters

**Use Counting Sort if:**
- Sorting integers with known small range
- Non-negative integers only

**Use Radix Sort if:**
- Sorting many integers with limited digits
- Want faster than comparison-based sorts

**Use Shell Sort if:**
- Simple in-place sort with good practical performance
- Size is medium (100-10000 elements)

## 📁 File Structure

```
sorting_algorithms/
│
├── 1_bubble_sort.py          # O(n²) comparison sort
├── 2_selection_sort.py       # O(n²) selection-based sort
├── 3_insertion_sort.py       # O(n²) insertion-based sort
├── 4_merge_sort.py           # O(n log n) divide & conquer
├── 5_quick_sort.py           # O(n log n) pivot-based
├── 6_heap_sort.py            # O(n log n) heap-based
├── 7_counting_sort.py        # O(n+k) non-comparison
├── 8_radix_sort.py           # O(d×n) digit-based
├── 9_shell_sort.py           # O(n log n) gapped insertion
├── 10_cocktail_sort.py       # O(n²) bidirectional bubble
│
└── README.md                 # This file
```

## 💡 Key Features

Each file includes:
- ✅ **Detailed Explanation** - How the algorithm works with visual examples
- ✅ **Complexity Analysis** - Best, average, and worst-case time/space
- ✅ **Line-by-Line Comments** - Every line explained
- ✅ **Walkthrough Examples** - Step-by-step sorting examples
- ✅ **Multiple Test Cases** - 8-11 test cases covering edge cases
- ✅ **Use Case Guidance** - When to use each algorithm

## 🧪 Test Cases Covered

Each algorithm is tested with:
- Random unsorted arrays
- Already sorted arrays
- Reverse sorted arrays
- Arrays with duplicates
- Arrays with negative numbers
- Nearly sorted arrays
- Single element arrays
- Empty arrays
- Arrays with specific patterns

## ⏱️ Complexity Comparison

```
Algorithm         | Best      | Average   | Worst     | Space   | Stable
─────────────────┼───────────┼───────────┼───────────┼─────────┼────────
Bubble Sort       | O(n)      | O(n²)     | O(n²)     | O(1)    | Yes
Selection Sort    | O(n²)     | O(n²)     | O(n²)     | O(1)    | No
Insertion Sort    | O(n)      | O(n²)     | O(n²)     | O(1)    | Yes
Merge Sort        | O(n log n)| O(n log n)| O(n log n)| O(n)    | Yes
Quick Sort        | O(n log n)| O(n log n)| O(n²)     | O(log n)| No
Heap Sort         | O(n log n)| O(n log n)| O(n log n)| O(1)    | No
Counting Sort     | O(n+k)    | O(n+k)    | O(n+k)    | O(n+k)  | Yes
Radix Sort        | O(d×n)    | O(d×n)    | O(d×n)    | O(n+k)  | Yes
Shell Sort        | O(n)      | O(n log n)| O(n²)     | O(1)    | No
Cocktail Sort     | O(n)      | O(n²)     | O(n²)     | O(1)    | Yes
```

## 📊 Visual Performance (relative)

```
Small Arrays (< 100):
  Best: Insertion Sort, Selection Sort
  Good: Bubble Sort, Cocktail Sort
  
Medium Arrays (100-1000):
  Best: Quick Sort, Merge Sort
  Good: Heap Sort, Shell Sort
  
Large Arrays (> 1000):
  Best: Merge Sort (guaranteed), Quick Sort (average)
  Good: Heap Sort
  
Integer Arrays (Special):
  Best: Radix Sort, Counting Sort
  Good: Quick Sort, Merge Sort
```

## 🎓 Learning Resources

### Understanding Each Algorithm

**Bubble Sort**
- Repeatedly steps through list comparing adjacent elements
- Simple but inefficient for large datasets

**Selection Sort**
- Finds minimum element and places in correct position
- Always O(n²), not affected by input order

**Insertion Sort**
- Builds sorted array by inserting one element at a time
- Great for small/nearly-sorted data

**Merge Sort**
- Divides array in half, sorts each half, then merges
- Guaranteed O(n log n), uses extra space

**Quick Sort**
- Picks pivot and partitions around it
- Fast average case, but risky worst case

**Heap Sort**
- Uses heap data structure to find and extract max
- Guaranteed O(n log n) with O(1) space

**Counting Sort**
- Counts occurrence of each value
- Only works for limited range integers

**Radix Sort**
- Sorts by digit position (like sorting by postal code)
- Very fast for many fixed-length numbers

**Shell Sort**
- Generalized insertion sort with gaps
- Better than insertion sort, simpler than merge sort

**Cocktail Sort**
- Bubble sort that works bidirectionally
- Better than bubble sort for some cases

## 💻 Requirements

- Python 3.6+
- No external dependencies

## 🔗 How to Use with GitHub

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/leet-code.git
   cd leet-code/sorting_algorithms
   ```

2. **Run an algorithm:**
   ```bash
   python 4_merge_sort.py
   ```

3. **Study the code:**
   - Open any `.py` file
   - Read the docstrings at the top
   - Follow the line-by-line comments
   - Check the test cases

4. **Modify and experiment:**
   - Change the test arrays
   - Add your own test cases
   - Try different gap sequences for Shell Sort
   - Implement different pivot strategies for Quick Sort

## 📝 Code Quality

All code follows:
- ✅ PEP 8 style guidelines
- ✅ Clear variable names
- ✅ Comprehensive comments
- ✅ Type hints in docstrings
- ✅ Extensive test coverage

## 🤝 Contributing

Feel free to:
- Add more test cases
- Implement variations of algorithms
- Add visualizations
- Improve documentation
- Add performance comparisons

## 📄 License

This project is open source and available for educational use.

## 🎯 Learning Outcomes

After studying these algorithms, you'll understand:
- How each sorting algorithm works
- When to use each algorithm
- Time and space complexity tradeoffs
- How to analyze algorithm performance
- Divide and conquer strategies
- Non-comparison sorting approaches

---

**Happy Sorting! 🎉**

For questions or improvements, feel free to contribute!
