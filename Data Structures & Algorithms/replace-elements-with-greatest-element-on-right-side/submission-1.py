class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        maxright = -1
        if n < 0:
            return 0
        if n == 1:
            arr[0] = maxright
        
        for i in range(n - 1, -1, -1):
            curr = arr[i]
            arr[i] = maxright
            maxright = max(arr[i], curr)
        return arr        