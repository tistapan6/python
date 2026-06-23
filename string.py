
#index number for each string
'''num=input(" enter the string")
num1= len(num)
for i in range(0,num1):
    print(i,num[i])'''

# repeat the string without loop
'''string=input(" enter the string")
repeat_string=string*3
print( repeat_string )'''

#identfy there memory location
'''num= input(" enter a string")
num1=id(num)
print(num1)'''

# print name,roll,age usinf format function

 # print your name using string method

'''name=input(" enter your name")
formatted_name="***"+name.strip()+"***"
print(formatted_name)'''
# count the letter in the name
'''friends = []
print("Enter your 10 friends' names:")
for i in range(10):
    name = input(f"Enter the name of friend {i+1}: ").strip()  # Fix: Use f-string for input prompt and strip() correctly
    friends.append(name)

for friend in friends:  
    print("The name '{}' has '{}' letters.".format(friend, len(friend))) '''

    