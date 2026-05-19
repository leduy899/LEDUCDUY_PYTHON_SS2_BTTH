from datetime import datetime
current_year = datetime.now().year
while True:
    patient_name = input("Nhập vào tên bệnh nhân: ")
    if not patient_name:
        print("Tên bệnh nhân không được để trống. Vui lòng nhập lại.")
        continue
    patient_year_of_birth = int(input("Nhập vào năm sinh của bệnh nhân: "))
    if patient_year_of_birth < 1900 or patient_year_of_birth  > 2024 or str(patient_year_of_birth).isdigit() == False: 
        print("Năm sinh không hợp lệ. Vui lòng nhập lại.")
        continue
    patient_days_ill = int(input("Nhập vào số ngày bệnh nhân đã bị bệnh: "))
    if patient_days_ill < 0:
        print("Số ngày bệnh nhân đã bị bệnh không hợp lệ. Vui lòng nhập lại.")
        continue
    patient_temperature = float(input("Nhập vào nhiệt độ cơ thể của bệnh nhân (°C): "))
    if patient_temperature < 30 or patient_temperature > 45:
        print("Nhiệt độ cơ thể không hợp lệ. Vui lòng nhập lại.")
        continue
    patient_price = float(input("Nhập vào chi phí điều trị của bệnh nhân: "))
    if patient_price < 0:
        print("Chi phí điều trị không hợp lệ. Vui lòng nhập lại.")
        continue
    else:
        break
age = current_year - patient_year_of_birth
#Phân loại tình trạng sức khoẻ
if patient_temperature >= 38 and patient_days_ill > 3:
    health_status = "Nguy Hiểm"
if patient_temperature >= 38:
    health_status = " Sốt cao"
elif patient_temperature >= 37:
    health_status = "Sốt nhẹ"
else:
    health_status = "Bình thường"
#Đánh giá mức độ ưu tiên 
if health_status == "Nguy Hiểm":
    if age >60:
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"
else:
    priority = "Bình thường"
#Đánh giá mức chi phí
if patient_price > 500000:
    cost_level = "Cao"
else:
    cost_level = "Thấp"
#In kết quả
print(f"Tên bệnh nhân: {patient_name}")
print(f"Tuổi: {age} tuổi")
print(f"Số ngày bệnh: {patient_days_ill}")
print(f"Nhiệt độ cơ thể: {patient_temperature}°C")
print("\n")
print(f"Tình trạng sức khoẻ: {health_status}")
print(f"Mức độ ưu tiên: {priority}")
print("\n")
print(f"Chi phí điều trị: {patient_price} VND")
print(f"Mức chi phí: {cost_level}") 