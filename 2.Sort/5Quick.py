class Solution:
    def quickSort(self, arr, low, high):
        # code here
        if low<high:
            p=self.partition(arr,low,high)
            self.quickSort(arr,low,p-1)
            self.quickSort(arr,p+1,high)
            

    def partition(self, arr, low, high):
        # code here
        pivot=arr[high]
        i=low-1
        for j in range(low,high):
            if arr[j]<=pivot:
                i+=1
                arr[i],arr[j]=arr[j],arr[i]
        arr[i+1],arr[high]=arr[high],arr[i+1]
        return i+1
#TC->𝑂(𝑛log𝑛) SC->O(logn)
# a fast, divide-and-conquer sorting algorithm that works by picking a "pivot" element and partitioning the rest of the array into two sub-arrays based on whether elements are smaller or larger than the pivot.
