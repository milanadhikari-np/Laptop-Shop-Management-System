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
    return(laptops) 

def display_laptops(laptops):
    print("\nAVAILABLE LAPTOPS")
    print("-" * 85)
    print(f"{'ID':<5}{'Name':<22}{'Brand':<15}{'Price':<12}{'Qty':<8}{'Processor':<15}{'Graphics'}")
    print("-" * 85)

    for i, laptop in enumerate(laptops, 1):
        print(f"{i:<5}{laptop[0]:<22}{laptop[1]:<15}${float(laptop[2]):<11.2f}{laptop[3]:<8}{laptop[4]:<15}{laptop[5]}")

    print("-" * 85)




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
        


if __name__ == "__main__":
    main()