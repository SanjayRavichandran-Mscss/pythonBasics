a = True;
print(type(a));

# Data types
#int , str , float , bool

# my_age --> snake case
# MyAge -->pascalcase
# myAge -> camelcase

name,age,dept = "sanjay",22,"M.Sc. Software Systems";
print(name,age,dept);

a=b=c=10;
print(a);
print(b);
print(c);


#tuple unpacking = swaping
num1 =10;
num2=20
num1 = num2;
num2= num1;

#or

num1,num2 = num2,num1;

x=5+10j;
print(x);
print(x.real);
print(x.imag);
print(type(x));#complex

a = True;
b=False;
print(type(a));#bool 
print(type(b));#bool


sentence1 = 'welcome \npython' # python print in next line
print(sentence1);


name='sanjay'
#index = 0 1 2 3 4 5
#index - -6 -5 -4 -3 -2 -1

#name[3]==name[-3]
#name[0]==name[-6]




#slicing
#name[start:end:step]
#step - step specifies how many positions to move forward or backward when selecting characters.
print(name[0:6:2]);#step :move forward directly to the given value of the step , like 2 means it will directly print 2nd value from current index . the character for what we mention in step value  , for example 2 means sna , here first a and j not print



list_names = ['sanjay','akash','aravind']; #mutable
tuple_names = ('dhilip''akash','aravind'); #immutable
#list append & insert
print(list_names.append("fahath"))
print(list_names);

list_names.insert(2,"ashok");
print(list_names)

#if we put only one data inside tuple it is consider as a int or str depends , so minimum two value is required for tuple


#set:
#set not allow dupilcate data
#unordered
#mutable
#indexing not supported


set_number = {1,2,3,4,5,3,4,6,6,7}
print(set_number);
set_number.add(9) #here , we use .add for add value , it will sort the value automatically and display, and if we put double digit means it will check only the first digit,this is called lexicographical order
print(set_number);
set_number.add(50);
print(set_number);
set_number.remove(50);#if we give not existing value to .remove , it will throw the
print(set_number)

set_number1 = {1,2,3,4,5,6,7,}
set_number2 = {5,6,7,8,4,3,9}
print(set_number1,set_number2) # it print both the set separatly
print(set_number1 | set_number2)# it print one set as merged one and without duplicate
print(set_number1 & set_number2)
print(set_number1 - set_number2)


dictionary = {
    'name' : 'sanjay',
    'age':20,
    10:"hi"
    }

print(dictionary); # here in this dictionary , id are name , age ,10  ,it may be any datatype , but should be unique
dictionary["greet"] = "welcome"
print(dictionary)
dictionary["greet"] = "Good Morning"
print(dictionary)
dictionary.pop(10)
print(dictionary)
print(dictionary.keys())
print(dictionary.values())
print(dictionary.items())
#print(range()) #parameters--> start , stop , step
#dictionaries are mutable
#values allow duplicate
#ordered and mutable




#x=10;
#b='0.5'
#print(a+b) # throw error ,because 10 is int and 0.5 is string


x1 = '10';
y1 ='0.5';
print(x1+y1) # 0.5 will append to 10 , so output is 100.5


i = bool(1) #True
j=bool(0) #False
k=bool('')#Empty string so ,False
l=bool("Sanjay")#Character exist so ,True
print(i);
print(j)
print(k)
print(l)



name = "sanjay"
l_name = list(name)
print(l_name) # string to list conversion
#also we can convert list to set , string into tuple


#name = "sanjay12"
#print(int(name)) here value error occurs

name = "10"
print(int(name))

#name = "10.5"
#print(int(name)) her also value error occurs ,because not possible to convert string into float



#Arithmetic operator
# addition
# subtraction
# multiplication
# division /
# floor division //
# modulus %

#for Logical operator only letter like AND ,OR , NOT like that  ,no symbols


age = 18


if age<18:#no bracket and colon must
    #indentation must
    print("Not eligible to vote");
elif age>=18: # for else if , here use elif
    print("eligible to vote");
else:
    print("Invalid Age");

    
    #Conditional Formating
result = "Eligible" if age>=18 else "Not Elilgible"
print(result)


#Looping ->for ,while , for each

#functions

def run():
    return "running"

print(run())

#in Python , overloading not support but overriding supports




def add(*a): # *a is called variable-length positional arguments (*args).
      return sum(a)
print(add(10,20,30))


def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(name="Sanjay", age=22)
#- name="Sanjay" → Keyword argument
#- age=22 → Keyword argument


