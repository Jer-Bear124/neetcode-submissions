class Solution:
    def isPalindrome(self, s: str) -> bool:
        pointer_one = 0
        pointer_two = len(s) - 1
        lowercase_s = s.lower()

        while pointer_one <= pointer_two:
            if not lowercase_s[pointer_one].isalnum():
                pointer_one += 1
            elif not lowercase_s[pointer_two].isalnum():
                pointer_two -= 1
            elif lowercase_s[pointer_one] != lowercase_s[pointer_two]:
                return False
            else:
                pointer_one += 1
                pointer_two -= 1
        return True