class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        print(strs)
        l ={}
        for i in strs:
            st = ''.join(sorted(i))
            print("st --> ",st)
            print("i --> ",i)
            if st not in l: l[st] = []
            l[st].append(i)

        print(list(l.values()))
        return (list(l.values()))