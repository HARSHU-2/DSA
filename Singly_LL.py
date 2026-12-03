# Create a class Node and class SLL using our teacher's format.
# Write only the append() method inside SLL.
# Write the print() method inside your SLL class.
class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class SLL:
    def __init__(self):
        self.head = None

    def append(self, node):
        if self.head == None:
            self.head = node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next

            temp.next = node

    def print(self):
        temp = self.head
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()

# Insert a patient at a given position
    def insert(self, node, pos):
        if pos == 1:
            node.next = self.head
            self.head = node
        else:
            temp = self.head
            for i in range(pos - 2):
                temp = temp.next
            node.next = temp.next
            temp.next = node

# Delete the first patient
    def delete_first(self):
        if self.head == None:
            print("List is empty")

        else:
            self.head = self.head.next

# Delete the last patient
    def delete_last(self):

        if self.head == None:
            print("List is empty")

        elif self.head.next == None:
            self.head = None

        else:
            temp = self.head
            prev = None

            while temp.next:
                prev = temp
                temp = temp.next

            prev.next = None

# Reverse the patient list
    def reverse(self):
        prev = None
        temp = self.head

        while temp:
            nxt = temp.next
            temp.next = prev
            prev = temp
            temp = nxt

        self.head = prev
