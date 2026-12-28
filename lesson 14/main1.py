num=int(input("How much money is your bill?         "))

if num > 5000:
    dis2=num*0.20
elif num>3000:
    dis2=num*0.10
else:
    dis2=0
print("Your final bill is ",num-dis2)
print("Your discount is", dis2)