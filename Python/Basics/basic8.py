n = int(input("enter any number : "))
if n<=1:
        print(" not prime ")
else:       
 for i in range(2,n):
   
    if n%i == 0:
        print("not prime")
        break
 else:
  print(" numnber is  prime ")

        
    
  