# Leet Code - Sorting & Searching Algorithms

A comprehensive collection of **sorting** and **searching algorithms** implemented in Python with detailed explanations, complexity analysis, step-by-step walkthroughs, and extensive test cases for each algorithm.

## 📚 Project Overview

This repository contains implementations of fundamental computer science algorithms with a focus on **education and understanding**. Each algorithm file includes:

- ✅ **Complete Implementation** - Fully working code
- ✅ **Complexity Analysis** - Best, average, and worst-case time/space complexity
- ✅ **Line-by-Line Comments** - Every line explained in detail
- ✅ **Algorithm Walkthrough** - Step-by-step examples
- ✅ **Multiple Test Cases** - 8-11 comprehensive test cases
- ✅ **Use Case Guidance** - When and why to use each algorithm

## 📂 Directory Structure

```
Leet-Code/
│
├── sorting_algorithms/          # 10 Sorting Algorithms
│   ├── 1_bubble_sort.py
│   ├── 2_selection_sort.py
│   ├── 3_insertion_sort.py
│   ├── 4_merge_sort.py
│   ├── 5_quick_sort.py
│   ├── 6_heap_sort.py
│   ├── 7_counting_sort.py
│   ├── 8_radix_sort.py
│   ├── 9_shell_sort.py
│   ├── 10_cocktail_sort.py
│   └── README.md
│
├── searching_algorithms/        # 7 Searching Algorithms
│   ├── 1_linear_search.py
│   ├── 2_binary_search.py
│   ├── 3_jump_search.py
│   ├── 4_ternary_search.py
│   ├── 5_exponential_search.py
│   ├── 6_interpolation_search.py
│   └── 7_fibonacci_search.py
│
├── .gitignore
├── README.md                    # This file
└── Test.py
```

## 🔤 Sorting Algorithms

| # | Algorithm | Time (Best) | Time (Avg) | Time (Worst) | Space | Stable | Type |
|---|-----------|-------------|------------|--------------|-------|--------|------|
| 1 | **Bubble Sort** | O(n) | O(n²) | O(n²) | O(1) | ✅ | Comparison |
| 2 | **Selection Sort** | O(n²) | O(n²) | O(n²) | O(1) | ❌ | Comparison |
| 3 | **Insertion Sort** | O(n) | O(n²) | O(n²) | O(1) | ✅ | Comparison |
| 4 | **Merge Sort** | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ | Divide & Conquer |
| 5 | **Quick Sort** | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ | Divide & Conquer |
| 6 | **Heap Sort** | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ | Comparison |
| 7 | **Counting Sort** | O(n+k) | O(n+k) | O(n+k) | O(n+k) | ✅ | Non-Comparison |
| 8 | **Radix Sort** | O(d×n) | O(d×n) | O(d×n) | O(n+k) | ✅ | Non-Comparison |
| 9 | **Shell Sort** | O(n) | O(n log n) | O(n²) | O(1) | ❌ | Comparison |
| 10 | **Cocktail Sort** | O(n) | O(n²) | O(n²) | O(1) | ✅ | Comparison |

### Sorting Algorithm Selection

**Use Bubble Sort if:**
- Learning sorting algorithms
- Data size < 10 elements

**Use Selection Sort if:**
- Guaranteed O(n²) needed
- Simplicity > speed

**Use Insertion Sort if:**
- Data is small or nearly sorted
- Need stable sort with O(1) space

**Use Merge Sort if:**
- Need guaranteed O(n log n)
- Stability is required
- Have extra space available

**Use Quick Sort if:**
- Want fastest practical sort
- Average performance matters most
- In-place sorting needed

**Use Heap Sort if:**
- Need guaranteed O(n log n)
- O(1) space required
- Worst-case performance critical

**Use Counting Sort if:**
- Sorting integers in fixed range
- Non-negative integers only

**Use Radix Sort if:**
- Many fixed-length numbers
- Want faster than comparison sorts

**Use Shell Sort if:**
- Medium-size arrays (100-10000)
- Simple in-place needed

## 🔍 Searching Algorithms

| # | Algorithm | Time (Best) | Time (Avg) | Time (Worst) | Space | Sorted Required |
|---|-----------|-------------|------------|--------------|-------|-----------------|
| 1 | **Linear Search** | O(1) | O(n) | O(n) | O(1) | ❌ No |
| 2 | **Binary Search** | O(1) | O(log n) | O(log n) | O(1) | ✅ Yes |
| 3 | **Jump Search** | O(1) | O(√n) | O(√n) | O(1) | ✅ Yes |
| 4 | **Ternary Search** | O(1) | O(log₃ n) | O(log₃ n) | O(1) | ✅ Yes |
| 5 | **Exponential Search** | O(1) | O(log n) | O(log n) | O(1) | ✅ Yes |
| 6 | **Interpolation Search** | O(1) | O(log log n) | O(n) | O(1) | ✅ Yes |
| 7 | **Fibonacci Search** | O(1) | O(log n) | O(log n) | O(1) | ✅ Yes |

### Searching Algorithm Selection

**Use Linear Search if:**
- Unsorted arrays
- Small arrays
- Any data type
- Need all occurrences

**Use Binary Search if:**
- Sorted arrays
- Large datasets
- Fast search needed
- Standard choice

**Use Jump Search if:**
- Sorted arrays
- No binary search available
- Cache optimization needed

**Use Exponential Search if:**
- Unbounded arrays
- Elements near beginning
- Unknown array size

**Use Interpolation Search if:**
- Uniformly distributed data
- Integer arrays
- Want O(log log n) avg case

**Use Fibonnaci Search if:**
- Educational purposes
- Special optimization needed

## 🚀 Quick Start

### Run a Sorting Algorithm
```bash
python sorting_algorithms/1_bubble_sort.py
python sorting_algorithms/4_merge_sort.py
python sorting_algorithms/8_radix_sort.py
```

### Run a Searching Algorithm
```bash
python searching_algorithms/1_linear_search.py
python searching_algorithms/2_binary_search.py
python searching_algorithms/6_interpolation_search.py
```

### Example Output
```
======================================================================
BUBBLE SORT - Step by Step Demonstration
======================================================================

[Test Case 1] Random unsorted array:
Input:  [5, 3, 8, 4, 2]
Output: [2, 3, 4, 5, 8]
✓ Sorted correctly: True

[Test Case 2] Already sorted array (Best Case - O(n)):
Input:  [1, 2, 3, 4, 5]
Output: [1, 2, 3, 4, 5]
✓ Sorted correctly: True
```

## 📊 Complexity Comparison

### Sorting Algorithms
```
Size: 1,000 elements
─────────────────────────────────────
Bubble Sort:    ~1,000,000 comparisons (O(n²))
Selection Sort: ~1,000,000 comparisons (O(n²))
Insertion Sort: ~250,000 comparisons (O(n²) avg)
Merge Sort:     ~10,000 comparisons (O(n log n))
Quick Sort:     ~10,000 comparisons (O(n log n) avg)
Heap Sort:      ~10,000 comparisons (O(n log n))

Size: 1,000,000 elements
─────────────────────────────────────
Bubble Sort:    ~1,000,000,000,000 comparisons ❌ TOO SLOW
Quick Sort:     ~20,000,000 comparisons ✅ FAST
```

### Searching Algorithms
```
Size: 1,000,000 elements (Sorted)
─────────────────────────────────────
Linear Search:     ~500,000 comparisons (O(n) avg)
Binary Search:     ~20 comparisons (O(log n))
Jump Search:       ~1,414 comparisons (O(√n))
Interpolation:     ~4 comparisons (O(log log n)) if uniform
```

## 🎓 Learning Path

### Beginner
1. Start with **Linear Search** - understand sequential searching
2. Learn **Bubble Sort** - simplest sorting algorithm
3. Try **Selection Sort** - understand selection concept
4. Practice **Insertion Sort** - good for small lists

### Intermediate
1. Study **Binary Search** - fundamental logarithmic search
2. Learn **Merge Sort** - powerful divide & conquer
3. Understand **Quick Sort** - practical fast sorting
4. Try **Heap Sort** - heap data structure application

### Advanced
1. Master **Jump Search** - optimized linear search
2. Study **Counting/Radix Sort** - non-comparison approaches
3. Learn **Exponential/Interpolation** - special cases
4. Implement **Fibonacci Search** - mathematical approach

## 💻 Requirements

- Python 3.6+
- No external dependencies required
- Works on Windows, macOS, and Linux

## 🔗 How to Use on GitHub

1. **Clone the repository:**
   ```bash
   git clone https://github.com/rehrj1/Leet-Code.git
   cd Leet-Code
   ```

2. **Run an algorithm:**
   ```bash
   python sorting_algorithms/4_merge_sort.py
   ```

3. **Study the code:**
   - Read docstrings (top explanation)
   - Follow line-by-line comments
   - Check algorithm walkthrough examples
   - Review test cases

4. **Modify and experiment:**
   - Change test arrays
   - Add more test cases
   - Implement variations
   - Compare performance

## 📝 Code Quality

All code follows:
- ✅ PEP 8 style guidelines
- ✅ Clear, descriptive variable names
- ✅ Comprehensive comments
- ✅ Type hints in docstrings
- ✅ Extensive test coverage

## 🎯 Key Learning Outcomes

After studying these algorithms, you'll understand:

✅ **How each algorithm works** - Step-by-step logic
✅ **Time & Space Complexity** - Big O analysis
✅ **When to use each** - Trade-offs and choices
✅ **Divide & Conquer** - Merge sort, quick sort approach
✅ **Optimization Techniques** - How to improve algorithms
✅ **Data Structures** - How heaps and arrays interact
✅ **Problem-Solving** - Approaching algorithm design

## 📈 Performance Visualization

```
SORTING PERFORMANCE (for 10,000 elements)
─────────────────────────────────────────
O(n²) algorithms: Takes seconds
O(n log n) algorithms: Takes milliseconds
O(n+k) algorithms: Takes microseconds

SEARCHING PERFORMANCE (for 1,000,000 elements)
──────────────────────────────────────────────
O(n) - Linear: ~500,000 operations
O(log n) - Binary: ~20 operations 
O(log log n) - Interpolation: ~4 operations
```

## 🤝 Contributing

Feel free to contribute by:
- Adding more test cases
- Implementing algorithm variations
- Adding visualizations
- Improving documentation
- Adding performance benchmarks
- Creating comparison tools

## 📄 License

This project is open source and available for educational use.

## ❓ FAQ

**Q: Which sorting algorithm should I use?**
A: For general use, **Quick Sort** or **Merge Sort**. Quick Sort is faster on average, Merge Sort guarantees O(n log n).

**Q: Why are there so many sorting algorithms?**
A: Different algorithms excel in different scenarios. Choice depends on:
- Data size
- Data distribution
- Memory constraints
- Stability requirements

**Q: Which search algorithm is fastest?**
A: **Binary Search** for sorted arrays (O(log n)). **Interpolation Search** can be O(log log n) on uniform data.

**Q: Can I use these algorithms in production?**
A: These are educational implementations. Python's built-in `sorted()` and Java's arrays are optimized. Use these to **understand** algorithms.

**Q: What's the difference between stable and unstable sorts?**
A: Stable sorts maintain relative order of equal elements. Matters for objects with multiple fields.

## 🌟 Highlights

- **17 Total Algorithms** - 10 Sorting + 7 Searching
- **3,000+ Lines of Code** - Fully commented
- **100+ Test Cases** - Covering all scenarios
- **Zero Dependencies** - Pure Python
- **Production Ready** - Professional code quality

## 📞 Get Help

- Read the comments in each file
- Check the algorithm walkthrough examples
- Review test cases for usage patterns
- Study the complexity analysis

## 🎉 Happy Learning!

Start with an algorithm that interests you. Read the explanation, follow the code, run the tests, and modify it. That's how you truly learn!

---

**Repository:** https://github.com/rehrj1/Leet-Code
**Author:** rehrj1
**Last Updated:** February 2026
