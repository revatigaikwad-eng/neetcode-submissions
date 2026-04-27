class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
#first create a dictionary where we store each value of the array in the form of (val:index)
        preValue={}
#now we check if the iterated key-value already exist in the preValue
      
        for i,n in enumerate(nums):
            diff=target-n
            if diff in preValue:
                return [preValue[diff],i]
            preValue[n] = i