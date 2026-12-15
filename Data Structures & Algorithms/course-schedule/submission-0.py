class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # returning False if there is a loop, class 0 requires class 1 and class 1 requires
        # class 0
        # index is the course, values are the classes the current course
        # is a prereq for
        graph = [[] for _ in range(numCourses)]
        # How many direct 
        # prereqs (degrees in) are needed for that course, index is the course
        # value is the num of prereqs
        in_degree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            in_degree[course] += 1

        taken_courses = 0
        queue = deque()
        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)

        while queue:
            cur_course = queue.popleft()
            taken_courses += 1
            for next_course in graph[cur_course]:
                # decrement since we have taken one of its prereqs
                in_degree[next_course] -= 1
                # if all prereqs have been taken, append it for processing
                # so it can be taken
                if in_degree[next_course] == 0:
                    queue.append(next_course)

        return taken_courses == numCourses