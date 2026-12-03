class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # given a list of ints, arr
        # replace every element in the array with the greatest element among all elements to its right
        
        # nums will have atleast 1 element
        cMax = arr[-1]
        swap = len(arr)-1

        for i in reversed(range(len(arr))):
            cVal = arr[i]
            arr[i] = cMax

            if cVal >= cMax:
                cMax = cVal
                arr[swap] = -1

        return arr
