class Solution:
	def threeSum(self, nums: list[int]) -> list[list[int]]:
		seen = set()

		    nums.sort()
    
		    for i, v in enumerate(nums):
			j = i + 1
			k = len(nums) - 1
			
			while j < k:
			    sum = nums[i] + nums[j] + nums[k]
			    if sum == 0:
				# if not set.contains(nums[i], nums[j], nums[k]):
				seen.add((nums[i], nums[j], nums[k]))
				j += 1
				k -= 1
			    elif sum > 0:
				k -= 1
			    else:
				j += 1
		    return list(seen)
		    # return list(map(lambda x: list(x), out))
