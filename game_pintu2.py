import random
from time import sleep

def welcome_massage():
    print("****************")
    print(f"***** Hai! *****")
    print("****************")


def exit_massage():
    sleep(1)
    print('3..')
    sleep(1)
    print('2..')
    sleep(1)
    print('1..')
    sleep(1)
    print("Program dihentikan")


welcome_massage()

# Memulai permainan
nama_user = input("Masukan nama kamu: ")


while nama_user == "":
    nama_user = input("Masukan nama kamu: ")

# Loop utama permainan
while True:
    bentuk_pintu = "|_|"
    pintu_kosong = [bentuk_pintu] * 5  

    pintu = pintu_kosong.copy()  
    rafi_position = random.randint(1, 5)  

    pintu[rafi_position - 1] = "|0_0|"  
    pintu_kosong_str = ' '.join(pintu_kosong)  
    pintu_str = ' '.join(pintu)  

    print(f"Hai {nama_user}! Coba perhatikan pintu di bawah ini:\n{pintu_kosong_str}")

    pilihan_user = int(input("Menurut kamu, di pintu nomor berapa Rafi berada? [1, 2, 3, 4, atau 5]: "))

    while pilihan_user < 1 or pilihan_user > 5:
        pilihan_user = int(input("Pilih antara 1, 2, 3, 4, atau 5: "))

    
    confirm_answer = input(f"Apakah kamu yakin jawabannya adalah {pilihan_user}? [y/n]: ")

    if confirm_answer == "n":
        print("Permainan berakhir.")
        exit_massage()  
        exit()

    elif confirm_answer == "y":
        if pilihan_user == rafi_position:
            print(f"{pintu_str}, Selamat, kamu benar! Rafi ada di pintu {rafi_position}, dan pilihanmu adalah {pilihan_user}.")
        else:
            print(f"{pintu_str}, Yah, kamu salah! Rafi ada di pintu {rafi_position}, dan pilihanmu adalah {pilihan_user}.")
    else:
        print("Input tidak valid. Silahkan ulangi permainan ini!")
        exit_massage()  
        exit()

    main_lagi = input("Mau main lagi? [y/n]: ")
    if main_lagi == "n":
        print("Permainan berakhir.")
        break
    else:
        continue

exit_massage()
