# silahkan buat program untuk penjumlahan  sum dari angka mulai 1
# sampai dengan maksimal dimasukkan melalui input keyboard

maksimal = int(input("Masukkan angka maksimal: "))
sum = 0
for i in range(1,maksimal+1):
    sum = sum + i
print("Jumlah sum dari 1 sampai dengan {} adalah {}". format(maksimal, sum))
