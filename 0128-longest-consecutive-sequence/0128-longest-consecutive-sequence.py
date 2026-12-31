class Solution(object):
    def longestConsecutive(self, nums):
        count=set(nums)
        maxLength=0
        for num in count:
            if num-1 not in count:
                curr=num
                length=1
                while curr+1 in count:
                    curr+=1
                    length+=1
                maxLength=max(maxLength,length)
        return maxLength


        