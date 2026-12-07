from typing import List


class Solution:

  def palindromePairs(self, words: List[str]) -> List[List[int]]:
    # Map each word to its original index for O(1) lookups
    word_to_idx = {word: i for i, word in enumerate(words)}
    res = []

    for i, word in enumerate(words):
      n = len(word)

      # Iterate through all possible split points (0 to n inclusive)
      for j in range(n + 1):
        prefix = word[:j]
        suffix = word[j:]

        # Case 1: Prefix is a palindrome -> look for reversed(suffix) in front
        if prefix == prefix[::-1]:
          back = suffix[::-1]
          if back in word_to_idx and word_to_idx[back] != i:
            res.append([word_to_idx[back], i])

        # Case 2: Suffix is a palindrome -> look for reversed(prefix) at the end
        # j != n avoids duplicate pairs when word is split as (word, "") and ("", word)
        if j != n and suffix == suffix[::-1]:
          front = prefix[::-1]
          if front in word_to_idx and word_to_idx[front] != i:
            res.append([i, word_to_idx[front]])

    return res

        