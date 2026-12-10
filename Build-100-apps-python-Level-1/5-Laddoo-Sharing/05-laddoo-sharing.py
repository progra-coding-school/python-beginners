print("=== Laddoo Sharing ===")

laddoos=input("How many laddoos did Amma make? : ")
laddoos=int(laddoos)

children=input("How many children are there? : ")
children=int(children)

print()
print("Laddoos  : ",laddoos)
print("Children : ",children)
print()

if children<=0:
    print("There are no children to share with. Amma can keep all",laddoos,"laddoos!")
elif laddoos<children:
    print("Not enough laddoos! Every child cannot get even one.")
    print("Amma needs to make",children-laddoos,"more laddoos.")
else:
    each_child=laddoos//children
    left_over=laddoos%children
    print("Each child gets",each_child,"laddoos.")
    if left_over==0:
        print("No laddoos are left. Amma gets none, make more!")
    else:
        print("Laddoos left for Amma :",left_over)
