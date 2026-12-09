
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = newnode

    def reverse(self):
        prev = None
        curr = self.head

        while curr:
            nextnode = curr.next
            curr.next = prev
            prev = curr
            curr = nextnode

        self.head = prev

    def swap(self, a, b):
        temp = self.head
        node1 = None
        node2 = None

        while temp:
            if temp.data == a:
                node1 = temp
            if temp.data == b:
                node2 = temp
            temp = temp.next

        if node1 and node2:
            node1.data, node2.data = node2.data, node1.data

    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" ")
            temp = temp.next


# Main program
n = int(input("Enter"))

ll = LinkedList()

arr = list(map(int, input().split()))

for x in arr:
    ll.insert(x)

a, b = map(int, input().split())

ll.reverse()
ll.swap(a, b)

ll.display()
