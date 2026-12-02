# Binary Search Tree
# Online Examination Result Management- An examination department stores
# student examination scores in a BST. Each score is inserted as a node.
# Tasks:
#     Insert the following examination scores out of 100 into the BST.
# 45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98
#     Display scores in ascending order.
#     Find the highest and lowest scores.
#     Count the number of students scoring above 50.
#     Search for a particular score.
#     Delete the node 67
#     Find the average of all scores.

class Node:
    def __init__(self, value):
        self.left = None
        self.data = value
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.cnt = 0

    # 1. Insert score
    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
            return

        temp = self.root

        while True:
            if new_node.data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right

    # 2. Display scores in ascending order
    def inorder(self, rt):
        if rt is None:
            return

        self.inorder(rt.left)
        print(rt.data, end=" ")
        self.inorder(rt.right)

    # 3. Find minimum and maximum
    def findminmax(self):
        if self.root is None:
            print("Tree is empty")
            return

        temp = self.root

        while temp.left:
            temp = temp.left
        print("Lowest Score:", temp.data)

        temp = self.root

        while temp.right:
            temp = temp.right
        print("Highest Score:", temp.data)

    # 4. Count students scoring above 50
    def count_above_50(self, rt):
        if rt is None:
            return 0

        count = 0

        if rt.data > 50:
            count = 1

        return (count +
                self.count_above_50(rt.left) +
                self.count_above_50(rt.right))

    # 5. Search for a score
    def search(self, key):
        temp = self.root

        while temp:
            if temp.data == key:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right

        return False

    # 6. Delete a score
    def del_node(self, rt, val):
        if rt is None:
            return None

        if val < rt.data:
            rt.left = self.del_node(rt.left, val)

        elif val > rt.data:
            rt.right = self.del_node(rt.right, val)

        else:
            if rt.left is None:
                return rt.right

            if rt.right is None:
                return rt.left

            succ = self.get_successor(rt)
            rt.data = succ.data
            rt.right = self.del_node(rt.right, succ.data)

        return rt

    def get_successor(self, temp):
        temp = temp.right

        while temp.left:
            temp = temp.left

        return temp

    # 7. Find average of all scores
    def total(self, rt):
        if rt is None:
            return 0

        return (rt.data +
                self.total(rt.left) +
                self.total(rt.right))

    def count(self, rt):
        if rt is None:
            return 0

        return (1 +
                self.count(rt.left) +
                self.count(rt.right))


# Main program
b1 = BST()

scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

# Insert all scores
for val in scores:
    b1.insert(Node(val))

# Display ascending order
print("Scores in Ascending Order:")
b1.inorder(b1.root)

# Find lowest and highest
print("\n")
b1.findminmax()

# Count scores above 50
print("Students scoring above 50:", b1.count_above_50(b1.root))

# Search score
key = 67

if b1.search(key):
    print("Score Found:", key)
else:
    print("Score Not Found")

# Delete node 67
b1.root = b1.del_node(b1.root, 67)

print("\nAfter Deleting 67:")
b1.inorder(b1.root)

# Calculate average
total = b1.total(b1.root)
count = b1.count(b1.root)

if count > 0:
    print("\nAverage Score:", total / count)
