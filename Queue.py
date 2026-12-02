# Queue
# Develop a Python program to manage patients in a hospital using a
# Priority Queue
# Requirements:
#     Accept patient ID, patient name and priority
#     Priority 1 represents Critical, 2 represents Serious and 3
# represents Normal
#     Patients with higher priority must be treated first
# Write following functions
#     Add Patient (enqueue)
#     Display the next patient to be treated. (display_next)
#     Remove a patient from the queue after treatment. (dequeue)
#     Display all waiting patients in priority order(display_all)
class node:
    def __init__(self, value, pr):
        self.data = value
        self.priority = pr
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = self.rear = None

    # 1. Add Patient (enqueue)
    def enqueue(self, new_node):
        if self.front == None:
            self.front = new_node
            return

        if self.front.priority > new_node.priority:
            new_node.next = self.front
            self.front = new_node
            return

        else:
            temp = self.front

            while temp.next and temp.next.priority <= new_node.priority:
                temp = temp.next

            new_node.next = temp.next
            temp.next = new_node

    # 2. Display next patient
    def display_next(self):
        if self.front == None:
            print("Queue is empty")
        else:
            print("Next Patient:", self.front.data)
            print("Priority:", self.front.priority)

    # 3. Remove patient after treatment
    def dequeue(self):
        if self.front == None:
            print("Queue is empty")
        else:
            temp = self.front
            print("Patient Treated:", temp.data)
            self.front = self.front.next
            temp = None

    # 4. Display all patients
    def display_all(self):
        temp = self.front

        if temp == None:
            print("Queue is empty")
            return

        print("Patients in Priority Order:")

        while temp:
            print("Patient ID:", temp.data[0])
            print("Patient Name:", temp.data[1])
            print("Priority:", temp.priority)

            if temp.priority == 1:
                print("Critical")
            elif temp.priority == 2:
                print("Serious")
            else:
                print("Normal")

            print("----------------")

            temp = temp.next


# Main program
pq = PriorityQueue()

pq.enqueue(node((101, "Rahul"), 2))
pq.enqueue(node((102, "Priya"), 3))
pq.enqueue(node((103, "Amit"), 1))
pq.enqueue(node((104, "Sneha"), 2))

print("All Waiting Patients:")
pq.display_all()

print("\nNext Patient to be Treated:")
pq.display_next()

print("\nAfter Treatment:")
pq.dequeue()

print("\nUpdated Waiting List:")
pq.display_all()
