class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        count = [0] * 26
        notMatching = 0

        for i in range(len(s1)):
            count[ord(s1[i]) - ord("a")] += 1 
            count[ord(s2[i]) - ord("a")] -= 1 

            if s1[i] != s2[i]:
                notMatching += 1 

        if notMatching != 0 and notMatching != 2 :
            return False
        for c in count :
            if c != 0 :
                return False

        return True 