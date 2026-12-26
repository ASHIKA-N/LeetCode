class Solution:
    def merge(self,arr,l,m,r):
        l_arr=arr[l:m+1]
        r_arr=arr[m+1:r+1]
        i,j,k=0,0,l
        while i<len(l_arr) and j<len(r_arr):
            if l_arr[i]<r_arr[j]:
                arr[k]=l_arr[i]
                i+=1
            else:
                arr[k]=r_arr[j]
                j+=1
            k+=1
        while i<len(l_arr):
            arr[k]=l_arr[i]
            i+=1
            k+=1
        while j<len(r_arr):
            arr[k]=r_arr[j]
            j+=1
            k+=1
        return arr
            
            
    def mergeSort(self, arr, l, r):
        if l<r:
            mid=(l+r)//2
            self.mergeSort(arr,l,mid)
            self.mergeSort(arr,mid+1,r)
            self.merge(arr,l,mid,r)
        return arr
#Time Complexity: O(n log n) Space Complexity: O(n)
#a divide-and-conquer sorting algorithm that splits a list in half until each piece has one element, then merges the sorted pieces back together in O(n log n) time