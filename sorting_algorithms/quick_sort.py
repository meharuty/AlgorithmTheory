def quick_sort(arr: list[int]) -> list[int]:
    def partition(low: int, high: int) -> int:
        pivot = arr[(low + high) // 2]
        left, right = low, high

        while left <= right:
            while arr[left] < pivot:
                left += 1
            while arr[right] > pivot:
                right -= 1
            if left <= right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1

        return left

    def sort(low: int, high: int) -> None:
        while low < high:
            split = partition(low, high)
            left_size = split - low
            right_size = high - split + 1

            if left_size < right_size:
                sort(low, split - 1)
                low = split
            else:
                sort(split, high)
                high = split - 1

    sort(0, len(arr) - 1)
    return arr


if __name__ == "__main__":
    sample_data = [12, 11, 13, 5, 6, 7]
    print("Sorted array:", quick_sort(sample_data))
