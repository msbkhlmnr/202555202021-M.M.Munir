for i in range(2,10):
  print(i)

angka = 1
while angka <=20:
   if angka == 5:
      angka += 1
      continue
   elif angka == 19:
      break
   print(angka)
   angka +=1

#pilih = input("konversi suhu (C/F):")
#if pilih == "C":
 #   C = float(input("masukkan suhu celcius:"))
  #  F = (C*9/5)+32
#    print("hasilnya =", F, "fahrenheit")
#elif pilih == "F":
 #   F = float(input("masukkan suhu fahrenheit:"))
 #   C = (F-32)* 5/9
 #   print("hasilnya =", C, "celcius" )
#else:
#    print("anda salah")

#tahun = int(input("masukkan tahun: "))
#if tahun % 4 == 0 and tahun % 100 != 0 or tahun % 400 == 0:
#    print("tahun kabisat")
#else :
#S    print("bukan tahun kabisat")

#a = float(input("sisi a: "))
#b = float(input("sisi b: "))
#c = float(input("sisi c: "))
#if a == b == c:
#    print("segitiga sama sisi")
#elif a == b or b == c:
#    print("segitiga sama kaki")
#elif c > a > b:
#    print("segitiga siku")
#else :
#    print("segitiga sembarang")