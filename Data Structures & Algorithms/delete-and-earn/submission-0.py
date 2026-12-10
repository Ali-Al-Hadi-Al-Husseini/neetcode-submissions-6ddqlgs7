class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        nums.sort()
        new_nums = []

        i =0 
        while i < len(nums):
            curr_num = nums[i]
            start = i 
            while i < len(nums) and curr_num == nums[i]:
                i += 1
            new_nums.append((curr_num, i - start))


        memo = {}

        def helper(i):
            if i >= len(new_nums):
                return 0 
            if i in memo:
                return memo[i]

            skip = helper(i+1)
            choose = new_nums[i][0] * new_nums[i][1] 
            if i +1 < len(new_nums) and new_nums[i][0]+1 == new_nums[i+1][0]:
                choose += helper(i+2)
            else:
                choose += helper(i+1)

            memo[i] =max(skip,choose)
            return memo[i]

        return helper(0)
            
            