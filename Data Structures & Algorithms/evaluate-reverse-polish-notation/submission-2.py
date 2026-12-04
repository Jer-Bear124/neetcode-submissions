class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        res = 0

        # edge case: 1 value
        if len(tokens) == 1:
            res = int(tokens[0])
            return res

        for token in tokens:
            if token in "+-*/":
                val1 = int(stack.pop()) 
                val2 = int(stack.pop())
                temp_val = 0
                match token:
                    case '+':
                        temp_val = val2 + val1
                    case '-':
                        temp_val = val2 - val1
                    case '*':  
                        temp_val = val2 * val1
                    case '/':
                        temp_val = int(val2 / val1)
                if len(stack) == 0:
                    res = temp_val
                stack.append(temp_val)
            else:
                stack.append(token)
        return res