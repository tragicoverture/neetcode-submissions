class Solution:

    def encode(self, strs: List[str]) -> str:
        # start with the lenght of the word and then a special character to separate
        # then combine
        result = ""
        for word in strs:
            result += f"{len(word)}#{word}"
        print(result)
        return result

    def decode(self, s: str) -> List[str]:
        n = len(s)
        start = 0
        end = 0
        result = []
        while start < n:
            end = start
            while s[end] != '#':
                end += 1
            length = int(s[start:end])
            print(length)
            word = s[end + 1: end + length + 1]
            print(word)
            result.append(word)
            start = end + length + 1
        
        return result



