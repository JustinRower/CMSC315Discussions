# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Implementation

All code is in `unit7_discussion.py`. Run it with `python unit7_discussion.py`.

### Sorting Functions

- `bubble_sort(lst)`: Copies the list, then repeatedly compares adjacent elements and swaps any that are out of order. Each pass moves the largest remaining value to the end of the unsorted portion. It stops early if a pass makes no swaps. Time: O(n²) worst and average case, O(n) best case. Extra space: O(1) beyond the copy.
- `merge_sort(lst)`: Recursively splits the list in half until each piece has zero or one element (the base case), sorts each half, and combines them with `merge`. Time: O(n log n) in all cases. Extra space: O(n).
- `merge(left, right)`: Merges two already-sorted lists into one sorted list by repeatedly taking the smaller front value, then appending whatever remains. It uses `<=` so equal values keep their original order, which makes the sort stable.

Neither function modifies the list that is passed in. Both return a new sorted list.

### Test Harness

- `run_test(label, data)`: Sorts the same list with both algorithms, then prints the original list, each result, whether the two results match, and whether they match Python's built-in `sorted()`.

### Program Flow (`main`)

1. **Dataset #1 and Dataset #2:** Two different unsorted integer lists, each sorted with both algorithms.
2. **Edge cases:** An empty list and a single-element list, each with a comment explaining the behavior.
3. **Real-world usage:** A game leaderboard stored as `(score, player)` tuples. Python compares tuples element by element, so `merge_sort` sorts them by score. The result is reversed to list the highest scores first.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and contrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.