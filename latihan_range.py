a = range(1,8,+3)
print("Berikut isi variabel a : {}".format(list(a)))

b = range(10,2,-2) #melakukan decrement dengan pengurangan 2
print("Berikut isi variabel b : {}".format(list(b)))

for i in enumerate(range(10,2,-2)):
    print("isi i adalah {}".format(i)) 

for i, item in enumerate(range(10,2,-2)):
    print(" isi i pada index {} adalah {}".format(i, item))
    
    