name_user = input("Họ và tên bệnh nhân: ")
age_user = int(input("Tuổi bệnh nhân: "))
SpO2_user = int(input("Nổng độ oxt trong máu: "))
heatbeat_user = int(input("nhịp tim mỗi phút: "))

status_user = input('b có thẻ bảo hiểm ý tế không?(vui lòng chỉ gõ yes hoặc no): ')


# check phân luông y khoa 
if SpO2_user < 90  or heatbeat_user > 120 :
        status = ("Báo động đỏ(Cấp cứu khẩn)")
elif 90 <= SpO2_user <= 95  or 100 <= heatbeat_user <= 120:
        status = ("Báo động vàng(Theo dõi sát)")


# check tính tạm ứng viện phí: 
if age_user < 6 or age_user > 80 : 
        price_user = 0
elif status_user =="có" :
        price_user =250000
else :
        price_user =500000


# phiếu khám bệnh 
print("Tên bệnh nhân: ",name_user)
print("Tuổi: ",age_user)
print("Nồng độ oxy trong máu: ",SpO2_user)
print("Nhịp tim mỗi phút: ",heatbeat_user)
print("viện phí: ", price_user)


#  bảng log 

print("name_user:", type(name_user))
print("age_user:", type(age_user))
print("spo2_user:", type(SpO2_user))
print("heartbeat_user:", type(heatbeat_user))
print("status_user:", type(status_user))
print("price_user:", type(price_user))