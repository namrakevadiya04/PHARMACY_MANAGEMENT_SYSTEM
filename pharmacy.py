import matplotlib.pyplot as plt
import numpy as np

class Pharmacy:
    def __init__(self):
        self.medicines = {}  
        self.sold_medicines = {}
        self.sales_data = {}  
        self.owner_credentials = {}  
        self.user_credentials = {}   

    def view_medicines(self):
        if not self.medicines:
            print("\n" + "-" * 40)
            print("No medicines available!")
            print("-" * 40)
            return
        print("\n" + "-" * 40)
        print("Available Medicines:")
        print("-" * 40)
        for name, details in self.medicines.items():
            print(f"{name} - Quantity: {details['quantity']}, Price: Rs.{details['price']}")
        print("-" * 40)

class Owner(Pharmacy):
    def __init__(self):
        super().__init__() 
    
    def sign_up(self):
        print("\n" + "-" * 40)
        username = input("Enter a new Owner username: ")
        if username in self.owner_credentials:
            print("\n" + "-" * 40)
            print("Username already exists! Try logging in.")
            print("-" * 40)
            return False
        password = input("Enter a password: ")
        self.owner_credentials[username] = password
        print("\n" + "-" * 40)
        print("Sign-up successful! Now log in.")
        print("-" * 40)
        return True
    
    def login(self):
        print("\n" + "-" * 40)
        username = input("Enter Owner username: ")
        password = input("Enter Password: ")
        if self.owner_credentials.get(username) == password:
            print("\n" + "-" * 40)
            print("Login successful!")
            print("-" * 40)
            return True
        else:
            print("\n" + "-" * 40)
            print("Invalid credentials! Try again or sign up.")
            print("-" * 40)
            return False
    
    def add_medicine(self):
        while True:
            print("\n" + "-" * 40)
            name = input("Enter medicine name: ")
            try:
                quantity = int(input("Enter quantity: "))
                if quantity < 0:
                    raise ValueError("Negative value not allowed")
            except ValueError as e:
                print("\n" + "-" * 40)
                print(f"Invalid input! {e}. Quantity must be a non-negative integer.")
                print("-" * 40)
                return
            try:
                price = float(input("Enter price per unit: "))
                if price < 0:
                    raise ValueError("Negative value not allowed")
            except ValueError as e:
                print("\n" + "-" * 40)
                print(f"Invalid input! {e}. Price must be a non-negative float.")
                print("-" * 40)
                return
            if name in self.medicines:  
                self.medicines[name]["quantity"] += quantity
            else:
                self.medicines[name] = {"quantity": quantity, "price": price}
            print("\n" + "-" * 40)
            print(f"{name} added/updated successfully!")
            print("-" * 40)
            
            while True:
                more = input("Do you want to add another medicine? (yes/no): ").lower()
                if more in ['yes', 'no']:
                    break
                else:
                    print("\n" + "-" * 40)
                    print("Invalid input! Please enter 'yes' or 'no'.")
                    print("-" * 40)
            if more == 'no':
                break
    
    def update_medicine(self):
        print("\n" + "-" * 40)
        name = input("Enter medicine name to update: ")
        if name in self.medicines:
            try:
                quantity = int(input("Enter new quantity: "))
                if quantity < 0:
                    raise ValueError("Negative value not allowed")
            except ValueError as e:
                print("\n" + "-" * 40)
                print(f"Invalid input! {e}. Quantity must be a non-negative integer.")
                print("-" * 40)
                return
            try:
                price = float(input("Enter new price: "))
                if price < 0:
                    raise ValueError("Negative value not allowed")
            except ValueError as e:
                print("\n" + "-" * 40)
                print(f"Invalid input! {e}. Price must be a non-negative float.")
                print("-" * 40)
                return
            self.medicines[name] = {"quantity": quantity, "price": price}
            print("\n" + "-" * 40)
            print(f"{name} updated successfully!")
            print("-" * 40)
        else:
            print("\n" + "-" * 40)
            print("Medicine not found!")
            print("-" * 40)
    
    def delete_medicine(self):
        print("\n" + "-" * 40)
        name = input("Enter medicine name to delete: ")
        if name in self.medicines:
            del self.medicines[name]
            print("\n" + "-" * 40)
            print(f"{name} deleted successfully!")
            print("-" * 40)
        else:
            print("\n" + "-" * 40)
            print("Medicine not found!")
            print("-" * 40)
    
    def plot_available_medicines(self):
        if not self.medicines:
            print("\n" + "-" * 40)
            print("No available medicines to plot!")
            print("-" * 40)
            return
        
        names = list(self.medicines.keys())
        available_quantities = np.array([self.medicines[name]["quantity"] for name in names])
        
       
        plt.bar(names, available_quantities, color='blue')
        plt.xlabel("Medicine Names")
        plt.ylabel("Quantity")
        plt.title("Available Medicines")
        plt.show()
    
    def plot_sold_medicines(self):
        if not self.sold_medicines:
            print("\n" + "-" * 40)
            print("No sold medicines to plot!")
            print("-" * 40)
            return
        
        sold_names = list(self.sold_medicines.keys())
        sold_quantities = np.array([self.sold_medicines[name]["quantity"] for name in sold_names])
        
       
        plt.bar(sold_names, sold_quantities, color='red')
        plt.xlabel("Medicine Names")
        plt.ylabel("Quantity Sold")
        plt.title("Sold Medicines")
        plt.show()
    
    def view_all_purchase_history(self):
        if not self.sales_data:
            print("\n" + "-" * 40)
            print("No purchase history found!")
            print("-" * 40)
            return
        
        for username, purchases in self.sales_data.items():
            print("\n" + "-" * 40)
            print(f"Purchase History for {username}:")
            print("-" * 40)
            total_spent = 0
            for purchase in purchases:
                print(f"Medicine: {purchase['name']}, Quantity: {purchase['quantity']}, Total Price: Rs.{purchase['total_price']}")
                total_spent += purchase['total_price']
            print(f"Total Amount Spent: Rs.{total_spent}")
            print("-" * 40)

class User(Pharmacy):
    def __init__(self):
        super().__init__()
        self.current_username = None 
    
    def sign_up(self):
        print("\n" + "-" * 40)
        username = input("Enter a new User username: ")
        if username in self.user_credentials:
            print("\n" + "-" * 40)
            print("Username already exists! Try logging in.")
            print("-" * 40)
            return False
        password = input("Enter a password: ")
        self.user_credentials[username] = password
        print("\n" + "-" * 40)
        print("Sign-up successful! Now log in.")
        print("-" * 40)
        return True
    
    def login(self):
        print("\n" + "-" * 40)
        username = input("Enter User username: ")
        password = input("Enter Password: ")
        if self.user_credentials.get(username) == password:
            print("\n" + "-" * 40)
            print("Login successful!")
            print("-" * 40)
            self.current_username = username
            return True
        else:
            print("\n" + "-" * 40)
            print("Invalid credentials! Try again or sign up.")
            print("-" * 40)
            return False
    
    def search_medicine(self):
        print("\n" + "-" * 40)
        search_term = input("Enter medicine name to search: ").lower()
        found = False
        print("\nSearch Results:")
        print("-" * 40)
        for name, details in self.medicines.items():
            if search_term in name.lower():
                print(f"{name} - Quantity: {details['quantity']}, Price: Rs.{details['price']}")
                found = True
        if not found:
            print("No medicines found matching your search!")
        print("-" * 40)

    def view_purchase_history(self, username):
        if username in self.sales_data:
            print("\n" + "-" * 40)
            print(f"Purchase History for {username}:")
            print("-" * 40)
            total_spent = 0
            for purchase in self.sales_data[username]:
                print(f"Medicine: {purchase['name']}, Quantity: {purchase['quantity']}, Total Price: Rs.{purchase['total_price']}")
                total_spent += purchase['total_price']
            print(f"Total Amount Spent: Rs.{total_spent}")
            print("-" * 40)
        else:
            print("\n" + "-" * 40)
            print("No purchase history found!")
            print("-" * 40)
    
    def buy_medicine(self):
        total_price = 0
        purchases = []
        
        while True:
            print("\n" + "-" * 40)
            name = input("Enter medicine name to buy: ")
            if name not in self.medicines:
                print("\n" + "-" * 40)
                print("Medicine not available!")
                print("-" * 40)
                return
            try:
                quantity = int(input("Enter quantity to buy: "))
            except ValueError:
                print("\n" + "-" * 40)
                print("Invalid input! Quantity must be an integer.")
                print("-" * 40)
                return
            if self.medicines[name]["quantity"] < quantity:
                print("\n" + "-" * 40)
                print("Insufficient stock!")
                print("-" * 40)
                return
            price = self.medicines[name]["price"] * quantity
            total_price += price
            purchases.append({"name": name, "quantity": quantity, "total_price": price})
            
            while True:
                more = input("Do you want to buy more medicines? (yes/no): ").lower()
                if more in ['yes', 'no']:
                    break
                else:
                    print("\n" + "-" * 40)
                    print("Invalid input! Please enter 'yes' or 'no'.")
                    print("-" * 40)
            if more == 'no':
                break
        
       
        print("\n" + "-" * 40)
        print("Purchase Summary:")
        print("-" * 40)
        for purchase in purchases:
            print(f"Medicine: {purchase['name']}, Quantity: {purchase['quantity']}, Total Price: Rs.{purchase['total_price']}")
        print(f"Total Amount: Rs.{total_price}")
        print("-" * 40)
        
        while True:
            confirm = input("\nConfirm purchase? (yes/no): ").lower()
            if confirm in ['yes', 'no']:
                break
            else:
                print("\n" + "-" * 40)
                print("Invalid input! Please enter 'yes' or 'no'.")
                print("-" * 40)
        
        if confirm != 'yes':
            print("\n" + "-" * 40)
            print("Purchase cancelled!")
            print("-" * 40)
            return
        
        for purchase in purchases:
            self.medicines[purchase["name"]]["quantity"] -= purchase["quantity"]
            if purchase["name"] in self.sold_medicines:
                self.sold_medicines[purchase["name"]]["quantity"] += purchase["quantity"]
            else:
                self.sold_medicines[purchase["name"]] = {"quantity": purchase["quantity"]}
        
        if self.current_username in self.sales_data:
            self.sales_data[self.current_username].extend(purchases)
        else:
            self.sales_data[self.current_username] = purchases
        
        
        with open(f"{self.current_username}.txt", 'w') as bill_file:
            bill_file.write(f"Bill Generated for {self.current_username}:\n")
            for purchase in purchases:
                bill_file.write(f"Medicine: {purchase['name']}\n")
                bill_file.write(f"Quantity: {purchase['quantity']}\n")
                bill_file.write(f"Total Price: Rs.{purchase['total_price']}\n")
            bill_file.write(f"Total Amount: Rs.{total_price}\n")
            bill_file.write("Thank you for your purchase!\n\n")
        
        print("\n" + "-" * 40)
        print("Your bill has been generated successfully!")
        print("-" * 40)

if __name__ == "__main__":
    
    base_pharmacy = Pharmacy()
    
    
    owner = Owner()
    user = User()
    
    # Share the dictionaries between class
    owner.medicines = base_pharmacy.medicines
    owner.sold_medicines = base_pharmacy.sold_medicines
    owner.sales_data = base_pharmacy.sales_data
    owner.owner_credentials = base_pharmacy.owner_credentials
    owner.user_credentials = base_pharmacy.user_credentials
    
    user.medicines = base_pharmacy.medicines
    user.sold_medicines = base_pharmacy.sold_medicines
    user.sales_data = base_pharmacy.sales_data
    user.owner_credentials = base_pharmacy.owner_credentials
    user.user_credentials = base_pharmacy.user_credentials
    
    while True:
        print("\n" + "=" * 40)
        print("1. Owner\n2. User\n3. Exit")
        print("=" * 40)
        role = input("Enter your role: ")

        if role == "1":
            while True:
                print("\n" + "=" * 40)
                print("1. Sign Up\n2. Login\n3. Back")
                print("=" * 40)
                action = input("Enter your choice: ")
                if action == "1":
                    owner.sign_up()
                elif action == "2":
                    if owner.login():
                        while True:
                            print("\n" + "=" * 40)
                            print("Owner Menu:")
                            print("1. Add Medicine\n2. Update Medicine\n3. Delete Medicine\n4. View Medicines\n5. Plot Available Medicines\n6. Plot Sold Medicines\n7. View All Purchase History\n8. Logout")
                            print("=" * 40)
                            choice = input("Enter your choice: ")
                            if choice == "1":
                                owner.add_medicine()
                            elif choice == "2":
                                owner.update_medicine()
                            elif choice == "3":
                                owner.delete_medicine()
                            elif choice == "4":
                                owner.view_medicines()
                            elif choice == "5":
                                owner.plot_available_medicines()
                            elif choice == "6":
                                owner.plot_sold_medicines()
                            elif choice == "7":
                                owner.view_all_purchase_history()
                            elif choice == "8":
                                break
                            else:
                                print("\n" + "-" * 40)
                                print("Invalid choice!")
                                print("-" * 40)
                elif action == "3":
                    break
                else:
                    print("\n" + "-" * 40)
                    print("Invalid choice!")
                    print("-" * 40)

        elif role == "2":
            while True:
                print("\n" + "=" * 40)
                print("1. Sign Up\n2. Login\n3. Back")
                print("=" * 40)
                action = input("Enter your choice: ")
                if action == "1":
                    user.sign_up()
                elif action == "2":
                    if user.login():
                        while True:
                            print("\n" + "=" * 40)
                            print("User Menu:")
                            print("1. View Medicines\n2. Search Medicine\n3. Buy Medicine\n4. View Purchase History\n5. Logout")
                            print("=" * 40)
                            choice = input("Enter your choice: ")
                            
                            if choice == "1":
                                user.view_medicines()
                            elif choice == "2":
                                user.search_medicine()
                            elif choice == "3":
                                user.buy_medicine()
                            elif choice == "4":
                                username = input("Enter your name: ")
                                user.view_purchase_history(username)
                            elif choice == "5":
                                break
                            else:
                                print("\n" + "-" * 40)
                                print("Invalid choice!")
                                print("-" * 40)
                elif action == "3":
                    break
                else:
                    print("\n" + "-" * 40)
                    print("Invalid choice!")
                    print("-" * 40)
        elif role == "3":
            print("\n" + "=" * 40)
            print("Exiting system...")
            print("=" * 40)
            break