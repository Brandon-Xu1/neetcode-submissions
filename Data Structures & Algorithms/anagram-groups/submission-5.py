class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = {}
        
        for word in strs:
            freq = [0] * 26

            for char in word:
                freq[ord(char) - ord('a')] += 1
            
            key = tuple(freq)

            if key in output:
                output[key].append(word)
            else:
                output[key] = [word]
        
        return list(output.values())
