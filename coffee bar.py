import tkinter as tk
from tkinter import messagebox, filedialog

# Prices
menu = {
    "Drinks": {
        "Espresso": 200,
        "Latte": 250,
        "Cappuccino": 270,
        "Black Coffee": 180,
        "Tea": 150
    },
    "Snacks": {
        "Croissant": 120,
        "Muffin": 100,
        "Sandwich": 180,
        "Donut": 90
    }
}

order = []
history = []
dark_mode = False

# Add item
def add_to_order(item, category):
    order.append((item, category))
    update_receipt()

# Update receipt
def update_receipt():
    receipt_text.delete('1.0', tk.END)
    total = 0
    for item, category in order:
        price = menu[category][item]
        receipt_text.insert(tk.END, f"{item} - Rs.{price}\n")
        total += price
    receipt_text.insert(tk.END, f"\nTotal: Rs.{total}")

# Clear order
def clear_order():
    global order
    if order:
        history.append(order.copy())
        order.clear()
        receipt_text.delete('1.0', tk.END)

# Export order
def export_order():
    if not order:
        messagebox.showinfo("Empty Order", "No items to export.")
        return
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
    if file_path:
        total = 0
        with open(file_path, "w") as f:
            f.write("Python Coffee Shop - Bill\n\n")
            for item, category in order:
                price = menu[category][item]
                f.write(f"{item} - Rs.{price}\n")
                total += price
            f.write(f"\nTotal: Rs.{total}\n")
        messagebox.showinfo("Success", f"Order saved to:\n{file_path}")

# Toggle theme
def toggle_theme():
    global dark_mode
    dark_mode = not dark_mode
    bg = "#333" if dark_mode else "#f5f5dc"
    fg = "white" if dark_mode else "black"
    root.config(bg=bg)
    header.config(bg=bg, fg=fg)
    receipt_label.config(bg=bg, fg=fg)
    for widget in root.winfo_children():
        if isinstance(widget, tk.Button):
            widget.config(bg="#555" if dark_mode else "#dcdcdc", fg=fg)
    receipt_text.config(bg="black" if dark_mode else "white", fg="white" if dark_mode else "black")

# Show order history
def show_history():
    if not history:
        messagebox.showinfo("History", "No past orders.")
        return
    history_win = tk.Toplevel(root)
    history_win.title("Order History")
    history_win.geometry("300x300")
    history_text = tk.Text(history_win)
    history_text.pack(expand=True, fill="both")
    for i, past_order in enumerate(history, start=1):
        history_text.insert(tk.END, f"Order {i}:\n")
        total = 0
        for item, category in past_order:
            price = menu[category][item]
            history_text.insert(tk.END, f"  {item} - Rs.{price}\n")
            total += price
        history_text.insert(tk.END, f"  Total: Rs.{total}\n\n")

# GUI Setup
root = tk.Tk()
root.title("☕ Coffee Shop GUI")
root.geometry("500x600")
root.config(bg="#f5f5dc")

header = tk.Label(root, text="Welcome to Coffee Shop", font=("Arial", 16, "bold"), bg="#f5f5dc")
header.pack(pady=10)

# Create buttons for drinks and snacks
for category in menu:
    section = tk.Label(root, text=category, font=("Arial", 14, "underline"), bg="#e1dcf5")
    section.pack(pady=5)
    for item in menu[category]:
        btn = tk.Button(root, text=f"{item} - Rs.{menu[category][item]}", font=("Arial", 12),
                        command=lambda i=item, c=category: add_to_order(i, c), width=30, bg="#dcdcdc")
        btn.pack(pady=1)

# Receipt section
receipt_label = tk.Label(root, text="Your Order", font=("Arial", 14, "bold"), bg="#f5f5dc")
receipt_label.pack(pady=10)

receipt_text = tk.Text(root, height=10, width=40, font=("Courier", 10))
receipt_text.pack()

# Buttons at bottom
btn_frame = tk.Frame(root, bg="#f5f5dc")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Clear Order", command=clear_order, bg="tomato", fg="white", font=("Arial", 12)).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Export Bill", command=export_order, bg="seagreen", fg="white", font=("Arial", 12)).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Toggle Theme", command=toggle_theme, bg="gray", fg="white", font=("Arial", 12)).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="View History", command=show_history, bg="navy", fg="white", font=("Arial", 12)).grid(row=0, column=3, padx=5)

# Run the app
root.mainloop()
