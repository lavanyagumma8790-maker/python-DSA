class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.prev = first
second.next = third
third.prev = second

head = first

new_node = Node(5)

new_node.next = head
head.prev = new_node
head = new_node

temp = head

while temp is not None:
    print(temp.data)
    temp = temp.next