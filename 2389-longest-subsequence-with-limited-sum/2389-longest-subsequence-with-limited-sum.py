from typing import List


class Solution:

  def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
    nums.sort()
    n = len(nums)

    for i in range(1, n):
      nums[i] += nums[i - 1]

    ans = []
    for q in queries:
      left, right = 0, n
      while left < right:
        mid = (left + right) // 2
        if nums[mid] <= q:
          left = mid + 1
        else:
          right = mid
      ans.append(left)

    return ans