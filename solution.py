"""
Problem:
Valid Parentheses

Difficulty:
Easy

Approach:
Use a stack to keep track of opening brackets.
Whenever a closing bracket is encountered,
check whether it matches the top of the stack.

Time Complexity:
O(n)

Space Complexity:
O(n)
"""


class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        pairs = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for char in s:

            if char in pairs:
                if not stack or stack[-1] != pairs[char]:
                    return False

                stack.pop()

            else:
                stack.append(char)

        return len(stack) == 0


if __name__ == "__main__":
    s = "()[]{}"

    solution = Solution()

    print(solution.isValid(s))
