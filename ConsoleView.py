class ConsoleView:
    @staticmethod
    def display_menu(products):
        print("\n" + "="*40)
        print(f"{'ID':<4} | {'Product':<15} | {'Price':<10}")
        print("-" * 40)
        for p in products:
            print(f"{p.product_id:<4} | {p.name:<15} | ₪{p.get_price():<10}")
        print("="*40)

    @staticmethod
    def display_history(orders):
        print("\n" + "="*60)
        print(f"{'ID':<4} | {'Customer':<12} | {'Price':<8} | {'Date'}")
        print("-" * 60)
        for row in orders:
            print(f"{row[0]:<4} | {row[2]:<12} | ₪{row[3]:<7} | {row[4]}")
        print("="*60)

    @staticmethod
    def show_message(msg):
        print(f">>> {msg}")