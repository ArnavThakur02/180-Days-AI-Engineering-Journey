contact ={}
while(True):
   print("choose any of 1 them 1.ADD 2. SEARCH 3.DELETE 4.EXIT")
   choice = int(input("Enter a Number:"))
   if choice == 1 :
    name=input("enter name")
    number = input("enter a number")
    contact[name] =number
    print("saved")
   elif choice == 2:
    name = input("enter name to search")
    if name in contact:
      print(name,":",contact[name])
    else:
      print("not found")
   elif choice == 3:
    name = input("enter name:")
    if name in contact:
      del contact[name]
    else:
      print("not found")
   elif choice == 4:
    break
   else:
     print("choose between 1 to 4")
   


   
