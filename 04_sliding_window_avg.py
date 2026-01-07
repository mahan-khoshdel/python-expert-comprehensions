# Expert-level Python Comprehension Examples

# 4. Sliding Window Averages
nums = [1, 4, 7, 2, 9, 3]
window_avg = [sum(nums[i:i+3]) / 3 for i in range(len(nums) - 2)]