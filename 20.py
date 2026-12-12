class Solution:
    def isValid(self, s: str) -> bool:
        para = []

        for ch in s:

            if ch == '(' or ch == '{' or ch == '[':
                para.append(ch)

            else:
                if len(para) == 0:
                    return False

                top = para.pop()

                if ch == ')' and top != '(':
                    return False
                elif ch == '}' and top != '{':
                    return False
                elif ch == ']' and top != '[':
                    return False

        return len(para) == 0
