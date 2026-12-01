speed = float(input("Введіть швидкість інтернету(Мбіт/с): "))
  if speed >= 100:
    print("Швидкість відповідає вимозі 100 Мбіт/с")
  else:
    print("Швидкість не відповідає вимозі 100 Мбіт/с")


#Завдання 6(2)
size = (input("Введіть розмір файлу(МБ): "))
 speed = float(input("Введіть швидкість інтернету(Мбіт/с): "))
  if size > 0 and speed > 0: 
    time = size * 8 / speed
    print("Час завантаження: ", time,"Секунд")
    if time <= 60:
    print("Файл завантажеться за 60 секунд")
else:
  print("Файл не встигне завантажитися за 60 секунд")

#Завдання 7(3)
speed = int(input("Введіть потрібну швидкість (Мбіт/с): "))
 budget = int(input("Введіть свій бюджет (грн): "))
   plans = [ (100, 200),
        (500, 350),
        (1000, 500) ]
found = False
for plan_speed, price in plans:
    if plan_speed >= speed and price <= budget:
        print("Підходящий тариф:", plan_speed, "Мбіт/с")
        print("Ціна:", price, "грн")
        found = True
        break
if not found:
    print("Підходящий тариф не знайдено")
    if speed > 1000:
        print("Причина: недостатня швидкість тарифів")
    if budget < 200:
        print("Причина: недостатній бюджет")
