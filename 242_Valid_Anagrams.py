class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # TC : O(nlog(n)) , SC : O(n)
        # first_sort_string="".join(sorted(s))
        # second_sort_string="".join(sorted(t))

        # if (first_sort_string == second_sort_string ) :
        #     return True 
        # else:
        #      return False 
        
    # TC : O(n) , SC:O(1)
        if(len(s) != len(t)):
            return False 
    

        count = {}

        for char in s:
            count[char] = count.get(char, 0) + 1

        for char in t:
            if char not in count:
                return False

            count[char] -= 1

        return True