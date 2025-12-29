def prefix_to_post(prefix):
    stack=[]

    for c in reversed(prefix):
        if c.isalnum():
            stack.append(c)
        else:
            op1 = stack.pop()
            op2 = stack.pop()
            stack.append(f"{op1}{op2}{c}")
    return stack[-1]

def main():
    prefix = input()
    print("Post-prefix:" , prefix_to_post(prefix))
main()