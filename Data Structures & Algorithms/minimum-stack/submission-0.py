class MinStack:


    def __init__(self):
        self.min_val = float('inf')
        self.min_val_stack = [float('inf')]
        self.stack = []

    def push(self, val):
        """
        :type val: int
        :rtype: None
        """
        self.stack.append(val)
        if val <= self.min_val:
            self.min_val = val
            self.min_val_stack.append(val)
            #self.min_idx = len(self.stack) - 1

    def pop(self):
        """
        :rtype: None
        """
        last_element = len(self.stack) - 1
        if self.stack[-1] == self.min_val:
            self.min_val_stack.pop()
            self.min_val = self.min_val_stack[-1]
        self.stack.pop()

    def top(self):
        """
        :rtype: int
        """
        last_element = len(self.stack) - 1
        return self.stack[last_element]

    def getMin(self):
        """
        :rtype: int
        """
        return self.min_val