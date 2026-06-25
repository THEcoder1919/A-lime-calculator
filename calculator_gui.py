from tkinter import *

class CalcButton:
    def make_button(self, frame, display, grid_row, grid_column, width, height, font,fgcolor, bgcolor,activebg, activefg, command=None):
        self.button = Button(frame, text=display, width=width, height=height, font=font,activeforeground=activefg,activebackground=activebg, fg = fgcolor, bg = bgcolor, command=command)
        self.button.grid(row=grid_row, column=grid_column)
    
window = Tk()
window.title('Calculator Program')
window.geometry('500x450')
window.config(bg= "black")

equation_string =""
equation_label = StringVar()
label = Label(window, textvariable=equation_label, font =("Segoe UI", 20), bg = "black", width = 24, height = 2,fg = "lime")
label.pack()

def button_press(num):
    global equation_string
    equation_string += str(num)
    equation_label.set(equation_string)

def equals():
    global equation_string
    try:
        total = str(eval(equation_string))
        equation_label.set(total)
        equation_string = total
    except ZeroDivisionError:
        equation_label.set("Cannot divide by zero")
        
    except SyntaxError:
        equation_label.set("Not possible ,BOY")
        
def clear():
    global equation_string
    equation_string =""
    equation_label.set("")
    

frame = Frame(window)
frame.pack()

CalcButton1 = CalcButton()
CalcButton1.make_button(frame, 1, 0, 0, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(1), activefg="lime", activebg="black")
CalcButton2 = CalcButton()
CalcButton2.make_button(frame, 2, 0, 1, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(2), activefg="lime", activebg="black")
CalcButton3 = CalcButton()
CalcButton3.make_button(frame, 3, 0, 2, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(3), activefg="lime", activebg="black")
CalcButton4 = CalcButton()
CalcButton4.make_button(frame, 4, 1, 0, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(4), activefg="lime", activebg="black")
CalcButton5 = CalcButton()
CalcButton5.make_button(frame, 5, 1, 1, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(5), activefg="lime", activebg="black")
CalcButton6 = CalcButton()
CalcButton6.make_button(frame, 6, 1, 2, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(6), activefg="lime", activebg="black")
CalcButton7 = CalcButton()
CalcButton7.make_button(frame, 7, 2, 0, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(7), activefg="lime", activebg="black")
CalcButton8 = CalcButton()
CalcButton8.make_button(frame, 8, 2, 1, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(8), activefg="lime", activebg="black")
CalcButton9 = CalcButton()
CalcButton9.make_button(frame, 9, 2, 2, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(9), activefg="lime", activebg="black")
CalcButton0 = CalcButton()
CalcButton0.make_button(frame, 0, 3, 0, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press(0), activefg="lime", activebg="black")

PlusButton=CalcButton()
PlusButton.make_button(frame, "+", 0, 3, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press("+"), activefg="lime", activebg="black")
MinusButton=CalcButton()
MinusButton.make_button(frame, "-", 1, 3, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press("-"), activefg="lime", activebg="black")
MultiplyButton=CalcButton()
MultiplyButton.make_button(frame, "*", 2, 3, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press("*"), activefg="lime", activebg="black")
DivideButton=CalcButton()
DivideButton.make_button(frame, "/", 3, 3, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press("/"), activefg="lime", activebg="black")
EqualsButton=CalcButton()
EqualsButton.make_button(frame, "=", 3, 2, 3, 1, ("Segoe UI", 25), "lime", "black", command = equals, activefg="lime", activebg="black")
DecimalButton = CalcButton()
DecimalButton.make_button(frame, ".", 3, 1, 3, 1, ("Segoe UI", 25), "lime", "black", command = lambda: button_press("."), activefg="lime", activebg="black")
ClearButton = Button(frame, text="clear", font=("Segoe UI", 25), bg="black", fg="lime", activeforeground="lime", activebackground="black", command=clear)
ClearButton.grid(row=4, column=0, columnspan=4, sticky="nsew")
window.mainloop()
