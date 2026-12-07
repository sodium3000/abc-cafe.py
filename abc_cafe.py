total=0
n=0
while n!=6:
  print('''
            ...ABC CAFE...

      1.TEA-----25rs
      2.COFFEE-----25rs
      3.GHEE ROAST-----70rs
      4.FRENCH FRIES-----50rs
      5.BUDDY COMBO-----150rs
      6.ORDER OVER PROVIDE THE BILL''')
  n=int(input("enter the item number:"))
  if n==1:
    qty=int(input("Enter the quantity:"))
    i1=qty*25
    print("the total cost is",i1)
    total=total+i1
  elif n==2:
    qty=int(input("Enter the quantity:"))
    I2=qty*25
    print("the total cost is",I2)
    total=total+I2
  elif n==3:
    qty=int(input("Enter the quantity:"))
    i3=qty*70
    print("the total cost is",i3)
    total=total+i3
  elif n==4:
    qty=int(input("Enter the quantity:"))
    i4=qty*50
    print("the total cost is",i4)
    total=total+i4
  elif n==5:
    qty=int(input("Enter the quantity:"))
    i5=qty*150
    print("the total cost is",i5)
    total=total+i5
  elif n==6:
    print("your total bill is",total)
  else:
    print("OUT OF STOCK...!!!")
