# Silahkan buat program untuk mencari angka maksimal
# yang dimasukkan melalui 2 input keyboard

#Masukan angka pertama = 9
#Masukan angka kedua = 7
#Hasil angka maksimal adalah = 9

angka1=int(input("Masukkan angka 1: ")) # 40
angka2=int(input("Masukkan angka 2: ")) # 20
temp_maks=0
if angka1<angka2: #20<20
    temp_maks=angka2
else:
    temp_maks=angka1

print("Angka maksimal adalah {}".format(temp_maks))