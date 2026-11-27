queue = []

#Enqueue
queue.append("A")
queue.append("B")
queue.append("C")
print("Queue: ", queue)


#peek
frontElement = queue[1]
print("peek: ", frontElement)

#Dequeue
poppedElement = queue.pop(0)
print("Dequeue: ", poppedElement)

print("Queue after Dequeue: ", queue)


#isEmpty
isEmpty = not bool(queue)
print("isEmpty: ", isEmpty)

#size
print("size: ", len(queue))
