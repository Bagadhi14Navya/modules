
#diff between module,package,library
#module: a module in python is a single python file,it consists python#code.
# It typically consisits of functions ,classes and variables that can be used in other python scripts and programs
# exam:matplot.py ,random.py,or mymodule.py

#package: it is a directory containing one or more python modules and an it needs an "py" file
#The __init__.py file can be empty or contain initialization code for the package.
#ex:incude numpy,pandas,or django

#library
#a library can consists of multiple modules and packages ,organized to serve a particular purpose and domain
#ex of libraries such as request,numpy,pandas and matplotlib

#note:
#every python file is saved internally with variable name as __main__ and import is a keyword
#Feature	Module	Package	Library
#Meaning	Single file	Folder of modules	Collection of packages
#Size	Small	Medium	Large
#Example	math.py	numpy folder	NumPy library

'''def greetings(name):
    print("name is",name)'''

'''a=3
b=3
print(a+b)'''

'''details={"id":[1,2,3,4,5],"names":["navya","priya","prasanna"]}'''

'''if __name__=="__main__":
    a=[10,20,30,40]
    #a.append("code")
    a.extend("code")
    print(a)
'''

'''def dummy():
    if __name__=="__main__":
        print("this program is run in script")
    else:
        print("this program is run in module")
dummy()    '''    
        
'''
#math module
import math
print(math.pi)
print(math.log(2,4))
print(math.sin(40))
print(math.cos(35))
print(math.sqrt(4))
print(math.pow(2,2))
print(math.floor(3.9999999999))'''

'''#from keyword to used to import specific functions, variables, or classes from a module.
#from is used to import specific items from a module instead of the whole module.
from math import sqrt,log,pow,pi
print(sqrt(5))
print(log(2,3))
print(pow(2,3))
print(pi)'''

#sys module
'''import sys
print(sys.path)
print(sys.version)'''

#os module
'''import os
print(os.path)
print(os.getcwd())
print(os.listdir())
print(os.mkdir("april12"))
print(os.listdir())'''

#random module
#def: to generate a random number in python ,randint() is used,this function is defined in random module
#python defines a set functions that are used to generate or manipulate random numbers through the random module

'''#randint()
import random
a=random.randint(3,20)
print(a)'''

#random.sample
'''import random
a=random.sample(range(10,20),5)
print(a)'''

#choice()
import random
a=[10,20,30,40,50,"python","java"]
b=random.choice(a)
print(b)
'''while True:
    int(input("enter the roll of dice"))
    import random
    b=random.randint(1,7)
    print(b)

    option=int(input(''choose the option
                1 .Yes
                2 .No''))
    if option=='Yes':
        continue                       
    elif option=='No':
        break
               
    else:
        print("false")
           '''
    
            






