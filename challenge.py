class Node():
    def __init__(self,data):
        self.data = data
        self.next = None
first = Node(10)
second = Node(20)
third = Node(30)

first.next= second
second.next= third
third.next = first
current = first
for i in range(4):
    print(current.data, end=" -> ")
    current = current.next
    