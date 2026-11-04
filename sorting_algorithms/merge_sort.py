def merge_sort(arr: list[int]) -> list[int]:
    buffer = arr.copy()

    def sort(left: int, right: int) -> None:
        if right - left <= 1:
            return

        middle = (left + right) // 2
        sort(left, middle)
        sort(middle, right)

        i, j, k = left, middle, left
        while i < middle and j < right:
            if arr[i] <= arr[j]:
                buffer[k] = arr[i]
                i += 1
            else:
                buffer[k] = arr[j]
                j += 1
            k += 1

        while i < middle:
            buffer[k] = arr[i]
            i += 1
            k += 1

        while j < right:
            buffer[k] = arr[j]
            j += 1
            k += 1

        arr[left:right] = buffer[left:right]

    sort(0, len(arr))
    return arr


if __name__ == "__main__":
    sample_data = [12, 11, 13, 5, 6, 7]
    print("Sorted array:", merge_sort(sample_data))
