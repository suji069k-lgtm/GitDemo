"""
simple_interest=(p*r*t)/100
p=principle amount
r=rate of inetest
t=time duration
"""

principal=float(input("Enter principle amount:"))
rate=float(input("Enter interest rate:"))
time=float(input("Enter time duration:"))

si=(principal*rate*time)/100
print("simple intrest is",si)