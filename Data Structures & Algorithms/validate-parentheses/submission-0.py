class Solution:
    def isValid(self, s: str) -> bool:
        parentheses_stack = []
        close_parentheses = ")}]"
        open_parentheses = "[{("
        for character in s:
            if character in open_parentheses:
                parentheses_stack.append(character)
            elif character in close_parentheses:
                if len(parentheses_stack) == 0:
                    return False
                else:
                    if character == ")" and parentheses_stack[-1] == "(":
                        parentheses_stack.pop()
                    elif character == "}" and parentheses_stack[-1] == "{":
                        parentheses_stack.pop()
                    elif character == "]" and parentheses_stack[-1] == "[":
                        parentheses_stack.pop()
                    else:
                        return False
        return len(parentheses_stack) == 0