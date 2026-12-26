class Solution: 
    def selectionSort(self, arr):
        # code here
        for i in range(len(arr)-1):
            min_indx=i
            for j in range(i+1,len(arr)):
                if arr[j]<arr[min_indx]:
                    min_indx=j
            arr[min_indx],arr[i]=arr[i],arr[min_indx]
        return arr
#Time Complexity: O(n^2) Space Complexity: O(n+1)->O(1)
#Repeatedly finds the minimum element from the unsorted part and moves it to the beginning.