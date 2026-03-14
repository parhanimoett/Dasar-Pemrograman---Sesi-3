# 1. Buat Variabel
name = "Parhan"
age = 18
address = "Sukabumi"
province = "Jawa Barat"
ScorePython = 90.5

# 2. Output
print("========Output========")
print("Nama:", name,    "-", type(name))
print("Umur:", age,     "-", type(age))
print("Kota/Kab:", address, "-", type(address))
print("Provinsi:", province, "-", type(province))
print("Skor python:", ScorePython,  "-", type(ScorePython))

print("----------------------------------")

# 3. Casting
#    a. int ke str,float,bool
print("a. int ke str,float,bool") 
age_str = str(age)
age_float = float(age)
age_bool = bool(age)

print("data: ", age_str,   "  -", type(age_str))
print("data: ", age_float,   "-", type(age_float))
print("data: ", age_bool,   "-", type(age_bool))

print("----------------------------------")

#    b. str ke int, float, bool
"""
dikarenakan String dalam bentuk kumpulan kata-kata contohnya "Ucup"
itu tidak bisa dikonversi ke int dan float
nah disini kita Stringnya menggunakan angka juga biar selaras dengan tipe data int, float
contohnya : data = "15"
""" 
print("b. str ke int, float, bool")

data = "15"
data_int = int(data)
data_float = float(data)
data_bool = bool(data)

print("data: ", data_int,   "  -", type(data_int))
print("data: ", data_float,   "-", type(data_float))
print("data: ", data_bool,   "-", type(data_bool))
print("----------------------------------")

#     c. float ke int, str, bool

print("c. float ke int, str, bool")

Scorepy_int = int(ScorePython)
Scorepy_str = str(ScorePython)
Scorepy_bool = bool(ScorePython)

print("data: ", Scorepy_int,   "  -", type(Scorepy_int))
print("data: ", Scorepy_str,   "-", type(Scorepy_str))
print("data: ", Scorepy_bool,   "-", type(Scorepy_bool))
print("----------------------------------")

#     d. bool ke str, int, float
print("d. bool ke str, int, float")
nilai_bool = True

nilai_str = str(nilai_bool)
nilai_int = int(nilai_bool)
nilai_float = float(nilai_bool)

print("data: ", nilai_str,   "-", type(nilai_str))
print("data: ", nilai_int,   "   -", type(nilai_int))
print("data: ", nilai_float,   " -", type(nilai_float))

