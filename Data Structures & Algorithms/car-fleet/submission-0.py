class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        pos_speed = sorted(zip(position, speed))
        stack = []

        for i in range(len(pos_speed) - 1, -1, -1):
            curr_pos = pos_speed[i][0]
            curr_speed = pos_speed[i][1]
            arrival_time = (target - curr_pos) / float(curr_speed)

            if not stack or arrival_time > stack[-1]:
                stack.append(arrival_time)
                prev_arr_time = arrival_time

        return len(stack)
