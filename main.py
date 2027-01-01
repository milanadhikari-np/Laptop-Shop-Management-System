from datetime import datetime

SHOP_NAME = "L A P T O P   S H O P"
SHOP_INFO = "Kamalpokhari, Kathmandu  |  Phone: 9811112255"
WIDTH = 76


# Read laptop records from file
def read_laptops():
    laptops = []
    with open("laptops.txt", "r") as file:
        for line in file:
            if line.strip():
                laptops.append([x.strip() for x in line.split(",")])
    return laptops


# Save laptop records to file
def save_laptops(laptops):
    with open("laptops.txt", "w") as file:
        for item in laptops:
            file.write(",".join(item) + "\n")


# Read manufacturer records from file
def read_manufacturer():

    manufacturer = []
    restocked = False                      

    with open("manufacturer.txt", "r") as file:

        for line in file:

            if line.strip():
                manufacturer.append([x.strip() for x in line.split(",")])

    # NEW: auto restock when stock is less than 10
    for item in manufacturer:

        if int(item[3]) < 10:
            item[3] = "50"
            restocked = True
            print(f"{item[0]} has been restocked to 50.")

    if restocked:
        save_manufacturer(manufacturer)

    return manufacturer                    


# Save manufacturer records to file
def save_manufacturer(manufacturer):
    with open("manufacturer.txt", "w") as file:
        for item in manufacturer:
            file.write(",".join(item) + "\n")


# Display available laptops
def display_laptops(laptops):
    print("\nAVAILABLE LAPTOPS")
    print("-" * 110)
    print(
        f"{'ID':<5}"
        f"{'Name':<30}"
        f"{'Brand':<15}"
        f"{'Price':<12}"
        f"{'Qty':<8}"
        f"{'Processor':<18}"
        f"{'Graphics'}"
    )

    print("-" * 110)
    for i, laptop in enumerate(laptops, 1):
        print(
            f"{i:<5}"
            f"{laptop[0]:<30}"
            f"{laptop[1]:<15}"
            f"${float(laptop[2]):<11.2f}"
            f"{laptop[3]:<8}"
            f"{laptop[4]:<18}"
            f"{laptop[5]}"
        )
    print("-" * 110)


# Print receipt row with proper alignment
def print_receipt_row(content):
    content = str(content)
    # Keep content within the receipt width
    content = content[:WIDTH]
    # Automatically align the right border
    print("║" + content.ljust(WIDTH) + "║")




# Sell laptops to customer
def sell_laptop(laptops):
    if not laptops:
        print("No laptops available!")
        return
    customer_name = input("\nEnter customer name: ").strip()

    if not customer_name:
        print("Customer name cannot be empty!")
        return

    purchased_items = []
    grand_total = 0

    while True:

        display_laptops(laptops)
        try:

            laptop_id = int(input("\nEnter laptop ID to sell (0 to finish): "))

            if laptop_id == 0:
                break

            if laptop_id < 1 or laptop_id > len(laptops):
                print("Invalid laptop ID!")
                continue

            laptop = laptops[laptop_id - 1]
            stock = int(laptop[3])
            quantity = 0

            if stock > 0:
                quantity = int(input("Enter quantity to sell: "))

                if quantity <= 0:
                    print("Quantity must be greater than zero!")
                    continue

        except ValueError:
            print("Please enter a valid number!")
            continue

        # Check stock
        if stock == 0 or quantity > stock:

            if stock == 0:
                print(f"\n{laptop[0]} is OUT OF STOCK!")
            else:
                print(f"\nNot enough stock! Only {stock} available.")

            anothers = input("\nDo you want to see available other laptops? (yes/no): ").lower().strip()
            
            if anothers != "yes":
                        break

            # Show the list again so the sale can continue
            continue
        # Calculate total price
        total = float(laptop[2]) * quantity
        # Reduce laptop stock
        laptop[3] = str(int(laptop[3]) - quantity)

        # Add laptop to purchased items
        purchased_items.append([
            laptop[0],
            laptop[1],
            quantity,
            float(laptop[2]),
            total
        ])

        grand_total += total

        print("\nLaptop added to customer purchase!")

        another = input("\nDo you want to purchase another laptop? (yes/no): ").lower().strip()

        if another != "yes":
            break
        if not purchased_items:            
            print("No sale made.")         
            return 

    # Save updated laptop stock
    save_laptops(laptops)

    # Generate customer sales invoice
    print("\n")

    print("╔" + "═" * WIDTH + "╗")

    print_receipt_row(SHOP_NAME.center(WIDTH))
    print_receipt_row(SHOP_INFO.center(WIDTH))

    print("╠" + "═" * WIDTH + "╣")

    print_receipt_row("CUSTOMER SALES INVOICE".center(WIDTH))

    print("╠" + "═" * WIDTH + "╣")

    # Generate invoice number
    invoice_no = datetime.now().strftime("INV-%Y%m%d%H%M%S")

    print_receipt_row(f" Invoice No : {invoice_no}")
    print_receipt_row(f" Customer   : {customer_name}")

    print_receipt_row(f" Date       : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    print("╠" + "═" * WIDTH + "╣")

    # Display table headings
    print_receipt_row(
        f" {'S.N.':<5}"
        f"{'Laptop Name':<23}"
        f"{'Brand':<12}"
        f"{'Qty':<7}"
        f"{'Unit Price':<13}"
        f"{'Total':<12}"
    )

    print("╠" + "═" * WIDTH + "╣")

    # Display purchased laptop details
    for i, item in enumerate(purchased_items, 1):

        print_receipt_row(
            f" {i:<5}"
            f"{item[0]:<23.23}"
            f"{item[1]:<12.12}"
            f"{item[2]:<7}"
            f"${item[3]:<12.2f}"
            f"${item[4]:<12.2f}"
        )

    print("╠" + "═" * WIDTH + "╣")

    # Display total items
    print_receipt_row(f"{'Total Items:':>57} {len(purchased_items)}")

    # Display total quantity
    print_receipt_row(
        f"{'Total Quantity:':>57} "
        f"{sum(item[2] for item in purchased_items)}"
    )

    print("╠" + "═" * WIDTH + "╣")

    # Display grand total
    print_receipt_row(
        f"{'GRAND TOTAL:':>57} ${grand_total:.2f}"
    )

    print("╠" + "═" * WIDTH + "╣")

    # Thank you message
    print_receipt_row("Thank You For Shopping With Us!".center(WIDTH))

    print_receipt_row("We Hope To See You Again!".center(WIDTH))

    print("╚" + "═" * WIDTH + "╝")









# Purchase laptops from manufacturer

def purchase_laptop(laptops,laptop_name=None):

    manufacturer = read_manufacturer()
    

    if not manufacturer:
        print("No laptops available from manufacturer!")
        return

    display_laptops(manufacturer)

    try:

        if laptop_name is None:
            # Normal purchase from the main menu
            display_laptops(manufacturer)
            laptop_id = int(input("\nEnter manufacturer laptop ID: "))

        else:
            # Find the out-of-stock laptop automatically
            for i, item in enumerate(manufacturer, 1):
                if item[0] == laptop_name:

                    if int(item[3]) == 0:
                        print("Not enough item! Manufacturer is out of stock.")
                        return

                    laptop_id = i
                    print(f"Manufacturer stock of {laptop_name}: {item[3]}")
                    break
            else:
                print("Not enough item! Manufacturer does not have this laptop.")
                return

        quantity = int(input("Enter quantity to purchase: "))

    except ValueError:
        print("Please enter a valid number!")
        return

    if laptop_id < 1 or laptop_id > len(manufacturer):
        print("Invalid laptop ID!")
        return

    if quantity <= 0:
        print("Quantity must be greater than zero!")
        return

    laptop = manufacturer[laptop_id - 1]

    if quantity > int(laptop[3]):
        print("Not enough stock available from manufacturer!")
        return

    # Calculate total amount
    total = float(laptop[2]) * quantity

    # Update manufacturer stock
    laptop[3] = str(int(laptop[3]) - quantity)

    found = False

    # Update shop stock
    for item in laptops:

        if item[0] == laptop[0]:

            item[3] = str(int(item[3]) + quantity)
            found = True
            break

    # Add new laptop if it does not exist
    if not found:

        new_laptop = laptop.copy()
        new_laptop[3] = str(quantity)
        laptops.append(new_laptop)

    # Save updated files
    save_laptops(laptops)
    save_manufacturer(manufacturer)

    
    # Generate professional manufacturer purchase receipt

    invoice_no = datetime.now().strftime("PUR-%Y%m%d%H%M%S")
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def receipt_line(text=""):
        print("║" + text.ljust(WIDTH)[:WIDTH] + "║")

    def receipt_border():
        print("╠" + "═" * WIDTH + "╣")

    print("\n")

    print("╔" + "═" * WIDTH + "╗")

    receipt_line(SHOP_NAME.center(WIDTH))
    receipt_line(SHOP_INFO.center(WIDTH))

    receipt_border()

    receipt_line("MANUFACTURER PURCHASE INVOICE".center(WIDTH))

    receipt_border()

    receipt_line(f"Invoice No : {invoice_no}")
    receipt_line("Buyer       : LAPTOP SHOP")
    receipt_line("Seller      : Manufacturer")
    receipt_line(f"Date       : {date}")

    receipt_border()

    # Receipt table headings
    receipt_line(
        f"{'S.N.':<5}"
        f"{'Laptop Name':<23}"
        f"{'Brand':<12}"
        f"{'Qty':<7}"
        f"{'Unit Price':<13}"
        f"{'Total':>16}"
    )

    receipt_border()

    # Laptop details
    receipt_line(
        f"{1:<5}"
        f"{laptop[0]:<23}"
        f"{laptop[1]:<12}"
        f"{quantity:<7}"
        f"${float(laptop[2]):<12.2f}"
        f"${total:>15.2f}"
    )

    receipt_border()

    # Quantity summary
    receipt_line(f"{'Total Items:':>60} {1:>15}")
    receipt_line(f"{'Total Quantity:':>60} {quantity:>15}")

    receipt_border()

    # Grand total
    receipt_line(f"{'GRAND TOTAL:':>60} ${total:>14.2f}")

    receipt_border()

    receipt_line("Purchase Completed Successfully!".center(WIDTH))
    receipt_line("Thank You For Your Business!".center(WIDTH))

    print("╚" + "═" * WIDTH + "╝")


# Main menu
def main():

    while True:

        print("\n╔" + "═" * 40 + "╗")

        print(
            "║" +
            "LAPTOP SHOP MANAGEMENT SYSTEM".center(40) +
            "║"
        )

        print("╠" + "═" * 40 + "╣")

        for option in (
            "1. Display Available Laptops",
            "2. Sell Laptop to Customer",
            "3. Purchase Laptop from Manufacturer",
            "4. Exit"
        ):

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

        except (ValueError, IndexError, FileNotFoundError):

            print("Error: Please check the laptop file data!")


# Program execution starts here
if __name__ == "__main__":

    main()
