class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        leading_time = 0

        sorted_cars = sorted(zip(position, speed), reverse=True)
        

        for position, speed in sorted_cars:
            time = (target - position) / speed

            if time > leading_time:
                fleets += 1
                leading_time = time
        

        return fleets

