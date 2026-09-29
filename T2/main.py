# IMPORTS AND STUFF ================================
import tkinter as tk
import modules

root = tk.Tk()

# INITIAL SETUP ===================================

# --- • specific modules • ---
def c_print (txt, y, x):
    modules.c_print(root, txt, x, y)


c_print("First Name", 0, 0)
c_print("Last Name", 1, 0)

entry1 = tk.Entry(root)
entry2 = tk.Entry(root)

entry1.grid(row=0, column=1)
entry2.grid(row=1, column=1)

tk.Label(root, text="HEH??").grid(row=4, column=1)

root.mainloop()
