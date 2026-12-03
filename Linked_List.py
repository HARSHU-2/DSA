# Linked List
# A supermarket maintains product information using a singly linked list.
# Each node contains Product ID, Product Name, Quantity, and Price.
# Requirements:
#     Add a new product.
#     Search for a product using Product ID.
#     Update product quantity.
#     Delete a product that is discontinued.
#     Display all products.
#     Find the product with the highest price.
#     Display products whose quantity is below a specified limit.
class Node:
    def __init__(self, pid, pname, qty, price):
        self.pid = pid
        self.pname = pname
        self.qty = qty
        self.price = price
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

    def search(self, pid):
        temp = self.head

        while temp:
            if temp.pid == pid:
                print("Produxt found:", temp.pname)
                return temp
            temp = temp.next

        print("Product not found")
        return None

    def update(self, pid, qty):
        temp = self.head

        while temp:
            if temp.pid == pid:
                temp.qty == qty
                print("Quantity Updated")
                return
            temp = temp.next
        print("Product not found")

    def delete(self, pid):
        temp = self.head
        prev = None

        while temp:
            if temp.pid == pid:
                if prev == None:
                    self.head = temp.next
                else:
                    prev.next = temp.next
                print("Product deleted")
                return

            prev = temp
            temp = temp.next

        print("Product not found")

    def display(self):
        temp = self.head

        while temp:
            print("\nID: ", temp.pid)
            print("\nName: ", temp.pname)
            print("\nQuantity: ", temp.qty)
            print("\nPrice: ", temp.price)

            temp = temp.next

    def highest_price(self):
        if self.head == None:
            print("List is empty")
            return

        temp = self.head
        max_product = temp

        while temp:
            if temp.price > max_product.price:
                max_product = temp

            temp = temp.next

        print("Highest price product: ", max_product.pname)
        print("Price: ", max_product.price)

    def low_quantity(self, limit):
        temp = self.head

        while temp:
            if temp.qty < limit:
                print(temp.name, "-", temp.qty)

            temp = temp.next


s = SLL()
s.append(Node(101, "Rice", 10, 60))
s.append(Node(102, "Sugar", 5, 45))
s.append(Node(103, "Oil", 3, 150))

print("All Products:")
s.display()

print("\nSearch Product:")
s.search(102)

print("\nUpdate Quantity:")
s.update(102, 15)

print("\nDelete Product:")
s.delete(104)

print("\nHighest Price Product:")
s.highest_price()

print("\nProducts with Low Quantity:")
s.low_quantity(6)
