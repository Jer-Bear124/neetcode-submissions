class Solution:
    def decodeString(self, s: str) -> str:

        stack = [] 
        number = ""
        output = ""


        for c in s:
            if c == "]":
                temp_s = ""
                pop_val = stack.pop()
                while pop_val != "[":
                    temp_s = pop_val + temp_s
                    pop_val = stack.pop()
                # now multiple by the number k, since k is guaranteed to be right after the "[" character
                k = stack.pop()
                temp_s = int(k) * temp_s
                # then push this back onto the stack 
                stack.append(temp_s)
            elif c == "[":
                stack.append(number)
                stack.append(c)
                number = ""
                continue
            elif c.isnumeric():
                number += c
            else:
                stack.append(c)

        while stack:
            output = stack.pop() + output

        print(output)
        return output

                                    


            





            