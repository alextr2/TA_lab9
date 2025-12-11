from collections import deque 

d = deque()    

def push_right(d, value):
    d.append(value)           # додаємо справа

def push_left(d, value):
    d.appendleft(value)       # додаємо зліва

def pop_right(d):
    if d:
        return d.pop()        # забираємо справа
    print("Дек порожній")
    return None

def pop_left(d):
    if d:
        return d.popleft()    # забираємо зліва
    print("Дек порожній")
    return None


n = int(input("Скільки елементів додати праворуч? "))
for i in range(n):
    x = input(f"Елемент #{i + 1} праворуч: ")
    push_right(d, x)

m = int(input("Скільки елементів додати зліва? "))
for i in range(m):
    x = input(f"Елемент #{i + 1} зліва: ")
    push_left(d, x)

print("Дек після додавання:", d)

removed_right = pop_right(d)
print("Виключено праворуч:", removed_right)

removed_left = pop_left(d)
print("Виключено зліва:", removed_left)

print("Поточний дек:", d)
