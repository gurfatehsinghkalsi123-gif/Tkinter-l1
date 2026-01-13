import tkinter as tk


def calculate_product():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        result = num1 * num2
        result_label.config(text="Product = " + str(result))
    except:
        result_label.config(text="Please enter valid numbers")


window = tk.Tk()
window.title("Product Calculator")
window.geometry("350x250")

heading = tk.Label(window, text="Multiply Two Numbers", font=("Arial", 16))
heading.pack(pady=10)


label1 = tk.Label(window, text="Enter First Number:")
label1.pack()
entry1 = tk.Entry(window)
entry1.pack()


label2 = tk.Label(window, text="Enter Second Number:")
label2.pack()
entry2 = tk.Entry(window)
entry2.pack()


calc_button = tk.Button(window, text="Calculate Product", command=calculate_product)
calc_button.pack(pady=10)


result_label = tk.Label(window, text="Product = ", font=("Arial", 14))
result_label.pack(pady=10)


window.mainloop()
