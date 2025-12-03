def show_seats(taken_seats):
    print("\nCurrent seats (X = taken):")
    for seat in range(1, 21):
        mark = "X" if seat in taken_seats else str(seat)
        print(f"{mark:>3}", end=" ")
        if seat % 4 == 0:
            print()
    print()

def is_emergency_seat(seat):
    return 5 <= seat <= 12

def is_first_class(seat):
    return 1 <= seat <= 4

def main():
    taken_seats = set()
    balance = 0.0
    first_class_fee = 50.0

    print("Welcome! Come fly with us.2")
    print("First class seats (1-4) have a fee.")
    print("Seats 5-12 are emergency exit rows.\n")

    while True:
        show_seats(taken_seats)
        print("Menu:")
        print("1 - Buy a seat")
        print("2 - View current balance")
        print("3 - Quit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            while True:
                seat_input = input("Enter seat number to buy (1-20) or Q to stop buying: ").strip()
                if seat_input.upper() == "Q":
                    break

                if not seat_input.isdigit():
                    print("Please enter a number between 1 and 20.")
                    continue

                seat = int(seat_input)

                if seat < 1 or seat > 20:
                    print("Seat number must be between 1 and 20.")
                    continue

                if seat in taken_seats:
                    print("That seat is already taken. Choose another.")
                    continue

                if is_emergency_seat(seat):
                    resp = input("This is an emergency exit seat. Do you accept responsibility to help in an emergency? (y/n): ").strip().lower()
                    if resp != "y":
                        print("You must accept responsibility to sit here. Choose another seat.")
                        continue

                if is_first_class(seat):
                    confirm = input(f"Seat {seat} is first class and costs ${first_class_fee:.2f}. Continue? (y/n): ").strip().lower()
                    if confirm != "y":
                        print("First class seat not purchased.")
                        continue
                    balance += first_class_fee

                taken_seats.add(seat)
                print(f"Seat {seat} purchased.")

        elif choice == "2":
            print(f"Total fees collected: ${balance:.2f}")
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()