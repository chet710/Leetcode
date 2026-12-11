class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # print(strs)
        # l ={}
        # for i in strs:
        #     st = ''.join(sorted(i))
        #     print("st --> ",st)
        #     print("i --> ",i)
        #     if st not in l: l[st] = []
        #     l[st].append(i)

        # print(list(l.values()))
        # return (list(l.values()))

        # print(strs)
        # l = {}

        # for i in strs:
        #     st = "".join(sorted(strs))
        #     print("st --> ", st)
        #     print("i --> ",i)

        #     if st not in l:
        #         l[st] = []
        #     l[st].append(i)

        #     print(list(l.values()))
        # return [[""]]

        print(strs)

        a = "pots"
        b = "tops"

        c = sorted(a)
        # d = sorted(b)

        # new_str = sorted(strs)

        print("c --> ",c)
        print("d --> ",b)
        # print("new_str --> ",new_str)
        # if c == b:
        #     print("True")
        l = {}
        for i in strs:
            st = "".join(sorted(i))
            print("st --> ",st)
            if st not in l:
                l[st] = []
                print("l --> ", l)
                
            l[st].append(i)
            print("l --> ", l)


        print(l)


        d = {
            'name' : "chetan",
            "class" : "ten",
            "job" : ["oracle"]
        }

        d["job"].append("red hat")
        print(d.values())
        return list(l.values())