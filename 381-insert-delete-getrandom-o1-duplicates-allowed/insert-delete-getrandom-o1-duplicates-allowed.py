import random
from collections import defaultdict

class RandomizedCollection:

    def __init__(self):
        self.nums = []
        self.val_to_indices = defaultdict(set)

    def insert(self, val: int) -> bool:
        is_new = len(self.val_to_indices[val]) == 0
        self.val_to_indices[val].add(len(self.nums))
        self.nums.append(val)
        return is_new

    def remove(self, val: int) -> bool:
        if not self.val_to_indices[val]:
            return False

        idx_to_remove = self.val_to_indices[val].pop()
        last_val = self.nums[-1]

        self.nums[idx_to_remove] = last_val
        self.val_to_indices[last_val].add(idx_to_remove)
        self.val_to_indices[last_val].discard(len(self.nums) - 1)

        self.nums.pop()
        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)