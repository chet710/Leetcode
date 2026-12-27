class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        print("nums1 : ",nums1[m:])
        print("nums2 : ",nums2)
        print("m : ",m)
        print("n : ",n)
        nums1[m:] = nums2
        print("nums1 : ",nums1)
        nums1.sort()
        print("nums1 : ",nums1)

        return nums1

        