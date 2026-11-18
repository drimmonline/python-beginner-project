
#ทำระบบร้านอาหาร
#ข้อมูลลูกค้า ชื่อ ,สั่งโต๊ะไหน
#รายการอาหาร, ราคาอาหาร
#รับเงินลูกค้า ส่งเข้าครัว เงินทอน

class FoodOrderSys :
    def __init__(self,cus_table,customer_name):
        self.customer_table = cus_table
        self.customer_name = customer_name
        self.cart = []
        self.total_price = 0
        self.is_paid = False

    def add_order(self,food_name,price,qty):
        item = {
            "foodname":food_name,
            "price": price,
            "quantity": qty,
            "subtotal":price * qty
        }
        self.cart.append(item)
        print(f"เพิ่ม '{food_name}' x '{qty}' = ({item['subtotal']}) บาท")

    def review_order(self):
        self.total_price = 0
        for index ,item in enumerate(self.cart,start=1):
            print(f"{index}. {item['foodname']} | ราคา {item['price']} x {item['quantity']} = {item['subtotal']} บาท")
            self.total_price += item['subtotal']
        print(f">> ยอดรวมทั้งหมด: {self.total_price} บาท")

    def paid_bill(self,cash):
        if cash >= self.total_price:
            self.is_paid = True
            change = cash - self.total_price
            print(f"ชำระเงินสำเร็จ รับเงินสด {cash} บาท | เงินทอน {change} บาท")
        else:
             print(f"เงินไม่พอ! ขาดอีก {self.total_price - cash} บาท")

    def order_to_kitchen(self):
        if(self.is_paid):
            print(f" ส่งออเดอร์โต๊ะ {self.customer_table} เข้าครัว :")
            for item in self.cart :
                print(f"   -> กำลังปรุง: {item['foodname']} (จำนวน {item['quantity']} ที่)")
            print("ปิดบิลเรียบร้อย ขอบคุณที่ใช้บริการ!\n")
        else:
             print("[Process 5] ยกเลิกการส่งเข้าครัว เนื่องจากยังไม่ชำระเงิน\n")

order1 = FoodOrderSys("1","สมชาย")
order1.add_order("กระเพราไก่", 80,1)
order1.add_order("ต้มยำกุ้ง", 150,1)
order1.add_order("ข้าวสวย", 30,2)
order1.review_order()
order1.paid_bill(500)      
order1.order_to_kitchen()