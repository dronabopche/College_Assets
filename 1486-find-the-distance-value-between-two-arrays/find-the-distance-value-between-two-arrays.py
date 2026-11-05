class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        len1 = len(arr1)
        len2 = len(arr2)
        count = 0

        for i in range(len1):
            has_distance_value = True 
            for j in range(len2):
                if abs(arr1[i] - arr2[j]) <= d:
                    has_distance_value = False
                    break 
            if has_distance_value:
                count += 1

        return count