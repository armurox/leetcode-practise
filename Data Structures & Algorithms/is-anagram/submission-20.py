class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # If the two strings are not the same length, they cannot be
        # anagrams
        if (size := len(s)) != len(t):
            return False
        # Gather the two counts
        count_s = {}
        count_t = {}
        for i in range(size):
            count_s[s[i]] = 1 + count_s.get(s[i], 0)
            count_t[t[i]] = 1 + count_t.get(t[i], 0)
        for letter in count_s:
            if count_s[letter] != count_t.get(letter, 0):
                return False
        return True