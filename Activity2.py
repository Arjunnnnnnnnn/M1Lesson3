a=float(input("Enter the Amount you want to withdraw: "))
b=a//100
c=(a%100)//50
d=((a%100)%50)//20
e=(((a%100)%50)%20)//10
print(f"100 rupee notes: {b}\n50rupee notes: {c}\n20rupee notes: {d}\n10 rupee notes: {e}")
