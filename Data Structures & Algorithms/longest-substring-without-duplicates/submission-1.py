class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        s_set = set()

        total_len = -1
        left = 0

        for right, v in enumerate(s):
            if v not in s_set:
                s_set.add(v)

            else:

                if len(s_set) > total_len:
                    total_len = len(s_set)
                
                
                while left < right:
                    if v not in s_set:
                        break
                    s_set.remove(s[left])
                    left += 1
                    
                    
                s_set.add(v)
                
                
        if len(s_set) > total_len:
            total_len = len(s_set)

        return total_len