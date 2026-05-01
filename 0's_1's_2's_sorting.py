class Solution:
    def sorting(self,arr:list[int]):
        l=i=0
        h=len(arr)-1
        while i<=h:
            if arr[i]==0:
                arr[i],arr[l]=arr[l],arr[i]
                i+=1
                l+=1
            elif arr[i]==1:
                i+=1
            else:
                arr[i],arr[h]=arr[h],arr[i]
                h-=1
        return arr

sol=Solution()
print(sol.sorting([1,1,0,1,0,2,0,2,2,0,0,2,1,2,1,2]))