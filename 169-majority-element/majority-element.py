class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        dict={}
        
        for num in nums:
            if num  in dict:
                dict[num] +=1
            else:
                dict[num]=1
        
        for key,values in dict.items():
            if values>len(nums)//2:
                return key