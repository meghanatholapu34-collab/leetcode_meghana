class Solution:
    def numberOfSteps(self, num: int) -> int:

        count = 0

        def solve(num):
            nonlocal count

            if num == 0:
                return

            if num % 2 == 0:
                solve(num // 2)
            else:
                solve(num - 1)

            count += 1

        solve(num)

        return count