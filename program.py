import time
is_running = True

names = ["Tulang", "Protein (hewani/nabati)", "Karbohidrat (nasi, roti, dll.)", "Sayur"]
percentage = [0.4, 0.3, 0.2, 0.1]
max_capacity = [300, 200, 300, 200]
capacity = [0, 0, 0, 0]

struk = []

def count_incentive(p, gr):
    return (p) * gr * 10

def progress_bar(progress, total):
    total_bars = 40
    fraction = total_bars * (progress / float(total))
    percent = 100* (progress / float(total))
    bar = chr(9608) * int(fraction) + chr(9617) * int(total_bars - int(fraction))
    print(f"|{bar}| {percent:.2f}%")

print("=====================================================")
print("           REVERSE VENDING MACHINE 'OrganicRVM'          ")
print("=====================================================")
print("              Hello! Welcome to OrganicRVM!"              )
print("\nData persentase sampah: " + ", ".join([f"{p * 100}%" for p in percentage]))
print("\nAnda akan mendapatkan insentif lebih banyak jika\nmemberikan sampah yang sering dibuang.\n")

while is_running:
    time.sleep(1)
    print("What are you going to feed me today?")
    print("1. Tulang")
    print("2. Protein (hewani/nabati)")
    print("3. Karbohidrat (nasi, roti, dll.)")
    print("4. Sayur")
    print("5. Cek kapasitas kompartemen")
    print("6. Mengosongkan kompartemen")
    print("7. Exit program")
    X = int(input("Input your choice: "))

    match X:
        case 1 | 2 | 3 | 4:
            N = int(input("Masukkan berat yang dimasukkan (gr): "))

            if capacity[X - 1] + N > max_capacity[X - 1]:
                N = max_capacity[X - 1] - capacity[X - 1]
                print(f"Maaf, kapasitas sudah penuh sehingga sampah yang terdepositkan adalah sebesar {N} gr.")

            capacity[X - 1] += N
            incentive = count_incentive(percentage[X - 1], N)
            print(f"Insentif yang Anda dapatkan: Rp{incentive:.2f}\n")

            if N > 0: struk.append([X - 1, N, incentive])
        case 5:
            for i in range(4):
                print(f"Isi kompartemen {names[i]}")
                progress_bar(capacity[i], max_capacity[i])
        case 6:
            if input("Masukkan PIN: ") == "admin1234":
                print("PIN benar, mengosongkan kompartemen...\n")
                capacity = [0, 0, 0, 0]
            else:
                print("Maaf, PIN salah.\n")
        case 7:
            print("\n============ STRUK ============")
            for i, s in enumerate(struk):
                print(f"{i + 1}. {names[s[0]]} - {s[1]} gr - Rp{s[2]:.2f}")
            print(f"TOTAL INSENTIF: Rp{sum([s[2] for s in struk])}")
            print("Exiting program...")
            time.sleep(1)
            is_running = False
        case _:
            print("err. Going back to main menu...\n")
            time.sleep(1)
