import time
is_running = True

percentage = [0.4, 0.3, 0.2, 0.1]
max_capacity = [300, 200, 300, 200]
capacity = [0, 0, 0, 0]

def incentive(p, gr):
    return (1 - p) * gr * 10_000

print("=====================================================")
print("           REVERSE VENDING MACHINE '...RVM'          ")
print("=====================================================")
print("              Hello! Welcome to ...RVM!"              )
print("\nData persentase sampah: " + ", ".join([f"{p * 100}%" for p in percentage]))
print("\nAnda akan mendapatkan insentif lebih banyak jika\nmemberikan sampah yang jarang dibuang.\n")

while is_running:
    time.sleep(1)
    print("What are you going to feed me today?")
    print("1. Tulang")
    print("2. Protein (hewani/nabati)")
    print("3. Karbohidrat (nasi, roti, dll.)")
    print("4. Sayur")
    print("5. Exit program")
    X = int(input("Input your choice: "))

    match X:
        case 1 | 2 | 3 | 4:
            if capacity[X] > max_capacity[X]:
                print("Maaf, kapasitas sudah penuh.")
            else:
                N = int(input("Masukkan berat yang dimasukkan (gr): "))
                print(f"Insentif yang Anda dapatkan: Rp{incentive(percentage[X - 1], N):.2f}\n")
                capacity[X] += N
        case 5:
            print("Exiting program...")
            time.sleep(1)
            is_running = False
        case _:
            print("err. Going back to main menu...\n")
            time.sleep(1)
