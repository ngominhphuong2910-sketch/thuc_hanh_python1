a = 17
b = 5

print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a // b =", a // b)
print("a % b =", a % b)
print("a ** b =", a ** b)
# Bai 5.2
diem = 6.5
tuoi = 20

print("Diem dat loai Kha:", 6.5 <= diem and diem < 8.0)
print("Tuoi chua du 18 hoac tren 60:", tuoi < 18 or tuoi > 60)
print("Phu dinh:", not (tuoi < 18 or tuoi > 60))
# Bai 5.3

x = 10

x += 5
print("Sau x += 5:", x)

x -= 5
print("Sau x -= 5:", x)

x *= 2
print("Sau x *= 2:", x)

x /= 3
print("Sau x /= 3:", x)

x //= 2
print("Sau x //= 2:", x)

x **= 2
print("Sau x **= 2:", x)


danh_sach = [1, 2, 3, "python"]

print(3 in danh_sach)

a = danh_sach
b = danh_sach

print(a is b)
# Bai 5.4 - Do uu tien toan tu

print(2 + 3 * 4 ** 2)
print((2 + 3) * 4 ** 2)
print(10 > 5 and 3 < 1 or not False)