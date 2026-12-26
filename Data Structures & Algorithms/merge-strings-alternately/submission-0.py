class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        print("word 1 : ",word1)
        print("word 2 : ",word2)

        # new  = word1[0] + word2[0]
        # print("new : ",new)
        a = 0
        b = len(word1)-1

        x = 0
        y = len(word2)-1
        merged = ""
        while a <= b or x <= y:
            print("a : ",a)
            print("x : ",x)
            merged = merged + (word1[a] + word2[x])
            if a == b or x == y:
                break
            
            
            # if b == a:
            #     x += 1
            # if x == y:
            #     a += 1
            a += 1
            x += 1

        print("merged : ",merged)

        if len(word2) > len(word1):
            inp = len(word1)
            last = len(word2)-1

            while inp <= last:
                merged = merged + word2[inp]
                inp += 1

        if len(word2) < len(word1):
            inp = len(word2)
            last = len(word1)-1

            while inp <= last:
                merged = merged + word1[inp]
                inp += 1

            


            

        print("merged : ",merged)

        return merged
        