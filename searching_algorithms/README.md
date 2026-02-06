# Searching Algorithms

A comprehensive collection of searching algorithms implemented in Python with detailed explanations, complexity analysis, and test cases for each algorithm.

## 📚 Algorithms Included

| # | Algorithm | Time (Best) | Time (Avg) | Time (Worst) | Space | Sorted Required |
|---|-----------|-------------|------------|--------------|-------|-----------------|
| 1 | [Linear Search](1_linear_search.py) | O(1) | O(n) | O(n) | O(1) | ❌ No |
| 2 | [Binary Search](2_binary_search.py) | O(1) | O(log n) | O(log n) | O(1) | ✅ Yes |
| 3 | [Jump Search](3_jump_search.py) | O(1) | O(√n) | O(√n) | O(1) | ✅ Yes |
| 4 | [Ternary Search](4_ternary_search.py) | O(1) | O(log₃ n) | O(log₃ n) | O(1) | ✅ Yes |
| 5 | [Exponential Search](5_exponential_search.py) | O(1) | O(log n) | O(log n) | O(1) | ✅ Yes |
| 6 | [Interpolation Search](6_interpolation_search.py) | O(1) | O(log log n) | O(n) | O(1) | ✅ Yes |
| 7 | [Fibonacci Search](7_fibonacci_search.py) | O(1) | O(log n) | O(log n) | O(1) | ✅ Yes |

## 🚀 Quick Start

### Run a specific algorithm:
```bash
python 1_linear_search.py
python 2_binary_search.py
python 6_interpolation_search.py
```

### Example output:
```
======================================================================
BINARY SEARCH - Step by Step Demonstration
======================================================================

[Test Case 1] Element present (in middle):
Array:  [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
Target: 9
Result: Found at index 4
✓ Correct: True
```

## 📖 Algorithm Categories

### Linear Searches (No Sorting Required)
- **Linear Search** - Simplest: check each element sequentially

### Binary Searches (Require Sorted Array)
- **Binary Search** - Most common: divide & conquer
- **Jump Search** - Middle ground: jump + linear
- **Ternary Search** - Divides by 3 instead of 2
- **Exponential Search** - Finds range then binary search
- **Interpolation Search** - Estimates position by value
- **Fibonacci Search** - Uses Fibonacci numbers for division

## 🎯 Algorithm Selection Guide

**Use Linear Search if:**
- Array is unsorted
- Array size is very small
- You need all occurrences
- Simplicity is more important

**Use Binary Search if:**
- Array is sorted
- You want standard fast search
- O(log n) performance needed
- Unknown data characteristics

**Use Jump Search if:**
- Sorted array
- Binary search not available
- Cache-friendly access patterns
- Medium-sized arrays

**Use Ternary Search if:**
- Educational purposes only
- Comparing search strategies
- NOT for production use (slower than binary)

**Use Exponential Search if:**
- Unbounded or infinite arrays
- Elements likely near beginning
- Unknown array size
- Online algorithms

**Use Interpolation Search if:**
- Uniformly distributed data
- Integer arrays
- Want O(log log n) avg case
- Data is predictable

**Use Fibonacci Search if:**
- Educational purposes
- Division by golden ratio needed
- Special optimization required

## 📊 Performance Comparison

```
Searching in 1,000,000 elements (Sorted Array)
──────────────────────────────────────────────
Linear Search:     500,000 comparisons (worst case)
Jump Search:       1,414 comparisons
Binary Search:     20 comparisons
Interpolation:     4 comparisons (if uniform data)
Ternary Search:    26 comparisons
Exponential:       20 comparisons
Fibonacci:         20 comparisons
```

## 💡 Key Features

Each file includes:
- ✅ **Detailed Explanation** - How the algorithm works
- ✅ **Complexity Analysis** - Best, average, worst cases
- ✅ **Line-by-Line Comments** - Every line explained
- ✅ **Walkthrough Examples** - Step-by-step searching
- ✅ **Multiple Test Cases** - 9-10 comprehensive tests
- ✅ **Use Case Guidance** - When to use each algorithm

## 🧪 Test Cases Covered

Each algorithm is tested with:
- Element present (various positions)
- Element not present
- First position (best case)
- Last position (worst case)
- Single element array
- Empty array
- Duplicate elements (where applicable)
- Large arrays

## 📊 Sorted Requirement

### Unsorted Data
- ✅ Linear Search

### Sorted Data
- ✅ Binary Search
- ✅ Jump Search
- ✅ Ternary Search
- ✅ Exponential Search
- ✅ Interpolation Search
- ✅ Fibonacci Search

## ⏱️ Complexity Details

### Linear Search
- **Best:** O(1) - Element at first position
- **Average:** O(n) - Element in middle
- **Worst:** O(n) - Element at end or not found

### Binary Search
- **Best:** O(1) - Element at middle (rare)
- **Average:** O(log n)
- **Worst:** O(log n) - Always divides in half

### Jump Search
- **Best:** O(1) - Found immediately
- **Average:** O(√n)
- **Worst:** O(√n) - Jump size = √n

### Exponential Search
- **Best:** O(1) - Found in first range
- **Average:** O(log n) - Logarithmic
- **Worst:** O(log n) - Always logarithmic

### Interpolation Search
- **Best:** O(1) - Found immediately
- **Average:** O(log log n) - On uniform data (VERY fast)
- **Worst:** O(n) - When data is non-uniform

## 🔗 How to Use

1. **Study the algorithm:**
   - Read the docstring at top
   - Review the explanation section
   - Understand the algorithm walkthrough

2. **Run test cases:**
   ```bash
   python 2_binary_search.py
   ```

3. **Examine the implementation:**
   - Follow comments for each line
   - See how conditions work
   - Understand edge cases

4. **Try variations:**
   - Modify search conditions
   - Try different data sets
   - Implement optimizations

## 📈 When Each Algorithm Wins

| Scenario | Best Algorithm |
|----------|-------------------|
| Unsorted data | Linear Search |
| Small array (<100) | Linear or Binary |
| Large sorted array | Binary Search |
| Unbounded array | Exponential Search |
| Uniform integer data | Interpolation Search |
| Cache optimization | Jump Search |
| Educational purposes | Any (pick one) |

## 📝 Code Quality

All code follows:
- ✅ PEP 8 style guidelines
- ✅ Clear variable names
- ✅ Comprehensive comments
- ✅ Type hints in docstrings
- ✅ Extensive test coverage
- ✅ No external dependencies

## 🎓 Learning Path

### Beginner
1. **Linear Search** - Understand basic searching
2. **Binary Search** - Learn divide & conquer

### Intermediate
3. **Jump Search** - Optimize with jumps
4. **Exponential Search** - Handle unbounded data

### Advanced
5. **Ternary Search** - Different partitioning
6. **Interpolation Search** - Value-based positioning
7. **Fibonacci Search** - Mathematical approach

## 🤝 Contributing

Feel free to:
- Add more test cases
- Implement variations
- Add visualizations
- Improve documentation
- Add performance benchmarks

## 📄 License

Open source and available for educational use.

---

**Happy Searching! 🔍**

For questions or improvements, feel free to contribute!
