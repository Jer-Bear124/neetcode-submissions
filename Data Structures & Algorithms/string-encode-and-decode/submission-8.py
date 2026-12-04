class Solution:

    def encode(self, strs: List[str]) -> str:
        
        string = ""
        while strs:
            string = string + "-" + strs.pop()      
        print(string)
        return string


    def decode(self, s: str) -> List[str]:

        output = []
        split_string = s.split("-")
        split_string.reverse()
        split_string.pop()
    
        return split_string
