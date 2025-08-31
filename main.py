from tkinter import *
from fuel import create_fuel_frame, fuel_prices
from cafe import create_cafe_frame, food_prices

root = Tk()
root.title("BestOil")
root.geometry("1100x700")
root.configure(bg="#F5F5DC")

# ----------------- FUEL -----------------
fuel_frame, fuel_var, quantity_var = create_fuel_frame(root)

# ----------------- CAFE -----------------
cafe_frame, qty_vars, check_vars = create_cafe_frame(root)

# ----------------- PAYMENT FRAMES -----------------
pay_frame = Frame(root, bg="#F5F5DC")
pay_frame.pack(pady=25)

fuel_label_title = Label(pay_frame, text="To pay (Fuel):", bg="#F5F5DC", font=("Arial", 18, "bold"))
fuel_label_title.pack(side="left", padx=10)

fuel_pay_label = Label(pay_frame, text="0.00 AZN", font=("Arial", 18, "bold"), fg="blue", bg="#F5F5DC")
fuel_pay_label.pack(side="left", padx=20)

cafe_label_title = Label(pay_frame, text="To pay (Cafe):", bg="#F5F5DC", font=("Arial", 18, "bold"))
cafe_label_title.pack(side="left", padx=10)

cafe_pay_label = Label(pay_frame, text="0.00 AZN", font=("Arial", 18, "bold"), fg="blue", bg="#F5F5DC")
cafe_pay_label.pack(side="left", padx=20)

# ----------------- TOTAL -----------------
total_frame = Frame(root, bg="#F5F5DC")
total_frame.pack(pady=25)

Label(total_frame, text="TOTAL to pay:", bg="#F5F5DC", font=("Arial", 22, "bold")).pack(side="left", padx=10)
total_label = Label(total_frame, text="0.00 AZN", font=("Arial", 26, "bold"), fg="red", bg="#F5F5DC")
total_label.pack(side="left", padx=10)

# ----------------- FUNCTIONS -----------------
def calculate_all():
    # Fuel hesabı
    try:
        fuel_total = fuel_prices[fuel_var.get()] * quantity_var.get()
    except:
        fuel_total = 0
    fuel_pay_label.config(text=f"{fuel_total:.2f} AZN")

    # Cafe hesabı (yalnız seçilənlər)
    cafe_total = 0
    for food, qty_var in qty_vars.items():
        if check_vars[food].get() == 1:  # seçilibsə
            cafe_total += food_prices[food] * qty_var.get()
    cafe_pay_label.config(text=f"{cafe_total:.2f} AZN")

    # TOTAL
    total_label.config(text=f"{fuel_total + cafe_total:.2f} AZN")

def reset_all():
    # Fuel sıfırlama
    fuel_var.set("92")          # default seçilən benzin
    quantity_var.set(0)
    fuel_pay_label.config(text="0.00 AZN")

    # Cafe sıfırlama
    for food in qty_vars:
        qty_vars[food].set(0)
        check_vars[food].set(0)
    cafe_pay_label.config(text="0.00 AZN")

    # Total sıfırlama
    total_label.config(text="0.00 AZN")

# ----------------- BUTTONS -----------------
btn_frame = Frame(root, bg="#F5F5DC")
btn_frame.pack(pady=25)

calc_btn = Button(btn_frame, text="CALCULATE", command=calculate_all,
                  font=("Arial", 18, "bold"), bg="green", fg="white", width=20, height=2)
calc_btn.pack(side="left", padx=20)

reset_btn = Button(btn_frame, text="RESET", command=reset_all,
                   font=("Arial", 18, "bold"), bg="red", fg="white", width=20, height=2)
reset_btn.pack(side="left", padx=20)

root.mainloop()