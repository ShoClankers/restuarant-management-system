import tkinter as tk
from tkinter import ttk, messagebox

class restuarantOrderManagement:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Order Management System")

        self.menu_items = {
            "Fries meal": 2,
            "Lunch meal": 2,
            "Burger meal": 3,
            "Pizza meal": 4,
            "Cheeseburger meal": 2.5,
            "Drinks": 1,
        }

        self.exchange_rate = 16.34

        self.setup_background(root)

        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        ttk.Label(
            frame,
            text="Restaurant Order Management",
            font=("arial", 20, "bold"),
        ).grid(row=0, columnspan=3, padx=10, pady=10)

        self.menu_labels = {}
        self.menu_quantities = {}

        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(
                frame,
                text=f"{item} - (${price})",
                font=("arial", 12),
            )
            label.grid(row=i, column=0, padx=10, pady=5)
            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry
            
        self.currency_var = tk.StringVar()
        ttk.Label(
            frame,
            text="Currency:",
            font=("arial", 12),
        ).grid(
            row=len(self.menu_items) + 1,
            column=0,
            padx=10,
            pady=5,
        )

        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            state="readonly",
            width=18,
            values=("USD", "ZAR")
        )
        currency_dropdown.grid(
            row=len(self.menu_items) + 1,
            column=1,
            padx=10,
            pady=5,
        )
        currency_dropdown.current(0)
        self.currency_var.trace("w", self.update_prices)

        order_button = ttk.Button(
            frame,
            text="Place Order",
            command=self.place_order
        )
        order_button.grid(
            row=len(self.menu_items) + 2,
            columnspan=2,
            padx=10,
            pady=10,
        )

    def setup_background(self, root):
        bg_width, bg_height = 800, 600
        canvas = tk.Canvas(root, width=bg_width, height=bg_height)
        canvas.pack(fill=tk.BOTH, expand=True)

        try:
            original_image = tk.PhotoImage(file="foodback.png")
            background_image = original_image.subsample(
                max(1, original_image.width() // bg_width),
                max(1, original_image.height() // bg_height)
            )
            canvas.create_image(0, 0, anchor=tk.NW, image=background_image)
            canvas.image = background_image
        except Exception:
            canvas.configure(background="#f5f5f5")

    def update_prices(self, *args):
        currency = self.currency_var.get()
        symbol = "R" if currency == "ZAR" else "$"
        rate = self.exchange_rate if currency == "ZAR" else 1

        for item, label in self.menu_labels.items():
            price = self.menu_items[item] * rate
            label.config(text=f"{item} - ({symbol}{price:.2f})")

    def place_order(self):
        total_cost = 0
        order_summary = "Order Summary:\n"
        currency = self.currency_var.get()
        symbol = "R" if currency == "ZAR" else "$"
        rate = self.exchange_rate if currency == "ZAR" else 1

        for item, price in self.menu_items.items():
            quantity_text = self.menu_quantities[item].get().strip()
            if quantity_text.isdigit():
                quantity = int(quantity_text)
                if quantity > 0:
                    unit_price = price * rate
                    cost = unit_price * quantity
                    total_cost += cost
                    order_summary += (
                        f"{item}: {quantity} x {symbol}{unit_price:.2f} = {symbol}{cost:.2f}\n"
                    )

        if total_cost > 0:
            order_summary += f"\nTotal Cost: {symbol}{total_cost:.2f}"
            messagebox.showinfo("Order Placed", order_summary)
        else:
            messagebox.showwarning("No Items", "Please enter any item for your order.")

if __name__ == "__main__":
    root= tk.Tk()
    app = restuarantOrderManagement(root)
    root.geometry("800x600")
    root.mainloop()