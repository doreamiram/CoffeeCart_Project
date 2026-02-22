from DatabaseManager import DatabaseManager
from ConsoleView import ConsoleView
from Product import Product
from Coffee import Coffee

class MainController:
    def __init__(self):
        self.db = DatabaseManager()
        self.view = ConsoleView()
        self.menu = [
            Coffee(1, "Cappuccino", 15),
            Coffee(2, "Latte (Oat)", 15, "Oat"),
            Product(3, "Croissant", 12),
            Product(4, "Cookie", 7)
        ]

    def run(self):
        while True:
            print("\n1. New Order | 2. History | 3. Expensive Item | 4. Exit")
            choice = input("Select option: ")

            if choice == '1':
                self.view.display_menu(self.menu)
                pid = input("Enter Product ID: ")
                product = next((p for p in self.menu if str(p.product_id) == pid), None)
                if product:
                    name = input("Customer Name: ")
                    self.db.save_order(product.product_id, name, product.get_price())
                    self.view.show_message("Order Saved!")
            
            elif choice == '2':
                self.view.display_history(self.db.get_all_orders())
            
            elif choice == '3':
                top = max(self.menu, key=lambda p: p.get_price())
                self.view.show_message(f"Most expensive: {top}")

            elif choice == '4':
                break

if __name__ == "__main__":
    MainController().run()