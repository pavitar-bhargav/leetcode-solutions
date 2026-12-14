class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counts = {}
        for task in tasks:
            if task in counts:
                counts[task] += 1
            else:
                counts[task] = 1
        
        max_count = 0
        for count in counts.values():
            if count > max_count:
                max_count = count

        max_tasks = 0
        for count in counts.values():
            if count == max_count:
                max_tasks += 1

        full_blocks = max_count - 1
        block_len = n + 1
        min_len = (full_blocks * block_len) + max_tasks

        total = len(tasks)
        if total > min_len:
            return total
        else:
            return min_len
