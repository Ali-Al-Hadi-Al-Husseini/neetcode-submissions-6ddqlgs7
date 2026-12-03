class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        isvowel = [0] * (len(words) + 1 )
        vowels = ['a', 'e', 'i', 'o', 'u']

        for i in range(1,len(isvowel)):
            word = words[i -1 ]
            if word[0] in vowels and word[-1] in vowels:
                isvowel[i] += 1 
            isvowel[i] += isvowel[i-1]

        result = []
        for start,end in queries:
            curr_count = isvowel[end+1] - isvowel[start]
            result.append(curr_count)
        return result
