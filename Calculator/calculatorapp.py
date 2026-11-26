import tkinter


# each list is a row
buttonValues = [
["AC","+/-","%","÷"],
["7", "8", "9", "×"],
["4","5","6", "-"],
["1","2","3", "+"],
["0", ".", "√", "="]
]

# operators 
rightSymbols = ["÷", "×", "-", "+", "="]

#function - clearing, positive/negative, percentage
topSymbols = ["AC", "+/-", "%"]

# row and collumn count
rowCount = len(buttonValues) #5
columnCount  = len(buttonValues[0]) #4

# identify color for calculator - save as string
colorGray = '#D4D4D2'
colorBlack = "#000000"
colorDarkGray = "#343434"
colorOrange = '#FF9500'
colorWhite = '#FFFFFF'

## window set-up
window = tkinter.Tk() #creates window
window. title("Calculator")
window.resizable(False,False) #disable resize window

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text = "0", font = ("Arial", 45), background = colorBlack, foreground = colorWhite, anchor= "e", width = columnCount) # anchor keeps number on right side

# insteal of frame.pack - use grid system
# in tkinter left to right refered as west to east
label.grid(row = 0, column = 0, columnspan= columnCount, sticky = "we") # makes anwser box black

#tkinter measure in screen units
for row in range(rowCount):
    for column in range(columnCount):
        value = buttonValues[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30), width=columnCount-1, height=1, command=lambda value=value: buttonClicked(value))        

        if value in topSymbols:
            button.config(foreground= colorBlack, background= colorWhite)
        elif value in rightSymbols:
            button.config(foreground= colorBlack, background = colorWhite)
        else:
            button.config(foreground= colorBlack, background= colorDarkGray)
        
        button.grid(row = row+1, column = column)


frame.pack()

#A+B, A-B, A*B, A/B
A = 0
operator = None
B = None

def clearAll():
    global A, B, operator
    A = 0
    operator = None
    B = None

def removeZero(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)



def buttonClicked(value):
    global rightSymbols, topSymbols, label, A, B, operator # grabs variables outside the function

    if value in rightSymbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label ["text"]
                numA = float(A)
                numB = float(B)


                if operator == "+":
                    label["text"] = removeZero(numA + numB)
                elif operator == "-":
                    label["text"] = removeZero(numA - numB)
                elif operator == "×":
                    label["text"] = removeZero(numA * numB)
                elif operator == "÷": 
                    label["text"] = removeZero(numA / numB)

                clearAll()



        elif value in "+-×÷":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
            operator = value 



    elif value in topSymbols:
        if value == "AC":
            clearAll()
            label["text"] = "0"
        elif value == "+/-":
            result = float(label["text"])* -1
            label["text"] = removeZero(result)
        elif value == "%":
            result = float(label["text"])/100
            label["text"] = removeZero(result)           
   
   
    else: # digits or .
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0": 
                label["text"] = value
            else:
                label["text"] += value
        elif value == "√":
            result = float(label["text"]) ** 0.5
            label["text"] = removeZero(result)                 


#center window
window.update() #updates window with new size dimentsions
windowWidth = window.winfo_width()
windowHeight = window.winfo_height()
screenWidth = window.winfo_screenwidth()
screenHeight = window.winfo_screenheight()

windowX = int((screenWidth/2) - (windowWidth/2))
windowY = int ((screenHeight/2) - (windowHeight/2))

#format "(w)x(h)+(x)+(y)"
window.geometry(f"{windowWidth}x{windowHeight}+{windowX}+{windowY}")

window.mainloop() #keeps window running?? - look it up later
