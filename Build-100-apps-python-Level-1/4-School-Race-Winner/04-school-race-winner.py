print("=== School Race Winner ===")

runner1=input("Enter the name of runner 1 : ")
time1=input("Enter the time taken by "+runner1+" (in seconds) : ")
time1=int(time1)

runner2=input("Enter the name of runner 2 : ")
time2=input("Enter the time taken by "+runner2+" (in seconds) : ")
time2=int(time2)

runner3=input("Enter the name of runner 3 : ")
time3=input("Enter the time taken by "+runner3+" (in seconds) : ")
time3=int(time3)

print()
print("--- Race Results ---")
print(runner1,":",time1,"seconds")
print(runner2,":",time2,"seconds")
print(runner3,":",time3,"seconds")
print()

if time1<time2 and time1<time3:
    print("Gold medal goes to",runner1,"with",time1,"seconds!")
elif time2<time1 and time2<time3:
    print("Gold medal goes to",runner2,"with",time2,"seconds!")
elif time3<time1 and time3<time2:
    print("Gold medal goes to",runner3,"with",time3,"seconds!")
elif time1==time2 and time2==time3:
    print("Wow! All three runners finished together in",time1,"seconds. Everyone gets a gold medal!")
elif time1==time2:
    print("It's a tie!",runner1,"and",runner2,"share the gold medal with",time1,"seconds!")
elif time1==time3:
    print("It's a tie!",runner1,"and",runner3,"share the gold medal with",time1,"seconds!")
else:
    print("It's a tie!",runner2,"and",runner3,"share the gold medal with",time2,"seconds!")
