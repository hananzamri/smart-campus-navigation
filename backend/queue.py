
class Queue:
    def __init__(self):
        self.items = []
        self.front = 0

    def enqueue(self, item):
        # Add an item to the rear
        self.items.append(item)

    def dequeue(self):
        # Remove and return the front item
        if self.is_empty():
            raise IndexError("Queue is empty")

        item = self.items[self.front]
        self.front += 1

        return item

    def is_empty(self):
        # Check whether the queue is empty
        return self.front >= len(self.items)

    def size(self):
        # Return the number of remaining items
        return len(self.items) - self.front
