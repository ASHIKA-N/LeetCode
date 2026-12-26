class Solution:
    def bubbleSort(self,arr):
        # code here
        for i in range(len(arr)-1):
            for j in range(len(arr)-i-1):
                if arr[j]>arr[j+1]:
                    arr[j],arr[j+1]=arr[j+1],arr[j]
        return arr
#Time Complexity: O(n^2) Space Complexity: O(n+1)->O(1)
#Repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong orde