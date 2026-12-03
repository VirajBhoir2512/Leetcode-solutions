class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mem={}
        for i,num in enumerate(nums):
            comp=target-num
            if comp in mem:
                return [mem[comp],i]
            mem[num]=i
            