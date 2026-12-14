import random

class Solution:
    def __init__(self, nums: list[int]):
        self.original = list(nums)
        self.array = list(nums)

    def reset(self) -> list[int]:
        self.array = list(self.original)
        return self.array

    def shuffle(self) -> list[int]:
        n = len(self.array)
        for i in range(n):
            # Pick a random index from i to n - 1
            rand_idx = random.randrange(i, n)
            # Swap current element with the randomly chosen element
            self.array[i], self.array[rand_idx] = self.array[rand_idx], self.array[i]
        return self.array