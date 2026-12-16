nums = [11, 2, 5, 7, 3] #O(n²)
def two_num_sum(nums, target):
  for i in range(len(nums)-1):
    for j in range(i+1, len(nums)):
      current_sum = nums[i]+nums[j]
      if current_sum == target:
        return [i, j]

target_sum_indices = two_num_sum(nums, 7)
print(target_sum_indices)

def merge_sort(arr, start, end): #O(n log n)
  if start < end:
    mid = (start+end)//2
    left = merge_sort(arr, start, mid)
    right = merge_sort(arr, mid+1, end)
    merge(arr, start, mid, end)

def merge(arr, start, mid, end):
  i = start
  j = mid+1
  temp = []

  while i <= mid and j <= end:
    if arr[i][1] <= arr[j][1]:
      temp.append(arr[i])
      i+=1
    else:
      temp.append(arr[j])
      j+=1

  while i <= mid:
    temp.append(arr[i])
    i+=1

  while j <= end:
    temp.append(arr[j])
    j+=1

  for i in range(len(temp)):
    arr[start+i] = temp[i]

def two_sum(arr, target):
  sorted_arr = [(idx, num) for idx, num in enumerate(arr)]
  merge_sort(sorted_arr, 0, len(arr)-1)
  start = 0
  end = len(arr)-1
  while start < end:
    current_sum = sorted_arr[start][1] + sorted_arr[end][1]
    if current_sum == target:
      return [sorted_arr[start][0], sorted_arr[end][0]]
    elif current_sum < target:
      start+=1
    else:
      end-=1
  return None

result = two_sum(nums, 18)
print(result)

