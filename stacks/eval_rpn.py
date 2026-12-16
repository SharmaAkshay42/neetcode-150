# LC - 150

from typing import List


def evalRPN(tokens: List[str]) -> int:
    ops = ["+", "-", "/", "*"]
    stack = []

    for t in tokens:
        if t in ops:
            op1 = int(stack.pop())
            op2 = int(stack.pop())
            res = ""

            match t:
                case "+":
                    res = int(op2 + op1)
                case "-":
                    res = int(op2 - op1)
                case "*":
                    res = int(op2 * op1)
                case "/":
                    res = int(op2 / op1)

            stack.append(res)
        else:
            stack.append(t)

    return int(stack.pop())


if __name__ == "__main__":
    t1 = ["2", "1", "+", "3", "*"]
    t2 = ["4", "13", "5", "/", "+"]
    t3 = ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]

    print(evalRPN(t1) == 9)
    print(evalRPN(t2) == 6)
    print(evalRPN(t3) == 22)
