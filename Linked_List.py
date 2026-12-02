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

# 1. Add a new product
    def append(self, node):
        if self.head == None:
            self.head = node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
                temp.next = node

# 2. Search product using Product ID
    def search(self, pid):
        temp = self.head

        while temp:
            if temp.pid == pid:
                print("Product found:", temp.name)
                return temp
            temp = temp.next

        print("Product not found")
        return None

# 3. Update product quantity
    def update(self, pid, qty):
        temp = self.head

        while temp:
            if pid == pid:
                qty == qty
                print("Quantity updated")
                return
            temp = temp.next

        print("Product not found")

# 4. Delete discontinued product
    def delete(self, pid):
        temp = self.head
        prev = None

        while temp:
            if temp.pid == pid:
                if prev == None:
                    self.head = temp.next
                else:
                    prev.next = temp.next

                print("Product Deleted")
                return

            prev = temp
            temp = temp.next

        print("Product not found")

# 5. Display all products
    def display(self):
        temp = self.head

        while temp:
            print("\nID: ", temp.pid)
            print("\nName: ", temp.pname)
            print("\nQuantity: ", temp.qty)
            print("\nPrice: ", temp.price)

            temp = temp.next

# 6. Find product with highest price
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

        print("Highest Price Product:", max_product.pname)
        print("Price:", max_product.price)

    # 7. Display products below specified quantity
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
s.append(Node(104, "Wheat", 20, 40))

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
