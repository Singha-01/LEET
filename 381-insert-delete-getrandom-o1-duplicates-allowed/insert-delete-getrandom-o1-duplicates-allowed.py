import random

class RandomizedCollection:

    def __init__(self):
        self.nums = []
        self.pos = []
        self.val_to_indices = {}

    def insert(self, val: int) -> bool:
        indices = self.val_to_indices.get(val)
        if not indices:
            self.val_to_indices[val] = [len(self.nums)]
            self.pos.append(0)
            self.nums.append(val)
            return True

        self.pos.append(len(indices))
        indices.append(len(self.nums))
        self.nums.append(val)
        return False

    def remove(self, val: int) -> bool:
        indices = self.val_to_indices.get(val)
        if not indices:
            return False

        idx_to_remove = indices.pop()
        last_idx = len(self.nums) - 1

        if idx_to_remove != last_idx:
            last_val = self.nums[last_idx]
            last_pos = self.pos[last_idx]

            self.nums[idx_to_remove] = last_val
            self.pos[idx_to_remove] = last_pos
            self.val_to_indices[last_val][last_pos] = idx_to_remove

        self.nums.pop()
        self.pos.pop()
        return True

    def getRandom(self) -> int:
        return self.nums[random.randrange(len(self.nums))]