class Solution:
    def maxProduct(self, words: list[str]) -> int:
        mask_max_len = {}
        
        # Step 1: Map each unique character bitmask to the longest word having that mask
        for word in words:
            mask = 0
            for ch in word:
                mask |= 1 << (ord(ch) - ord('a'))
            if len(word) > mask_max_len.get(mask, 0):
                mask_max_len[mask] = len(word)
                
        # Step 2: Check all pairs of masks with zero overlapping bits
        max_prod = 0
        masks = list(mask_max_len.items())
        for i in range(len(masks)):
            mask1, len1 = masks[i]
            for j in range(i + 1, len(masks)):
                mask2, len2 = masks[j]
                if (mask1 & mask2) == 0:
                    max_prod = max(max_prod, len1 * len2)
                    
        return max_prod