class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        n=len(nums)
        res=[]*(2*n)
        res=nums+nums
        return res


