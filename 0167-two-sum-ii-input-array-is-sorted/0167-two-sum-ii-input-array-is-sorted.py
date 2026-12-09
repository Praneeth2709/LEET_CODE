class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1
        while left < right:
            c_s = numbers[left] + numbers[right]
            if c_s == target:
                return [left + 1, right + 1]
            if c_s < target:
                left += 1
            else:
                right -= 1
        return []
        