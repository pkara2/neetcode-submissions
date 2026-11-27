import math 
class Solution:
    def search(self, nums: List[int], target: int) -> int: 
        start = 0
        end = len(nums) - 1
        middle = math.floor((start+end)/2)

        while not(nums[middle] == target) and start <= end:
            if target > nums[middle]:
                start = middle + 1
            else :
                end = middle - 1
            
            middle = math.floor((start + end)/2)

        if nums[middle] == target:
            return middle
        else:
            return -1

        
        



        return -1
        