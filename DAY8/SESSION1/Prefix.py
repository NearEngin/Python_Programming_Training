nums=[1,2,3,4]
prefix=[1]*len(nums)
for i in range(1,len(nums)):
    prefix[i]=nums[i-1]*prefix[i-1]
print(prefix)
suffix=[1]*len(nums)
for i in range(len(nums)-2,-1,-1):
    suffix[i]=suffix[i+1]*nums[i+1]
print(suffix)
    