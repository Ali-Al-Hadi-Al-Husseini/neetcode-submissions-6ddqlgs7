class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        isvowel = [[0,False] for _ in words]
        # because of the smal numern it migh faster then hashing
        # using a set
        vowels = ['a', 'e', 'i', 'o', 'u']
        last_vowel_count = 0

        for i,word in enumerate(words):
            if word[0] in vowels and word[-1] in vowels:
                last_vowel_count+=1
                isvowel[i][1] = True
            isvowel[i][0] += last_vowel_count

        result = []
        print(isvowel)
        for start,end in queries:
            curr_count = isvowel[end][0] - isvowel[start][0]
            if isvowel[start][1]:
                curr_count += 1

            result.append(curr_count)
        return result
