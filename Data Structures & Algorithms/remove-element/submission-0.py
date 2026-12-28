class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0

        i, j = 0, 1

        while j < len(nums):
            
            if nums[i] != val:
                i += 1
                j += 1
                continue

            if nums[i] == val:
                if nums[j] == val:
                    j += 1
                    continue
                
                nums[i], nums[j]  = nums[j], nums[i]
                i += 1

        for i in nums:
            if i != val:
                k += 1

        return k