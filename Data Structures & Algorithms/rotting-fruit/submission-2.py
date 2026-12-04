class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # iterate over entire grid, create two sets, rotting fruit and fresh fruit
        # iterate over the rotting fruit set, if empty return -1
        # each iteration over the rotting fruit set is +1 minute,
            # for each rotting fruit, we check all its neighbors (up, down, left, right)
            # if within bounds and is in the fresh fruit set
                # if true, then we make the fresh fruit rotten, add to the set
            # Once all neighbors of the cur rotting fruit are checked, remove from set
            # repeat this iteration until there is no more rotting fruit in the set.

        rotting_fruits = deque()
        fresh_fruits = set()
        mins_to_rot = 0
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == 2:
                    rotting_fruits.append((y, x, mins_to_rot))
                elif grid[y][x] == 1:
                    fresh_fruits.add((y, x))

        while rotting_fruits:
            rot_y, rot_x, cur_min = rotting_fruits.popleft()
            neighbors = [(rot_y + 1, rot_x), (rot_y - 1, rot_x), (rot_y, rot_x + 1), (rot_y, rot_x - 1)]
            for nei_y, nei_x in neighbors:
                if nei_y >= 0 and nei_x >= 0 and nei_y < len(grid) and nei_x < len(grid[0]) and (nei_y, nei_x) in fresh_fruits:
                    rotting_fruits.append((nei_y, nei_x, cur_min + 1))
                    fresh_fruits.remove((nei_y, nei_x))
                    mins_to_rot = max(mins_to_rot, cur_min + 1)

        if fresh_fruits:
            return -1
        
        return mins_to_rot
        #[1,1,0],
        #[0,1,1],
        #[0,1,2]

        # fresh_fruits = [   ]
        # rot_fruits = [(0,0,4),]
        # mins_to_rot = 4
