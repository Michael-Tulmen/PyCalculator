import tkinter as tk #Calculator button layout
from tkinter import *
from tkinter import ttk
import math


operation_buttons = [
    ['AC','+/-',"%","÷"],
    ['7','8','9','x'],
    ['4','5','6','-'],
    ['1','2','3','+'],
    ['0','.','√','=']
]

right_opertions = ['÷','x','-','+','=']
top_operations = ['AC','+/-','%']

rows=len(operation_buttons) #updates based on how many buttons we make. Operation buttons array is len 5 so currently 5
columns=len(operation_buttons[0]) #index 0 represents the 1st list in the 2D array. Since there are 4 operations on top that is how many COLUMNS there would be

color_blue='#4db4e8'
color_darkerblue='#2a448c'
color_gray='#A1A1A1'
color_darkgray='#676767'
color_mainbutton='#949494'
color_black='#000000'
color_labelgray='#292929'

#Window setup (actual calc GUI)
window = tk.Tk() #creates the calculator biggest window where the others will reside
window.title('Calculator')
window.resizable(False,False) #prevents resizing of the window


frame = tk.Frame(window,bg=color_black)
label = tk.Label(frame,text='0',bg=color_labelgray,fg='white',anchor='e',
                 font=('Arial',48), width=columns)

label.grid(row=0, column=0, columnspan=columns, sticky='nsew') #columnspan makes the label span across all columns

#Iterates through the operation_buttons 2D array and creates buttons based on the values in the array
#What this means is that the buttons will be created in the same order as they are in the array

for row in range(rows):
    for column in range(columns):
        value = operation_buttons[row][column]
        button = tk.Button(frame,text=value, bg=color_mainbutton, font=('Arial',24),
                        width=columns-1, height=1,
                        command=lambda value=value: button_click(value))  

        if value in right_opertions:
            button.config(bg=color_darkgray)
        if value in top_operations:
            button.config(bg=color_darkgray) 
        if value == '=':
            button.config(bg=color_blue, fg='white')     
        button.grid(row=row+1, column=column)



frame.pack(expand=True,fill='both')

#Variable definitions
A = '0'
operator = None
B = None

def clear():
    global A, B, operator
    A = '0'
    operator = None
    B = None

def remove_zero(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def button_click(value):
    global right_opertions, top_operations, label, A, B, operator
    if value in right_opertions:
        if value == '=':
            if A is not None and operator is not None:
                B = label['text']
                numA = float(A)
                numB = float(B)

                if operator == '+':
                    label['text'] = remove_zero(numA + numB)
                elif operator == '-':
                    label['text'] = remove_zero(numA - numB)
                elif operator == 'x':   
                    label['text'] = remove_zero(numA * numB)
                elif operator == '÷':
                    if numB != 0:
                        label['text'] = remove_zero(numA / numB)
                    else:
                        label['text'] = 'ERROR'

                    clear()
        elif value in '+-x÷':#updates the operator value but checks if there is one already pressed
            if operator is None: #this only updates A if there is no operator yet, if there is an operator then it means we are updating B
                A = label['text']
                label['text'] = '0'
                B = '0'

            operator = value
           
    elif value in top_operations:
        if value == 'AC':
            clear()
            label['text'] = '0'
        elif value == '+/-':
            result = float(label['text']) * -1
            label['text'] = remove_zero(result)
        elif value == '%':
            result = float(label['text']) / 100
            label['text'] = remove_zero(result)
    else: #number values or decimal point
        if value == '.':
            if value not in label['text']:
                label['text'] += value
        elif value in "0123456789":
            if label['text'] == '0': #checks if the label text is 0, if so then replaces 0 with whatever value is (button press)
                label['text'] = value
            else:
                label['text'] += value #appends the value to the current label text
        elif value == '√':
            label['text'] = remove_zero(math.sqrt(float(label['text'])))
            

window.mainloop()



