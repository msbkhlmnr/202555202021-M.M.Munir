n = int(input("masukkan n: "))

print("deret bilangan 1 hingga", n)
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i, end= " ")


#for i in range (1,11):
#    for k in range (1,11):
#        print(i*k, end= " ")

#n = int(input("masukkan bil: "))

#fakor = 1
#for i in range (1, n+1):
#    fakor *= i
#    print("faktorial", fakor)

#n = int(input("masukkan segitiga: "))
#for i in range (1,n+1):
#    print("*" * i)
#    for j in range (n-i):
#        print(' ', end='')
#    for k in range(i):
#        print('*', end='' )
#    print()
    
#N = int(input("Masukkan bilangan: "))
#faktor = 1
#for i in range(1, N +1):
#    faktor *= i 
#print("faktor: ", faktor)



#N = int(input("Masukkan batas N: "))
#for i in range(1, N + 1):
#    print("*" * i)