class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicates = set()
        for elem in nums:
            if elem in duplicates:
                return True
            duplicates.add(elem)
        return False