from tkinter import *
import ast

root = Tk()
root.title("Calculator")
root.config(bg='lightskyblue')
root.attributes('-transparentcolor', 'white')

i = 0
def get_number(num):
    global i
    display.insert(i, num)
    i+=1

def get_operation(operator):
    global i
    length = len(operator)
    display.insert(i, operator)
    i +=length

def clear_all():
    display.delete(0,END)

def calculate():
    entire_string = display.get()
    try:
        node = ast.parse(entire_string, mode= 'eval')
        result = eval(compile(node, '<string>', 'eval'))
        clear_all()
        display.insert(0,result)
    except Exception:
        clear_all()
        display.insert(0, "Error")

def undo():
    entire_string = display.get()
    if len(entire_string):
        new_string = entire_string[:-1]
        clear_all()
        display.insert(0, new_string)
    else:
        clear_all()
        display.insert(0, '')

display = Entry(root, width= 30, font= ('Lucida Console', 25), bg='honeydew', fg='blue')
display.grid(row=1, columnspan=6)

numbers =[1,2,3,4,5,6,7,8,9]
counter = 0
for x in range(3):
    for y in range(3):
        button_text = numbers[counter]
        button = Button(root, text=button_text, width= 5, font= ('Lucida Console', 15),bd=5, bg='grey', fg= 'white', relief= 'groove', activebackground= 'green', command= lambda text = button_text: get_number(text))
        button.grid(row=x+2, column=y)
        counter+=1

button = Button(root, text= '0', width=5, font= ('Lucida Console', 15), bd=5, bg= 'grey',fg = 'white', relief='groove', activebackground='green', command= lambda : get_number(0))
button.grid(row=5, column=0)

count = 0
operations = ['+', '-', '/', '*', '*3.14', '%', '**', '**2', '*-1', '^']
for x in range(5): 
    for y in range(2):
        if count < len(operations):
            button = Button(root, text= operations[count],  width=5, font= ('Lucida Console', 15), bd=5, bg= 'steelblue',fg = 'white', relief='groove', activebackground='green', command = lambda text = operations[count]: get_operation(text))
            count+=1
            button.grid(row=x + 2, column = y +3)

Button(root, text= '00', width=5, font= ('Lucida Console', 15), bd=5, bg= 'grey',fg = 'white', relief='groove', activebackground='green').grid(row=5, column=1)
Button(root, text= '.', width=5, font= ('Lucida Console', 15), bd=5, bg= 'grey',fg = 'white', relief='groove', activebackground='green').grid(row=5, column=2)
Button(root, text= 'AC', width=5, font= ('Lucida Console', 15), bd=5, bg= 'steelblue',fg = 'white', relief='groove', activebackground='green', command= clear_all).grid(row=6, column=0)
Button(root, text= 'X', width=5, font= ('Lucida Console', 15), bd=5, bg= 'steelblue',fg = 'white', relief='groove', activebackground='green', command = undo).grid(row=6, column=1)
Button(root, text= '=', width=5, font= ('Lucida Console', 15), bd=5, bg= 'coral',fg = 'white', relief='groove', activebackground='green', command= calculate).grid(row=6, column=2)

#Button(root, text= 'AC', width=3, height=2, command = lambda : undo()).grid(row=5, column=4)
root.mainloop()