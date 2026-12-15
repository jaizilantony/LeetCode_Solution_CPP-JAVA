
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:

        used = [False] * len(nums)
        res = []
        temp = []

        def back_track():

            if len(temp) == len(nums):
                res.append(temp.copy())
                return

            for i in range(len(nums)):


                if used[i]:
                    continue


                used[i] = True
                temp.append(nums[i])

                back_track()

                temp.pop()
                used[i] = False

        back_track()
        return res
