class Solution:
    def subset(self,nums:list[int],target:int)->list[list[int]]:
        res=set()
        def backtrack(path:list[int],ind:int,curr_sum:int):# ind is the index of nums
            if ind==len(nums):
                # if shnt in path:
                #     return
                if curr_sum==target:
                    res.add(tuple(path))
                return 
            path.append(nums[ind])
            backtrack(path,ind+1,curr_sum+nums[ind])
            path.pop()
            backtrack(path,ind+1,curr_sum)
        backtrack([],0,0)
        return [list(tup) for tup in res]

sol=Solution()
print(sol.subset([1,2,3,4,5,6,7,6,5,4,3,2,1,2,3,4,5,6,7],9))