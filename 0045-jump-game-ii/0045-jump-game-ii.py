class Solution:
    def jump(self, nums: list[int]) -> int:
        
        max_range:int = 0
        jumps:int = 0
        curr_reach:int = 0
        for i in range(len(nums)-1):
            max_range = max(max_range,i+nums[i])

            if i==curr_reach:
                jumps+=1
                curr_reach = max_range

            if curr_reach >= len(nums) - 1:
                break
        return jumps


