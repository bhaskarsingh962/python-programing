nums = [1,-2, 3, -4, 5, 6, -7, -8, 9, 10]
posNum = 0;
# for num in nums:  
#   if num > 0 :
#     posNum += 1
# print(posNum)

# for i in range(len(nums)):  
#   if nums[i] > 0 :
#     posNum += 1
# print(posNum)


# q2
# num = int(input("enter a number : "))
# sum = 0;
# for i in range(0, num+1, 2):
#    sum += i

# print(sum)  



#q3
# num = int(input("enter a number : "))
# sum = 0;
# for i in range(1, 11):
#    if i==5: continue
#    print(f"{num} * {i}  = ", num*i)



#reverse
# string = input("enter a name : ")
# reverse_str = ""
# for char in string:
#    reverse_str = char + reverse_str

# print(reverse_str)   



# first not repeating charecter
# string = input("enter a name : ")
# reverse_str = ""
# for char in string:
#   if string.count(char) == 1 :
#      print (char)
#      exit()




# factorial of a number
# num = int(input("enter a number : "))
# fact = 1
# if num == 0 :
#     print(fact)  
#     exit()
# while num > 1:
#     fact *= num
#     num -= 1

# print(fact)    




#enter a valid number
# while 1:
#     num = int(input("enter a number : "))
#     if (num >= 0 and num <= 10) :
#      print(f"you got right {num}")  
#      break
#     else :
#        print("try again")
 


#prime number checker
# num = int(input("Enter a number : "))
# flag = 1
# if num < 1:
#     print("not prime")
# else : 
#     for i in range(2,int(num/2)+1,1):
#       if num % i == 0:
#         flag = 0
#         break

# if flag == 0:
#    print("not prime number")
# else :
#    print("prime number")   



# duplicate in the list
list = [1,2,3,4,5,3,4]
for l in list :
    if(list.count(l) > 1):
        print(l)
        break

