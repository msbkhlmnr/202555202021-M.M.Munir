import random

welcome_message = "WELCOME TO CUPPY GAMES"
cuppy_position = random.randint(1,4)

print("************************")
print(f"** {welcome_message} **")
print("************************")

nama_user = input("masukkan nama: ")

print(f'''
helo {nama_user} coba perhatikan goa dibawah ini
|_| |_| |_| |_|
''')

pilihan_user = int(input("menurut kamu goa cuppy ada dimana? [1 / 2 / 3 / 4]: "))
konfirmasi_jawaban = input(f"apakah kamu yakin dengan dengan jawabannya adalah {pilihan_user}? [y/n] ")

if konfirmasi_jawaban == "n":
    print("program berhenti")
    exit
elif konfirmasi_jawaban == "y":
    if pilihan_user == cuppy_position:
        print(f"selamat {nama_user} kamu menang! posisi cuppy ada di goa nomor {cuppy_position} dan pilihanmu adalah di goa nomor {pilihan_user}.")
    else :
        print(f"kamu kalah! cuppy bukan disitu tapi ada di goa nomor {cuppy_position}. sedangkan yang kamu pilih adalah {pilihan_user}")
else:
    print("ulangi programnya")
    exit
