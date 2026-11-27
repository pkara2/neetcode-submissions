class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        newdict = {}
        for i,n in enumerate(nums):
            diff = target - n
            if diff in newdict :
                return [newdict[diff], i]
            newdict[n] = i
        return