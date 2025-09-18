# 度量衡轉換程式

# 1. 公里 ↔ 英里
def km_to_mile(km):
    return km * 0.621371   # 1 公里 ≈ 0.621371 英里

def mile_to_km(mile):
    return mile / 0.621371

# 2. 公斤 ↔ 磅
def kg_to_pound(kg):
    return kg * 2.20462    # 1 公斤 ≈ 2.20462 磅

def pound_to_kg(pound):
    return pound / 2.20462

# 3. 攝氏 ↔ 華氏
def c_to_f(celsius):
    return (celsius * 9/5) + 32   # °F = °C × 9/5 + 32

def f_to_c(fahrenheit):
    return (fahrenheit - 32) * 5/9  # °C = (°F - 32) × 5/9


# 主程式：選擇轉換類型
def main():
    print("=== 度量衡轉換程式 ===")
    print("1. 公里 ↔ 英里")
    print("2. 公斤 ↔ 磅")
    print("3. 攝氏 ↔ 華氏")

    choice = input("請選擇轉換類型 (1/2/3): ")

    if choice == "1":
        value = float(input("請輸入數值: "))
        unit = input("請輸入單位 (km/mile): ")
        if unit == "km":
            print(f"{value} 公里 = {km_to_mile(value):.2f} 英里")
        elif unit == "mile":
            print(f"{value} 英里 = {mile_to_km(value):.2f} 公里")

    elif choice == "2":
        value = float(input("請輸入數值: "))
        unit = input("請輸入單位 (kg/pound): ")
        if unit == "kg":
            print(f"{value} 公斤 = {kg_to_pound(value):.2f} 磅")
        elif unit == "pound":
            print(f"{value} 磅 = {pound_to_kg(value):.2f} 公斤")

    elif choice == "3":
        value = float(input("請輸入數值: "))
        unit = input("請輸入單位 (C/F): ")
        if unit == "C":
            print(f"{value} °C = {c_to_f(value):.2f} °F")
        elif unit == "F":
            print(f"{value} °F = {f_to_c(value):.2f} °C")
    else:
        print("輸入錯誤，請重新選擇！")


# 程式進入點
if __name__ == "__main__":
    main()
