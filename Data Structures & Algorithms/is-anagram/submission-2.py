class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # print(s)
        # print(t)
        # sorted_text = ''.join(sorted(s))
        # sorted_text2 = ''.join(sorted(t))
        # # xyz = sorted(s)
        # # abc = '='.join(xyz)
        # # print(xyz)
        # # print(abc)
        # if sorted_text==sorted_text2:
        #     return True
        # else:
        #     return False

        print("s string --> ",s)
        print("t string --> ",t)

        s = "".join(sorted(s))
        t = "".join(sorted(t))
        print("s --> ",s)
        print("t --> ",t)

        if s == t:
            return True

        return False