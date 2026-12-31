class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        # [1,2,3,4,3,2,1,1,0]
        # [3,5,3,2,0]
        left ,right = 0 ,len(arr)- 1 

        while left <= right:
            mid = (left + right ) // 2 

            if arr[mid]  > arr[mid-1]  and arr[mid] >  arr[mid+1] :
                return mid

            if arr[mid] >= arr[left] and arr[mid] >= arr[right]:
                if arr[mid] > arr[mid -1]:
                    left = mid +1
                else:
                    right = mid -1 

            else :
                if arr[left] > arr[mid]:
                    right =  mid -1

                else:
                    left = mid +1

        return right
