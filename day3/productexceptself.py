class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
    n=len(nums)
    pre=[0]*n
    suf=[0]*n

    pre[0]=1
    for i in range(1,n):