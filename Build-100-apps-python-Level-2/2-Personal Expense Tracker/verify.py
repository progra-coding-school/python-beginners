name=input("enter name:")
butget=float(input("enter the butget: $"))

#catogorys/list of expences

category1= input("enter your first catagory :")
amount1=float(input("enter your first amount : $"))

category2= input("enter your second catagory :")
amount2=float(input("enter your second amount : $"))

category3= input("enter your third catagory :")
amount3=float(input("enter your third amount : $"))

#calulate tolal expence
total_expences=amount1+amount2+amount3

#butget commodination
remaining_butget=butget-total_expences

#display
print("---butgret accomidation---")
print("name:",name)
print("expence 1:",category1,"-$",amount1)
print("expence 2:",category2,"-$",amount2)
print("expence 3:",category3,"-$",amount3)
print("total expences: $",total_expences)
print("remaining_butget: $",remaining_butget)

if total_expences<remaining_butget:
 print("under the budget")

else:
 print("over the budget")

