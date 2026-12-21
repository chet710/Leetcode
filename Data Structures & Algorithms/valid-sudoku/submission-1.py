class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # #validate rows 
        # # for i in range(9):
        # #     s=set()
        # #     for j in range(9):
        # #         item = board[i][j]
        # #         if item in s:
        # #             return False
        # #         elif item != '.':
        # #             s.add(item)

        # # #validate columns 
        # # for i in range(9):
        # #     s=set()
        # #     for j in range(9):
        # #         # print(board[j][i])
        # #         item = board[j][i]
        # #         if item in s:
        # #             return False
        # #         if item != '.':
        # #             s.add(item)


        # # #validate boxes
        # # starts = [(0,0), (0,3) , (0,6),
        # # (3,0), (3,3), (3,6),
        # # (6,0), (6,3), (6,6)
        # # ]


        # # for i,j in starts:
        # #     print("i-->",i)
        # #     print("j-->",j)
        # #     s = set()
        # #     for row in range(i,i+3):
        # #         for col in range(j, j+3):
        # #             item = board[row][col]
        # #             if item in s:
        # #                 return False
        # #             if item != '.':
        # #                 s.add(item)

        # # return True

        # print("board --> ",board[0])

        # for i in range(9):
        #     s = set()
        #     for j in range(9):
        #         item = board[i][j]
        #         # print("item --> ",item)
        #         if item in s:
        #             return False
        #         elif item != '.':
        #             s.add(item)
        #     # print(s)

        # for i in range(9):
        #     s = set()
        #     for j in range(9):
        #         item = board[j][i]
        #         print("item --> ",item)
        #         if item in s:
        #             return False
        #         elif item != '.':
        #             s.add(item)
        #     print(s)

        # # starts = [(0,0), (0,3) , (0,6),
        # # (3,0), (3,3), (3,6),
        # # (6,0), (6,3), (6,6)
        # # ]

        # return True
























        print("board : ",board)
        
        for i in range(len(board)):
            print("i --> ", i)
            result = set()
            for j in range(len(board)):
                if board[i][j] == ".":
                    continue
                if board[i][j] in result:
                    return False
                result.add(board[i][j])

        for i in range(len(board)):
            print("i --> ", i)
            result = set()
            for j in range(len(board)):
                if board[j][i] == ".":
                    continue
                if board[j][i] in result:
                    return False
                result.add(board[j][i])

        start = [(0,0) , (0,3) , (0,6), (3,0), (3,3), (3,6),
        (6,0), (6,3), (6,6)        
        ]

        for i in start:
            print("i : ",i)
            result = set()
            for j in range(i[0],i[0]+3,1):
                print("j : ",j)
                for k in range(i[1],i[1]+3,1):
                    print("k : ",k)
                    if board[j][k] == ".":
                        continue
                    if board[j][k] in result:
                        return False
                    result.add(board[j][k])


        print("result : ",result)
        return True



















