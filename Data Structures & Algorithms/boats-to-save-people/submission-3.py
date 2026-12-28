class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        # print("people : ",people)
        # print("limit : ",limit)

        people = sorted(people)

        # print("people : ",sorted(people))

        i = 0
        j = len(people)-1
        boats = 0

        while i <= j :
            if people[i] + people[j] <= limit:
                i += 1       # lightest boards
                j -= 1       # heaviest boards
                boats += 1
            else:
                j -= 1       # heaviest boards alone
                boats += 1


        return boats
        