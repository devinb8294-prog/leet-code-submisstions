class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        split1 = s1.split()
        split2 = s2.split()

        hash = {}

        for i in split1:
            if i not in hash:
                hash[i] = 1
            else:
                hash[i] += 1

        for i in split2:
            if i not in hash:
                hash[i] = 1
            else:
                hash[i] += 1
        
        unique = []
        #If something only appears once, add it to answer
        for i in hash:
            if hash[i] == 1:
                unique.append(i)
        
        return unique