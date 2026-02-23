class node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        newNode = node(data)

        if self.head:
            current = self.head
            while current.next:
                current = current.next
            current.next = newNode   
        else:
            self.head = newNode

    def iterate_item(self):
        current_item = self.head
        while current_item:
            yield current_item.data   
            current_item = current_item.next


LL = LinkedList()
LL.insert(9)
LL.insert(98)
LL.insert("Welcome")
LL.insert(23)
LL.insert(5)

print("List:")
for val in LL.iterate_item():
    print(val)
