class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        hash_map={}
        for i in range(n):
            first=nums[i]
            second=target-first
            if second in hash_map:
                return [hash_map[second],i]
            hash_map[first]=i

        