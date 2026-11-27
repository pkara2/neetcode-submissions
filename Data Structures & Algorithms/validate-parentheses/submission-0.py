class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        new_dict = {')': '(', '}': '{', ']':'['}
        for ch in s:
            if ch in new_dict:
                if stack and stack[-1] == new_dict[ch]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(ch)

        return True if not stack else False

     


        