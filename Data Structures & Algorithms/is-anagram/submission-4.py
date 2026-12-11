class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        print("Counter s -->",Counter(s))
        print("Counter t -->",Counter(t))
        return Counter(s) == Counter(t)