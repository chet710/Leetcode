class Solution:
    def trap(self, height: List[int]) -> int:
        # print("height : ",height)

        i = 0
        j = len(height) - 1
        left_max, right_max = height[i], height[j]
        water = 0
        while i < j:
            if left_max < right_max:
                i += 1
                left_max = max(left_max, height[i])
                water = water + left_max - height[i]
            else:
                j -= 1
                right_max = max(right_max, height[j])
                water = water + right_max - height[j]

        return water


