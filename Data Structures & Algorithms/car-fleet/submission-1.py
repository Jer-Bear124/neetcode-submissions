class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        paired = [(p, s) for p, s in zip(position, speed)]
        paired.sort(reverse=True)
        stack = []

        for position, speed in paired:
            time_to_target = (target - position) / speed
            stack.append(time_to_target)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop() # pop the value on the stack since it merges in with the previous car fleet

        return len(stack)        