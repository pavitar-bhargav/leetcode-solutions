from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        next_courses = [[] for _ in range(numCourses)]
        prereqs_needed = [0] * numCourses

        for course, prereq in prerequisites:
            next_courses[prereq].append(course)
            prereqs_needed[course] += 1

        ready_courses = deque()
        for course in range(numCourses):
            if prereqs_needed[course] == 0:
                ready_courses.append(course)

        completed_count = 0
        while ready_courses:
            current = ready_courses.popleft()
            completed_count += 1

            for unlocked in next_courses[current]:
                prereqs_needed[unlocked] -= 1
                if prereqs_needed[unlocked] == 0:
                    ready_courses.append(unlocked)

        return completed_count == numCourses