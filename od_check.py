while True:
   try:
      n=int(input("enter your age: "))
      break
   except ValueError:
      print("invalid, enter a valid answer.")
if n % 2 == 0:
     print("your age is even.")
else:
      print("your age is odd")