class Solution:
    def isValid(self, s: str) -> bool:
        # print(s[0])
        stack = []

        mapping = {')': '(', '}': '{', ']': '['}

        if ')' in mapping:
            print("halelujah")
        for ch in s:
            if ch not in mapping:
                stack.append(ch)
            else:
                if stack:
                    top = stack.pop()
                    if mapping[ch] != top:
                        return False
                else:
                    # closing bracket with no opening
                    return False
        return not stack