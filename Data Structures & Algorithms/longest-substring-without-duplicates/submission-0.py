class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen_s = set()
        left = 0
        max_len = 0

        for right, letter in enumerate(s):
            while letter in seen_s:
                seen_s.remove(s[left])
                left += 1
            seen_s.add(letter)
            max_len = max(max_len, right - left + 1)
        return max_len


