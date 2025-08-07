class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return seen[diff], i
            seen[num] = i


sol=Solution()
n1=[2,7,11,15]
t1=9
n2=[3,2,4]
t2=6
n3=[3,3]
t3=6
print(sol.twoSum(n1,t1))
print(sol.twoSum(n2,t2))
print(sol.twoSum(n3,t3))


        