class MinStack(object):

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, value):
        """
        :type value: int
        :rtype: None
        """

        self.stack.append(value)
        if not self.minStack:   # stack is empty
            self.minStack.append(value)
        else:
            if value < self.minStack[-1]:
                self.minStack.append(value)
            else:
                self.minStack.append(self.minStack[-1])

    def pop(self):
        """
        :rtype: None
        """
        self.stack.pop()
        self.minStack.pop()
        
    def top(self):
        """
        :rtype: int
        """
        top = self.stack[-1]
        return top

    def getMin(self):
        """
        :rtype: int
        """
        minVal = self.minStack[-1]
        return minVal
