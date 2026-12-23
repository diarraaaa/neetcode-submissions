class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mydict={}
        for index,value in enumerate(nums):
            rest=target-value
            if rest in mydict:
                return[mydict[rest],index]
            else:
                mydict[value]=index