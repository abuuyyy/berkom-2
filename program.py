import time
is_running = True

while is_running:
    print("=====================================================")
    print("           REVERSE VENDING MACHINE '...RVM'          ")
    print("=====================================================")
    print("              Hello! Welcome to ...RVM!"              )
    time.sleep(1)
    print("What are you going to feed me today?")
    print("1. Tulang")
    print("2. Protein (hewani/nabati)")
    print("3. Karbohidrat (nasi, roti, dll.)")
    print("4. Sayur")
    print("5. Exit program")
    X = int(input("Input your choice: "))

    match X:
        case 1:
            N = int(input("Masukkan berat yang dimasukkan (gr): "))
        case 2:
            N = int(input("Masukkan berat yang dimasukkan (gr): "))
        case 3:
            N = int(input("Masukkan berat yang dimasukkan (gr): "))
        case 4:
            N = int(input("Masukkan berat yang dimasukkan (gr): "))
        case 5:
            print("Exiting program...")
            time.sleep(1)
            is_running = False
        case _:
            print("err. Going back to main menu...")
            time.sleep(1)