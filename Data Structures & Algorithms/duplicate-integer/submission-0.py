class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict = {}

        for i in nums:
            if (dict.get(i) == None):
                dict.update({i:i})
            else: 
                return True

        return False
    
         