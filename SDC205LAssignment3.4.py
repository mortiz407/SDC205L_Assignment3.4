#Getting information to get the date and time
from datetime import datetime
#Dispaly the menu options
#this is a dictionary like menu
#with number on how to find the item and text or description of the item
menu = {
    "1": "Temperature",
    "2": "Weight",
    "3": "Rain Amount"}
def convertData(value, pick):
    #Function check which type of conversion to do
    if pick == "1":
        #From F to C
        total = (value - 32) * 5/9
        unit = "C"
    elif pick == "2":
        #From lbs to Kg
        total = value / 2.205
        unit = "Kg"
    elif pick == "3":
        #in to cm
        total = value * 2.54
        unit = "cm"
    return total, unit
def getInput():
    #Asking user for the number of entries
    enter = int(input("How many enteries are you inputting? "))
    for i in range(enter):
        #asking user to input a date
        Date = input("Enter a date: ")
        #for loop
        #the .items lets us get the number and text from our menu
        #a= number and b = text
        for a, b in menu.items():
            print(f'{a}. {b}')
        #Asking user to pick the type of data they which to input
        pick = input("Enter a number for the type of data you are entering: ")
        if pick  == "1":
            #Tempature convertion
            x = float(input("Enter the hightest temp for the inputted date: "))
        elif pick == "2":
            #Wieght convertion
            x = float(input("Enter the wieght in pounds for the inputted date: "))
        elif pick == "3":
            #Rain amount convertion
            x = float(input("Enter the rain amount in inches for the inputted date: "))
        #Call covertData() function to convert the values
        convert_x, convert_unit = convertData(x, pick)
        #Display when the inputed data was saved
        print(f'The following was saved at {datetime.now()}')
        #Display the data reslut 
        print(f'{Date},{x},{convert_x}')
#Display application name
print("ManOrt0727's Excel Spreadsheet Automation Menu")
#Dispaly the menu options
#this is a dictionary like menu
#with number on how to find the item and text or description of the item
menu2 = {
    "1": "Input Data",
    "2": "View Current Data",
    "3": "Generate Report"}
#for loop
#the .items lets us get the number and text from our menu
#n= number and t = text
for n, t in menu2.items():
    #dispalys it together so user can see "1. Input Data"
    print(f'{n}. {t}')
#Asking user to enter their option
user_input = input("Enter a number: ")
#if the user input a number from the menu it will display the message
if user_input == "1":
    print(f'You selected {menu2["1"]} at {datetime.now()}')
    getInput()
#if the user input a number that is not in the menu they will get this instead
else:
    print("Error: invalid choice selected")
