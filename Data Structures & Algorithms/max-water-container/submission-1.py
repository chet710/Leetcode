class Solution:
    def maxArea(self, heights: List[int]) -> int:
        print("Heights -> ",heights)

        # out_area = []
        # for h in range(len(heights)):
        #     length_of_rectangle = (len(heights)-h)-1

        #     if heights[h]<heights[len(heights)-1]:
        #         breadth_of_rectangle = heights[h]
        #     elif heights[h]>heights[len(heights)-1]:
        #         breadth_of_rectangle = heights[len(heights)-1]
        #     elif heights[h] == heights[len(heights)-1]:
        #         breadth_of_rectangle = heights[h]

        #     area = length_of_rectangle * breadth_of_rectangle
        #     out_area.append(area)

        # print("Output Array -> ",out_area)
        # print("max area -> ",max(out_area))

        # return max(out_area)
        j = 0
        k = len(heights)-1
        max_area = 0
        out_area = []
        while j < k:
            width = k - j
            length = min(heights[j],heights[k])
            area = length * width

            if heights[j] < heights[k]:
                j = j+1 
            else:
                k = k-1

            max_area = max(max_area,area)
            out_area.append(area)

        print("max_area - > ",max_area)
        print("Out_array -> ",max(out_area))
        return max(out_area) 