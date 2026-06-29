class Solution:
    def majorityElement(nums):
        count=0
        candidate = None
        
        for num in nums:
            if count == 0:
                candidate = num
            if num == candidate:
                count+=1
            else:
                count-=1
        return candidate
List=eval(input("Enter List in square brackets:"))
soln = Solution.majorityElement(List)
print(soln)