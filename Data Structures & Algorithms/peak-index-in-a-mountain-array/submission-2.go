func peakIndexInMountainArray(arr []int) int {
	left := 0 
	right := len(arr) -1 
	// [1,2,3,4,3,2,2,1,1]
	for left <= right{
		mid := (left +right) / 2 

		if arr[mid] > arr[mid -1] && arr[mid] > arr[mid +1]{
			return mid
		}
		if arr[mid] >= arr[left] && arr[mid] >= arr[right]{
			if arr[mid -1] > arr[mid]{
				right =  mid 

			}else{
				left = mid +1 
			}
		}else{
			if arr[left] > arr[mid]{
				right = mid  

			}else{
				left = mid +1 
			}
		}

	}
	return right
}
