# ==========================================
#       HOTEL MANAGEMENT & BILLING SYSTEM
# ==========================================

import sqlite3
import smtplib
from email.message import EmailMessage


# ==========================================
# 1. DATABASE CONNECTION
# ==========================================

conn = sqlite3.connect("hotel.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS guests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT,
    email TEXT,
    room_type TEXT,
    days INTEGER,
    room_bill REAL,
    food_bill REAL,
    total_bill REAL
)
""")

conn.commit()


# ==========================================
# 2. LIST AND TUPLE
# ==========================================

food_menu = [
    "Pizza",
    "Burger",
    "Pasta",
    "Biryani",
    "Coffee",
    "Cold Drink"
]

# Tuple - room types
rooms = (
    "Single Room",
    "Double Room",
    "Deluxe Room",
    "Suite Room"
)

# Room prices
room_prices = {
    "Single Room": 1500,
    "Double Room": 2500,
    "Deluxe Room": 4000,
    "Suite Room": 6000
}

# Food prices - Dictionary
food_prices = {
    "Pizza": 250,
    "Burger": 150,
    "Pasta": 200,
    "Biryani": 250,
    "Coffee": 80,
    "Cold Drink": 60
}


# ==========================================
# 3. SHOW ROOMS
# ==========================================

def show_rooms():

    print("\n========== ROOM TYPES ==========")

    for i in range(len(rooms)):
        room = rooms[i]
        print(i + 1, ".", room, "- Rs.", room_prices[room])


# ==========================================
# 4. SHOW FOOD MENU
# ==========================================

def show_food():

    print("\n========== FOOD MENU ==========")

    for i in range(len(food_menu)):
        food = food_menu[i]
        print(i + 1, ".", food, "- Rs.", food_prices[food])


# ==========================================
# 5. FOOD ORDER
# ==========================================

def order_food():

    food_bill = 0

    while True:

        show_food()

        print("\n0. Finish Food Order")

        try:
            choice = int(input("Enter food number: "))

            if choice == 0:
                break

            if choice < 1 or choice > len(food_menu):
                print("Invalid food choice!")
                continue

            food = food_menu[choice - 1]

            # Type Casting
            quantity = int(input("Enter quantity: "))

            # eval() example
            # User can enter simple arithmetic like 2+1
            expression = input(
                "Enter extra quantity using calculation (example 1+1) "
                "or press Enter: "
            )

            if expression.strip() != "":
                try:
                    extra_quantity = eval(expression)
                    quantity = quantity + int(extra_quantity)
                except:
                    print("Invalid calculation. Extra quantity = 0")

            price = food_prices[food]

            item_total = price * quantity

            food_bill = food_bill + item_total

            print(
                food,
                "x",
                quantity,
                "=",
                item_total
            )

        except ValueError:
            print("Please enter a valid number!")

    return food_bill


# ==========================================
# 6. GENERATE BILL
# ==========================================

def generate_bill(name, room, days, food_bill):

    room_price = room_prices[room]

    # Operators
    room_bill = room_price * days

    subtotal = room_bill + food_bill

    # If / Else
    if subtotal >= 10000:
        discount = subtotal * 0.10
    elif subtotal >= 5000:
        discount = subtotal * 0.05
    else:
        discount = 0

    after_discount = subtotal - discount

    # GST
    gst = after_discount * 0.05

    total_bill = after_discount + gst

    print("\n================================")
    print("          HOTEL BILL")
    print("================================")

    print("Guest Name :", name)
    print("Room       :", room)
    print("Days       :", days)

    print("--------------------------------")
    print("Room Bill  : Rs.", room_bill)
    print("Food Bill  : Rs.", food_bill)
    print("Subtotal   : Rs.", subtotal)
    print("Discount   : Rs.", discount)
    print("GST 5%     : Rs.", gst)
    print("--------------------------------")
    print("TOTAL BILL : Rs.", total_bill)
    print("================================")

    return room_bill, total_bill


# ==========================================
# 7. FILE HANDLING
# ==========================================

def save_bill(name, room, days, room_bill, food_bill, total_bill):

    filename = name.replace(" ", "_") + "_bill.txt"

    with open(filename, "w") as file:

        file.write("================================\n")
        file.write("        HOTEL BILL\n")
        file.write("================================\n")

        file.write("Guest Name : " + name + "\n")
        file.write("Room       : " + room + "\n")
        file.write("Days       : " + str(days) + "\n")

        file.write("--------------------------------\n")

        file.write("Room Bill  : Rs. " + str(room_bill) + "\n")
        file.write("Food Bill  : Rs. " + str(food_bill) + "\n")
        file.write("Total Bill : Rs. " + str(total_bill) + "\n")

        file.write("================================\n")

    print("\nBill saved successfully!")
    print("File Name:", filename)


# ==========================================
# 8. SAVE DATA IN DATABASE
# ==========================================

def save_guest(name, phone, email, room, days,
               room_bill, food_bill, total_bill):

    cursor.execute("""
    INSERT INTO guests
    (name, phone, email, room_type, days,
     room_bill, food_bill, total_bill)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (
        name,
        phone,
        email,
        room,
        days,
        room_bill,
        food_bill,
        total_bill
    ))

    conn.commit()

    print("Guest data saved in database!")


# ==========================================
# 9. VIEW ALL GUESTS
# ==========================================

def view_guests():

    print("\n========== ALL GUESTS ==========")

    cursor.execute("SELECT * FROM guests")

    guests = cursor.fetchall()

    if len(guests) == 0:
        print("No guest records found.")
        return

    for guest in guests:

        print("\nID        :", guest[0])
        print("Name      :", guest[1])
        print("Phone     :", guest[2])
        print("Email     :", guest[3])
        print("Room      :", guest[4])
        print("Days      :", guest[5])
        print("Room Bill :", guest[6])
        print("Food Bill :", guest[7])
        print("Total     :", guest[8])


# ==========================================
# 10. SEARCH GUEST
# ==========================================

def search_guest():

    name = input("Enter guest name: ")

    cursor.execute(
        "SELECT * FROM guests WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    result = cursor.fetchall()

    if len(result) == 0:
        print("Guest not found!")

    else:

        for guest in result:

            print("\nID    :", guest[0])
            print("Name  :", guest[1])
            print("Phone :", guest[2])
            print("Room  :", guest[4])
            print("Total :", guest[8])


# ==========================================
# 11. SEND EMAIL
# ==========================================

def send_email(receiver_email, name, total_bill):

    try:

        sender_email = "YOUR_EMAIL@gmail.com"
        app_password = "YOUR_APP_PASSWORD"

        message = EmailMessage()

        message["Subject"] = "Your Hotel Bill"
        message["From"] = sender_email
        message["To"] = receiver_email

        message.set_content(
            f"""
Hello {name},

Thank you for staying at our hotel.

Your total hotel bill is:

Rs. {total_bill}

Thank you for choosing our hotel.

Regards,
Hotel Management
"""
        )

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:

            server.login(
                sender_email,
                app_password
            )

            server.send_message(message)

        print("Bill email sent successfully!")

    except Exception as e:

        print("Email could not be sent.")
        print("Error:", e)


# ==========================================
# 12. NEW BOOKING
# ==========================================

def new_booking():

    print("\n========== NEW BOOKING ==========")

    name = input("Enter guest name: ")

    phone = input("Enter phone number: ")

    email = input("Enter email: ")

    show_rooms()

    try:

        room_choice = int(input("Select room number: "))

        if room_choice < 1 or room_choice > len(rooms):

            print("Invalid room choice!")
            return

        room = rooms[room_choice - 1]

        days = int(input("Enter number of days: "))

        if days <= 0:

            print("Days must be greater than 0.")
            return

    except ValueError:

        print("Please enter valid numbers!")
        return

    print("\nRoom selected:", room)

    food_bill = order_food()

    room_bill, total_bill = generate_bill(
        name,
        room,
        days,
        food_bill
    )

    # Save bill in file
    save_bill(
        name,
        room,
        days,
        room_bill,
        food_bill,
        total_bill
    )

    # Save data in database
    save_guest(
        name,
        phone,
        email,
        room,
        days,
        room_bill,
        food_bill,
        total_bill
    )

    # Send Email
    send_choice = input(
        "\nDo you want to send bill by email? (yes/no): "
    )

    if send_choice.lower() == "yes":

        send_email(
            email,
            name,
            total_bill
        )


# ==========================================
# 13. MAIN MENU
# ==========================================

while True:

    print("\n")
    print("======================================")
    print("       HOTEL MANAGEMENT SYSTEM")
    print("======================================")

    print("1. New Booking")
    print("2. Show Rooms")
    print("3. Show Food Menu")
    print("4. View All Guests")
    print("5. Search Guest")
    print("6. Exit")

    try:

        choice = int(input("\nEnter your choice: "))

        if choice == 1:

            new_booking()

        elif choice == 2:

            show_rooms()

        elif choice == 3:

            show_food()

        elif choice == 4:

            view_guests()

        elif choice == 5:

            search_guest()

        elif choice == 6:

            print("\nThank you for using Hotel Management System!")

            conn.close()

            break

        else:

            print("Invalid choice! Please try again.")

    except ValueError:

        print("Please enter a valid number!")