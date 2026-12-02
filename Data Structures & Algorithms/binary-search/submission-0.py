class Solution:
    def search(self, nums: List[int], target: int) -> int:
        for number in range(len(nums)):
            if nums[number] == target:
                return number
        return -1

        