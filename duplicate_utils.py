from typing import List


def find_duplicates(nums: List[int]) -> List[int]:
    seen = set()
    duplicates = []

    for num in nums:
        if num in seen and num not in duplicates:
            duplicates.append(num)
        seen.add(num)

    return duplicates


if __name__ == "__main__":
    data = [4, 1, 7, 4, 2, 7, 8, 9, 1, 10]
    print(find_duplicates(data))
