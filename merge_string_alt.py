class Solution(object):
    def mergeAlternately(self, word1, word2):
        i,j=0,0
        word3=''
        while i < len(word1) and j < len(word2):
            word3 += word1[i] + word2[j]
            i += 1
            j += 1
        word3 += word1[i:] + word2[j:]
        return word3
sol=Solution()
w1='abc'
w2='pqr'
w3='ab'
w4='pqrs'
w5='abcd'
w6='pq'
print(sol.mergeAlternately(w1,w2))
print(sol.mergeAlternately(w3,w4))
print(sol.mergeAlternately(w5,w6))