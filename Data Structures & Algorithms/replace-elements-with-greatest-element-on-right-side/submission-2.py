class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        leftMax = [-1]*len(arr)
        maxSum = -1
        for i in range(len(arr)-1,-1,-1):
            leftMax[i] = maxSum
            maxSum = max(maxSum, arr[i])
        return leftMax
