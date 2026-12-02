# Stack
# A railway reservation system maintains recently booked tickets using a stack.
# The latest booking is cancelled first.
# Requirements:
#     Push a ticket ID whenever a ticket is booked.
#     Display all booked ticket IDs.
#     Cancel the most recently booked ticket.
#     Display the cancelled ticket ID.
#     Search for a particular ticket ID.
#     Display the total number of booked tickets.
class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def isempty(self):
        return self.top is None

    # 1. Push a ticket ID
    def push(self, new_node):
        new_node.next = self.top
        self.top = new_node

    # 2. Display all booked tickets
    def print(self):
        temp = self.top
        print("Booked Ticket IDs:")

        while temp:
            print(temp.data)
            temp = temp.next

    # 3 and 4. Cancel latest ticket and display cancelled ID
    def pop(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp = self.top
            print("Cancelled Ticket ID:", temp.data)
            self.top = self.top.next
            temp = None

    # 5. Search for a ticket ID
    def search(self, tid):
        temp = self.top

        while temp:
            if temp.data == tid:
                print("Ticket Found:", temp.data)
                return
            temp = temp.next

        print("Ticket not found")

    # 6. Count total booked tickets
    def count(self):
        temp = self.top
        c = 0

        while temp:
            c = c + 1
            temp = temp.next

        print("Total Booked Tickets:", c)


# Main program
st = Stack()

# Book tickets
st.push(Node(101))
st.push(Node(102))
st.push(Node(103))
st.push(Node(104))

# Display tickets
st.print()

# Cancel latest ticket
st.pop()

# Display remaining tickets
st.print()

# Search ticket
st.search(102)

# Count tickets
st.count()
