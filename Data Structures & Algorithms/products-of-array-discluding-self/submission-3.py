class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        pref = [1] * n
        pos = [1] * n
        res = [1] * n

        for i in range(1, n):
            pref[i] = pref[i - 1] * nums[i - 1]

        for i in range(n - 2, -1, -1):
            pos[i] = pos[i + 1] * nums[i + 1]

        for i in range(n):
            res[i] = pref[i] * pos[i]

        return res
