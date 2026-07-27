raw_cart = [
    {"id": "SP1", "ten": " Áo sơ mi nam ", "gia": 150000, "sl": 2, "danh_muc": "Thời trang"},
    {"id": "SP2", "ten": "Quần tây ", "gia": 250000, "sl": 1, "danh_muc": "Thời trang"},
    {"id": "SP3", "ten": " Giày thể thao ", "gia": 450000, "sl": 1, "danh_muc": "Giày dép"},
    {"id": "SP4", "ten": "Tất cổ ngắn ", "gia": 30000, "sl": 5, "danh_muc": "Phụ kiện"}
]

for sp in raw_cart:
    sp["ten"] = sp["ten"].strip()
    sp["tong_tien"] = sp["gia"] * sp["sl"]
    
san_pham_moi = {
    "id": "SP5",
    "ten": "Áo khoác",
    "gia": 320000,
    "sl": 1,
    "danh_muc": "Thời trang"
}
san_pham_moi["tong_tien"] = san_pham_moi["gia"] * san_pham_moi["sl"]
raw_cart.append(san_pham_moi)

for sp in raw_cart:
    if sp["id"] == "SP4":
        raw_cart.remove(sp)
        break

print("Kết quả Bài 1:")
for sp in raw_cart:
    print(sp)

danh_muc = {sp["danh_muc"] for sp in raw_cart}

san_pham_lon_hon_200k = [
    sp["ten"] for sp in raw_cart
    if sp["tong_tien"] > 200000
]
print("\nDanh mục duy nhất (Set):")
print(danh_muc)

print("\nSản phẩm > 200k :")
print(san_pham_lon_hon_200k)