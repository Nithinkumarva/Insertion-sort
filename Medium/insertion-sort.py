from typing import List

def insertionSort(arr: List[int]) -> List[int]:
    # Your code here
    pass

# Read input
arr = list(map(int, input().split()))
result = insertionSort(arr)
print(' '.join(map(str, result)))