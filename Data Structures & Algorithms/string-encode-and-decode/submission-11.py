class Solution:

    def encode(self, strs: List[str]) -> str:
        
        encodedStr = ""
        for word in strs:
            encodedStr += str(len(word))
            encodedStr += "#"
            encodedStr += word
        return encodedStr

    def decode(self, s: str) -> List[str]:
        decoded = []

        i = 0
        while i < len(s):

            j = s.find('#', i)
            length = int(s[i:j])         

            word = s[j + 1: j + 1 + length]
            
            i = j + 1 + length

            decoded.append(word)
        
        return decoded