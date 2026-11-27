import math 
class Solution:
    def search(self, nums: List[int], target: int) -> int: 
        start = 0
        end = len(nums) - 1
     

        while  start <= end:
            middle = (start + end)//2
            if target == nums[middle]:
                return middle
            elif target > nums[middle]:
                start = middle + 1
            else :
                end = middle - 1
            
            middle = math.floor((start + end)/2)


        return -1

        
        



        return -1
        