queue = []      

def enqueue(queue, value):
    """Додавання до черги (enqueue)."""
    queue.append(value)          

def dequeue(queue):
    """Виключення з черги (dequeue)."""
    if queue:
        return queue.pop(0)     
    else:
        print("Черга порожня")
        return None


n = int(input("Скільки елементів додати в чергу? "))

for i in range(n):
    val = input(f"Введіть елемент #{i + 1}: ")
    enqueue(queue, val)

print("Черга після enqueue:", queue)

while queue:
    input("Натисніть Enter для dequeue...")
    x = dequeue(queue)
    print("Видалено з черги:", x)
    print("Поточна черга:", queue)

print("Черга порожня.")
