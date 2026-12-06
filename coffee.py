#coffee = 50
#cake = 20

#chat_mono = input("สวัสดีคุณต้องการอะไร(coffee/cake): ")

#if chat_mono == "coffee":
    #print("คุณได้เลือกกาแฟ โดยที่กาแฟราคา", coffee)
    #how_much_coffee = int(input("กรุณากรอกจำนวนที่ต้องการเป็นตัวเลข: "))
    #print("คุณเลือกจำนวนของกาแฟทั้งหมด", how_much_coffee, "แก้ว")
    
    #chat_win = input("คุณต้องการอะไรเพิ่มหรือไม่ (yes/no): ")

    #if chat_win == "yes":
        #print("คุณได้เลือกเค้ก โดยที่เค้กราคา", cake)
        #how_much_cake = int(input("กรุณากรอกจำนวนที่ต้องการเป็นตัวเลข: "))
        #print("คุณเลือกจำนวนของทั้งหมด", how_much_cake, "ชิ้น")

        #cal_total_coffee = coffee * how_much_coffee
        #cal_total_cake = cake * how_much_cake
        #total = cal_total_coffee + cal_total_cake

        #print("ราคาที่คุณชำระทั้งหมด เท่ากับ ", total)
    #else:
        #cal_total_coffee = coffee * how_much_coffee
        #total = cal_total_coffee
        #print("ราคาที่คุณชำระทั้งหมด เท่ากับ ", total)

#elif chat_mono == "cake":
    #print("คุณได้เลือกเค้ก โดยที่เค้กราคา", cake)
    #how_much_cake = int(input("กรุณากรอกจำนวนที่ต้องการเป็นตัวเลข: "))
        
    #chat_win = input("คุณต้องการอะไรเพิ่มหรือไม่ (yes/no): ")
        
    #if chat_win == "yes":
        #print("คุณได้เลือกกาแฟ โดยที่กาแฟราคา", coffee)
        #how_much_coffee = int(input("กรุณากรอกจำนวนที่ต้องการเป็นตัวเลข: "))
        #print("คุณเลือกจำนวนของทั้งหมด", how_much_coffee, "แก้ว")
            
        #cal_total_coffee = coffee * how_much_coffee
        #cal_total_cake = cake * how_much_cake
        #total = cal_total_coffee + cal_total_cake
            
        #print("ราคาที่คุณชำระทั้งหมด เท่ากับ ", total)
    #else:
        #cal_total_cake = cake * how_much_cake
        #total = cal_total_cake
        #print("ราคาที่คุณชำระทั้งหมด เท่ากับ ", total)

#else:
    #print("คุณใส่ค่าไม่ถูกต้อง")

inp = float(input("1.K=>F 2.F=>K"))

if inp == 1:

    K = float(input("enter kelvin"))

    Ans = (K*1.8) - 459.67

    print("Fahrenheit",Ans)

elif inp == 2:

    F = float(input("enter Fahrenheit"))

    Ans = (( F+459.67)*5)/9

    print("kelvin",Ans)

else:
    print("error ANS only 1,2")
