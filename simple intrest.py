print("1. Simple Interest\n2. EMI")
ch = input("Choose: ")

if ch == "1":
    p = float(input("Principal: "))
    r = float(input("Rate: "))
    t = float(input("Time: "))
    si = (p * r * t) / 100
    print("SI:", si)

elif ch == "2":
    p = float(input("Loan: "))
    r = float(input("Rate per month: "))
    n = int(input("Months: "))
    emi = (p * r * (1+r)**n) / ((1+r)**n - 1)
    print("EMI:", emi)