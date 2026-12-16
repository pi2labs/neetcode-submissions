class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        s_set = set()

        left = 0
        total_len = 0

        for right, i in enumerate(s):
            
            total_len = max(len(s_set), total_len)

            while left < right:
                if i not in s_set:
                    break
                
                s_set.remove(s[left])
                left += 1
            
            s_set.add(i)
        
        total_len = max(len(s_set), total_len)

        return total_len