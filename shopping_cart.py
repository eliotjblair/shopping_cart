class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.name} - ${self.price:.2f} ({self.stock} in stock)"

class Store:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_inventory(self):
        print("\n--- Store Inventory ---")
        for product in self.products:
            print(product)

    def find_product(self, name):
        for product in self.products:
            if product.name.lower() == name.lower():
                return product
        return None

class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_product(self, product, quantity):
        if product is None:
            print("Product not found.")
            return
        if quantity > product.stock:
            print(f"Not enough stock for {product.name}. Only {product.stock} available.")
            return
        self.items[product] = self.items.get(product, 0) + quantity
        product.stock -= quantity
        print(f"Added {quantity} x {product.name} to cart.")

    def remove_product(self, product, quantity):
        if product not in self.items:
            print(f"{product.name} is not in your cart.")
            return
        if quantity >= self.items[product]:
            quantity = self.items[product]
            del self.items[product]
            print(f"Removed all {product.name} from cart.")
        else:
            self.items[product] -= quantity
            print(f"Removed {quantity} x {product.name} from cart.")
        product.stock += quantity

    def view_cart(self):
        if not self.items:
            print("\nYour cart is empty.")
            return
        print("\n--- Your Shopping Cart ---")
        total = 0
        for product, qty in self.items.items():
            print(f"{qty} x {product.name} - ${product.price:.2f} each")
            total += product.price * qty
        print(f"Total: ${total:.2f}")

    def checkout(self):
        if not self.items:
            print("Your cart is empty. Nothing to checkout.")
            return
        total = sum(product.price * qty for product, qty in self.items.items())
        print(f"\nCheckout successful! Total: ${total:.2f}")
        self.items.clear()

# Set up store and products
inventory_data = [
    ("Laptop", 1399.99, 5),
    ("Headphones", 149.99, 10),
    ("Keyboard", 49.95, 7),
    ("Mouse", 23.99, 15),
    ("Monitor", 349.99, 4)
]

store = Store()
for name, price, stock in inventory_data:
    store.add_product(Product(name, price, stock))

cart = ShoppingCart()

# Interactive menu loop
def main():
    while True:
        print("\nWhat would you like to do?")
        print("1. View Store Inventory")
        print("2. Add Product to Cart")
        print("3. Remove Product from Cart")
        print("4. View Cart")
        print("5. Checkout")
        print("6. Exit")
        choice = input("Enter choice (1-6): ").strip()

        if choice == '1':
            store.display_inventory()
        elif choice == '2':
            product_name = input("Enter the product name to add: ").strip()
            product = store.find_product(product_name)
            if product:
                qty_str = input(f"How many {product.name}s would you like to add? ")
                if qty_str.isdigit():
                    qty = int(qty_str)
                    cart.add_product(product, qty)
                else:
                    print("Invalid quantity.")
            else:
                print("Product not found.")
        elif choice == '3':
            product_name = input("Enter the product name to remove: ").strip()
            product = store.find_product(product_name)
            if product:
                qty_str = input(f"How many {product.name}s would you like to remove? ")
                if qty_str.isdigit():
                    qty = int(qty_str)
                    cart.remove_product(product, qty)
                else:
                    print("Invalid quantity.")
            else:
                print("Product not found.")
        elif choice == '4':
            cart.view_cart()
        elif choice == '5':
            cart.checkout()
        elif choice == '6':
            print("Thanks for shopping! Goodbye.")
            break
        else:
            print("Invalid choice. Please enter a number 1-6.")

if __name__ == "__main__":
    main()