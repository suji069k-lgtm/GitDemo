"""
Amount=p(1+r/100) **t
compound_interest=amount-p
"""

principal=float(input("Enter principle amount:"))
rate=float(input("Enter interest rate:"))
time=float(input("Enter time duration:"))

#amount1=principal * (1+ rate/100) ** time
amount2=principal * pow((1+rate/100), time)

print(round(amount2, 2))

ci=amount2-principal

print("compound interest:", round(ci, 2))