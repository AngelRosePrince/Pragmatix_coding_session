class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = set()

        for i in range(n):
            for j in range(i+1, n):
                for k in range(j+1, n):
                    if nums[i] + nums[j]+nums[k] == 0:
                        three=tuple(sorted([nums[i], nums[j], nums[k]]))
                        ans.add(three)
        return [list(i) for i in ans]
nums=[-1,0,1,2,-1,4]
obj=Solution()
print(obj.threeSum(nums))