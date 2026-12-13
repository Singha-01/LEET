import random

class RandomizedSet:

    def __init__(self):
        self.nums = []
        self.val_to_idx = {}

    def insert(self, val: int) -> bool:
        if val in self.val_to_idx:
            return False
        
        self.val_to_idx[val] = len(self.nums)
        self.nums.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.val_to_idx:
            return False
        
        # Get index of element to remove and value of last element
        idx_to_remove = self.val_to_idx[val]
        last_val = self.nums[-1]
        
        # Swap the last element into the spot of the removed element
        self.nums[idx_to_remove] = last_val
        self.val_to_idx[last_val] = idx_to_remove
        
        # Remove the last element and delete val from map
        self.nums.pop()
        del self.val_to_idx[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)