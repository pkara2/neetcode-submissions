class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        my_hash_set = set()
        l = 0

        for r in range(len(s)):
            while s[r] in my_hash_set:
                my_hash_set.remove(s[l])
                l += 1
            my_hash_set.add(s[r])
            res = max(res, len(my_hash_set))
        return res



        