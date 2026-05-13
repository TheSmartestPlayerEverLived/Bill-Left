paid = int(input("Enter Amount Paid:"))
bill = 1000

if paid - bill == 0:
    print("You have paid the bill in full.")
    pass
elif paid - bill > 0:
    print("You will get back", paid - bill, "rupees.")
    pass
else:
    print("You still owe", bill - paid, "rupees.")