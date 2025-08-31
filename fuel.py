from tkinter import *
from tkinter import ttk

# Benzin qiymətləri
fuel_prices = {
    "92": 1.40,
    "95": 1.60,
    "Premium": 2.00
}

def create_fuel_frame(root):
    frame = Frame(root, bd=3, relief="groove", bg="#E6E6FA", padx=30, pady=30)
    frame.pack(side="left", padx=40, pady=30, fill="y")

    # Başlıq
    Label(frame, text="⛽ Fuel Station", font=("Arial", 26, "bold"), bg="#E6E6FA").pack(pady=15)

    # Petrol seçimi
    Label(frame, text="Petrol:", font=("Arial", 20, "bold"), bg="#E6E6FA").pack(anchor="w", pady=5)
    fuel_var = StringVar(value="92")
    fuel_box = ttk.Combobox(frame, textvariable=fuel_var, values=list(fuel_prices.keys()), state="readonly",
                            font=("Arial", 18), width=12)
    fuel_box.pack(pady=8)

    # Qiymət
    Label(frame, text="Price:", font=("Arial", 20, "bold"), bg="#E6E6FA").pack(anchor="w", pady=5)
    price_label = Label(frame, text=f"{fuel_prices['92']} AZN", font=("Arial", 18, "bold"),
                        fg="blue", bg="#E6E6FA")
    price_label.pack(pady=8)

    # Miqdar (litrlə)
    Label(frame, text="Quantity (L):", font=("Arial", 20, "bold"), bg="#E6E6FA").pack(anchor="w", pady=5)
    quantity_var = IntVar(value=0)
    quantity_entry = Entry(frame, textvariable=quantity_var, font=("Arial", 18), width=10, justify="center")
    quantity_entry.pack(pady=8)

    # To pay label (yalnız Fuel üçün)
    Label(frame, text="To pay (Fuel):", font=("Arial", 20, "bold"), bg="#E6E6FA").pack(pady=15)

    # Event – qiymət avtomatik dəyişsin
    def update_price(event=None):
        selected = fuel_var.get()
        price_label.config(text=f"{fuel_prices[selected]} AZN")

    fuel_box.bind("<<ComboboxSelected>>", update_price)

    return frame, fuel_var, quantity_var