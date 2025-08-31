from tkinter import *

# Yeməklərin qiymətləri
food_prices = {
    "Hot Dog": 2.50,
    "Hamburger": 4.00,
    "Cola": 1.20,
    "Tea": 0.80
}

def create_cafe_frame(root):
    frame = Frame(root, bg="#FFFACD", padx=25, pady=25, relief="groove", bd=4)
    frame.pack(side="right", padx=30, pady=30, fill="y")

    Label(frame, text="🍔 Mini-Cafe", font=("Arial", 22, "bold"), bg="#FFFACD").pack(pady=15)

    qty_vars = {}
    check_vars = {}

    for food, price in food_prices.items():
        row = Frame(frame, bg="#FFFACD")
        row.pack(anchor="w", pady=8, fill="x")

        # ✅ Checkbutton
        check_var = IntVar()
        chk = Checkbutton(row, text=f"{food} - {price:.2f} AZN",
                          variable=check_var, font=("Arial", 18, "bold"),
                          bg="#FFFACD", anchor="w")
        chk.pack(side="left", padx=5)

        # 🔢 Miqdar daxil etmək üçün entry
        qty_var = IntVar()
        entry = Entry(row, textvariable=qty_var, font=("Arial", 16),
                      width=6, justify="center")
        entry.pack(side="right", padx=15)

        qty_vars[food] = qty_var
        check_vars[food] = check_var

    return frame, qty_vars, check_vars