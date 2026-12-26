from datetime import datetime

SHOP_NAME = "L A P T O P   S H O P"
SHOP_INFO = "Kamalpokhari, Kathmandu  |  Phone: 9811112255"
WIDTH = 71

def read_laptops():
    laptops = []
    with open("laptops.txt", "r") as file:
        for line in file:
            if line.strip():
                laptops.append([x.strip() for x in line.split(",")])
    return laptops


def save_laptops(laptops):
    with open("laptops.txt", "w") as file:
        for item in laptops:
            file.write(",".join(item) + "\n")


def display_laptops(laptops):
    print("\nAVAILABLE LAPTOPS")
    print("-" * 95)
    print(f"{'ID':<5}{'Name':<22}{'Brand':<15}{'Price':<12}{'Qty':<8}{'Processor':<15}{'Graphics'}")
    print("-" * 95)

    for i, laptop in enumerate(laptops, 1):
        print(f"{i:<5}{laptop[0]:<22}{laptop[1]:<15}${float(laptop[2]):<11.2f}{laptop[3]:<8}{laptop[4]:<15}{laptop[5]}")

    print("-" * 95)


def sell_laptop(laptops):
    display_laptops(laptops)

    try:
        laptop_id = int(input("Enter laptop ID to sell: "))
        quantity = int(input("Enter quantity to sell: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    if laptop_id < 1 or laptop_id > len(laptops):
        print("Invalid laptop ID!")
        return

    laptop = laptops[laptop_id - 1]

    if quantity <= 0:
        print("Quantity must be greater than zero!")
        return

    if quantity > int(laptop[3]):
        print("Not enough stock available!")
        return

    laptop[3] = str(int(laptop[3]) - quantity)
    save_laptops(laptops)

    print("\n========== SALES RECEIPT ==========")
    print("Laptop:", laptop[0])
    print("Brand:", laptop[1])
    print("Quantity:", quantity)
    print(f"Total Amount: ${float(laptop[2]) * quantity:.2f}")
    print("Date:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("===================================")
    print("Laptop sold successfully!")


def purchase_laptop(laptops):
    display_laptops(laptops)

    try:
        laptop_id = int(input("Enter laptop ID to purchase: "))
        quantity = int(input("Enter quantity to purchase: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    if laptop_id < 1 or laptop_id > len(laptops):
        print("Invalid laptop ID!")
        return

    if quantity <= 0:
        print("Quantity must be greater than zero!")
        return

    laptop = laptops[laptop_id - 1]
    laptop[3] = str(int(laptop[3]) + quantity)
    save_laptops(laptops)

    print("\n========== PURCHASE RECEIPT ==========")
    print("Laptop:", laptop[0])
    print("Brand:", laptop[1])
    print("Quantity:", quantity)
    print(f"Total Amount: ${float(laptop[2]) * quantity:.2f}")
    print("Date:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("======================================")
    print("Laptop purchased successfully!")


def main():
    while True:
        print("\n╔" + "═" * 40 + "╗")
        print("║" + "LAPTOP SHOP MANAGEMENT SYSTEM".center(40) + "║")
        print("╠" + "═" * 40 + "╣")
        for option in ("1. Display Available Laptops",
                       "2. Sell Laptop to Customer",
                       "3. Purchase Laptop from Manufacturer",
                       "4. Exit"):
            print(f"║  {option:<38}║")
        print("╚" + "═" * 40 + "╝")

        choice = input("Enter your choice (1-4): ").strip()

        try:
            if choice == "1":
                display_laptops(read_laptops())
            elif choice == "2":
                sell_laptop(read_laptops())
            elif choice == "3":
                purchase_laptop(read_laptops())
            elif choice == "4":
                print("Thank you for using our system!")
                break
            else:
                print("Invalid choice! Please try again.")
        except (ValueError, IndexError):
            print("Error: laptops.txt has incorrect data!")
        


if __name__ == "__main__":
    
    main()   