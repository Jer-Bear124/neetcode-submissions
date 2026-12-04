class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        number_stack = []
        result = 0

        for token in tokens:
            if token in "+-*/":
                t_1 = number_stack.pop()
                t_2 = number_stack.pop()
                if token == "+":
                    result = t_1 + t_2
                elif token == "-":
                    result = t_2 - t_1 
                elif token == "*":
                    result = t_1 * t_2
                elif token == "/":
                    sign = 1 if t_1*t_2 >= 0 else -1
                    result = sign * (abs(t_2) // abs(t_1))                  
                number_stack.append(result)
            else:
                number_stack.append(int(token))
        
        return number_stack[0]