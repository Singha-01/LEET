class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        n = len(nums)
        counts = [0] * n
        indexed_nums = list(enumerate(nums))  # (original_index, value)

        def merge_sort(arr: list[tuple[int, int]]) -> list[tuple[int, int]]:
            if len(arr) <= 1:
                return arr

            mid = len(arr) // 2
            left = merge_sort(arr[:mid])
            right = merge_sort(arr[mid:])

            merged = []
            i = j = 0
            right_smaller = 0

            while i < len(left) and j < len(right):
                if right[j][1] < left[i][1]:
                    merged.append(right[j])
                    right_smaller += 1
                    j += 1
                else:
                    counts[left[i][0]] += right_smaller
                    merged.append(left[i])
                    i += 1

            while i < len(left):
                counts[left[i][0]] += right_smaller
                merged.append(left[i])
                i += 1

            while j < len(right):
                merged.append(right[j])
                j += 1

            return merged

        merge_sort(indexed_nums)
        return counts