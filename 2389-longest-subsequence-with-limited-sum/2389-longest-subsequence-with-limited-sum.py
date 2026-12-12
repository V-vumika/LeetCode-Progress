from typing import List


class Solution:

  def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
    nums.sort()
    ans = []

    for q in queries:
      current_sum = 0
      count = 0

      for num in nums:
        if current_sum + num <= q:
          current_sum += num
          count += 1
        else:
          break

      ans.append(count)

    return ans