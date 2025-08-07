class Solution(object):
    def gcd(self,a, b):
        while b:
            a, b = b, a % b
        return a

    def gcdOfStrings(self,str1, str2):
        if str1 + str2 != str2 + str1:
            return ""
    
        length_gcd = self.gcd(len(str1), len(str2))
        return str1[:length_gcd]
sol=Solution()    
str1 = "ABCABC"
str2 = "ABC"
str3 = "ABABAB"
str4 = "ABAB"
str5 = "LEET"
str6 = "CODE"
print(sol.gcdOfStrings(str1, str2))
print(sol.gcdOfStrings(str3, str4))
print(sol.gcdOfStrings(str5, str6))
        
        