nums = [11, 2, 5, 7, 3]
def two_num_sum(nums, target):
  for i in range(len(nums)-1):
    for j in range(i+1, len(nums)):
      current_sum = nums[i]+nums[j]
      if current_sum == target:
        return [i, j]

target_sum_indices = two_num_sum(nums, 7)
print(target_sum_indices)
