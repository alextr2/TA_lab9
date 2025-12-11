stack = []   

def push(stack, value):
    """Включення елемента (push)."""
    stack.append(value)      

def pop(stack):
    """Виключення елемента (pop)."""
    if stack:
        return stack.pop()   
    else:
        print("Стек порожній")
        return None


push(stack, 10)
push(stack, 20)
push(stack, 30)
print("Стек після push:", stack)

top = pop(stack)
print("Знято зі стека:", top)
print("Стек після pop:", stack)
