class Solution:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        k = len(primes)
        ugly = [1] * n
        pointers = [0] * k
        candidates = list(primes)  # primes[j] * ugly[0]
        
        for i in range(1, n):
            next_ugly = min(candidates)
            ugly[i] = next_ugly
            
            for j in range(k):
                if candidates[j] == next_ugly:
                    pointers[j] += 1
                    candidates[j] = primes[j] * ugly[pointers[j]]
                    
        return ugly[-1]