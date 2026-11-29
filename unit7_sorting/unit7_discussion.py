"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    Bubble Sort: repeatedly compare adjacent elements and swap them
    when they are out of order. Each pass moves the largest remaining
    value to the end of the unsorted portion.

    Time: O(n^2) worst/average, O(n) best (already sorted, thanks to
    the early-exit check). Extra space: O(1) beyond the copy.
    """
    # Work on a copy so the caller's original list is not modified
    result = lst[:]
    n = len(result)

    # Each pass places one more element in its final position at the end
    for end in range(n - 1, 0, -1):
        swapped = False

        # Compare each adjacent pair in the still-unsorted part
        for i in range(end):
            if result[i] > result[i + 1]:
                # Out of order, so swap the pair
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True

        # If no swaps happened, the list is already sorted, so stop early
        if not swapped:
            break

    return result


def merge_sort(lst):
    """
    Merge Sort: recursively split the list in half, sort each half,
    then merge the two sorted halves into one sorted list.

    Time: O(n log n) in all cases. Extra space: O(n).
    """
    # Base case: an empty list or a single element is already sorted
    if len(lst) <= 1:
        return lst[:]

    # Divide: split the list at the midpoint
    mid = len(lst) // 2

    # Conquer: recursively sort each half
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])

    # Combine: merge the two sorted halves
    return merge(left, right)


def merge(left, right):
    """
    Merge two already-sorted lists into one sorted list.

    Uses <= when comparing so equal values keep their original order
    (left before right), which makes the sort stable.
    """
    merged = []
    i = 0  # index into left
    j = 0  # index into right

    # Repeatedly take the smaller front value from either list
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # One list is exhausted; append whatever remains of the other
    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged


def run_test(label, data):
    # Sort data with both algorithms and display labeled results.
    bubble_result = bubble_sort(data)
    merge_result = merge_sort(data)

    print(f"{label}")
    print(f"  Original:    {data}")
    print(f"  Bubble Sort: {bubble_result}")
    print(f"  Merge Sort:  {merge_result}")
    print(f"  Results match: {bubble_result == merge_result}")
    print(f"  Matches Python's sorted(): {bubble_result == sorted(data)}")


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # DATASET #1
    # ===============================
    print("\n=== DATASET #1 ===")
    dataset1 = [64, 34, 25, 12, 22, 11, 90, 5]
    run_test("Dataset #1", dataset1)

    # ===============================
    # DATASET #2
    # ===============================
    print("\n=== DATASET #2 ===")
    dataset2 = [88, 3, 47, 19, 73, 56, 2, 31, 65]
    run_test("Dataset #2", dataset2)
    # Both algorithms produce identical sorted output.
    # Bubble sort makes O(n^2) adjacent comparisons, while merge sort splits and merges in O(n log n) time.
    # The gap matters most on large inputs.

    # ===============================
    # EDGE CASES
    # ===============================
    print("\n=== EDGE CASE TESTS ===")

    run_test("Edge case 1: Empty list", [])
    # Nothing to compare. Bubble sort's loops never run,
    # and merge sort hits its base case (length <= 1) immediately.
    # Both return an empty list.

    run_test("Edge case 2: Single-element list", [42])
    # A single element is already sorted. Both algorithms return a copy
    # without any comparisons.
    
    # ===============================
    # REAL-WORLD USAGE
    # ===============================
    # Game leaderboard: (score, player), sorted by score.
    scores = [(2450, "Maya"), (980, "Jake"), (1200, "Alex"), (750, "Emily")]
    print("Original order:")
    for score, player in scores:
        print(f"  {player}: {score}")
    
    print("\nSorted by score:")
    ranked_scores = merge_sort(scores)[::-1] # Reverse for highest scores first
    
    print("\nRanked by score:")
    for score, player in ranked_scores:
        print(f"  {player}: {score}")


if __name__ == "__main__":
    main()
