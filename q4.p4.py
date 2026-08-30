adad = float(input("Yek adad vared kon: "))

if adad > 120:
    print("خطرناک")
elif 80 <= adad <= 120:
    print("سرعت زیاد")
elif 0 < adad < 80:
    print("نرمال")
elif adad == 0:
    print("بدون حرکت")
else:
    print("ممکن نیست")
