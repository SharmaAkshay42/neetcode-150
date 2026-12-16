# LC - 20


def isValid(s: str) -> bool:
    map = {"}": "{", "]": "[", ")": "("}
    stack = []
    for c in s:
        if c in map.values():
            stack.insert(0, c)
        elif c in map:
            if len(stack) > 0 and stack[0] == map[c]:
                stack.pop(0)
            else:
                return False

    return not stack


if __name__ == "__main__":
    s1 = "()"
    s2 = "()[]{}"
    s3 = "(]"
    s4 = "([)]"
    s5 = "[(])"
    s6 = "]"
    s7 = "]]"
    # print(isValid(s1))
    # print(isValid(s2))
    # print(isValid(s3))
    # print(isValid(s4))
    # print(isValid(s5))
    print(isValid(s6))
    print(isValid(s7))
