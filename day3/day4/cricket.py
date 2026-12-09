class Solution(object):
    def canJump(self, nums):
        n = len(nums)
        maxreach = 0

        for i in range(n):

            if i > maxreach:
                return False

            if nums[i] + i > maxreach:
                maxreach = nums[i] + i

            if maxreach >= n-1:
                return True

        return True
nums=[0,2,0,0]
obj=Solution()
print(obj.canJump(nums))