class Solution:
    def maxArea(self, heights: List[int]) -> int:
        print("Heights -> ",heights)
        max_area = 0
        i = 0
        j = len(heights)-1

        min_height = min(heights)
        max_height = max(heights)

        min_area = min_height * max_height

        while i < j:
            width = j - i 
            area = min(heights[i],heights[j]) * width
            max_area = max(max_area, area)
                                 
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1



        print("max_area : ",max_area)
        return max_area