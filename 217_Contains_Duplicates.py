class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # Brute Force : TM(O(n^2)),SC: (O(n))
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if (nums[i] == nums[j]):
        #             return True 
        # return False 
    
        # Sort Technique: TC(O(nlogn)),SC: O(1)
        # nums.sort()

        # for i in range(len(nums)-1):
        #     if nums[i] == nums[i+1] :
        #         return True
        # return False 

        # Hashset : TC:O(n), SC: O(n)
        hashset=set()

        for i in nums:
            if i in hashset:
                return True 
            hashset.add(i)
        return False

    
                
        