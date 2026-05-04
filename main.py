import tkinter as tk
from tkinter import messagebox
from models import Client, RoomService, EquipmentService, ConsultancyService 

# Function to save errors in app_log.txt
def save_log(message):
    with open("app_log.txt", "a") as f:
        f.write(f"LOG ENTRY: {message}\n")

# Logic to process the form
def process_form():
    try:
        name = entry_name.get()
        val_str = entry_value.get()
        service_selected = service_var.get()

        if not name or not val_str:
            raise ValueError("Empty fields detected")

        quantity = int(val_str)
        
        # The program decides the type of service here
        if "Room" in service_selected:
            # Calculation based on hours
            my_service = RoomService(50, quantity)
        elif "Equipment" in service_selected:
            # Calculation based on days
            my_service = EquipmentService(30, quantity)
        else:
            # Calculation based on sessions
            my_service = ConsultancyService(100, quantity)

        total = my_service.calculate_total()
        messagebox.showinfo("SUCCESS", f"Client: {name}\nService: {service_selected}\nTotal Cost: ${total}")

    except ValueError: # Input validation ensures the user enters numeric data only
        save_log("User entered non-numeric value or empty field")
        messagebox.showerror("INPUT ERROR", "Please enter a valid number for the quantity")
    except Exception as e:
        save_log(str(e))
        messagebox.showerror("SYSTEM ERROR", "Something went wrong during processing")

# design
root = tk.Tk()
root.title("Software FJ - Cyber Management")
root.geometry("450x600")
root.configure(bg="#1a1a2e")

# Title
tk.Label(root, text="SOFTWARE FJ SYSTEM", font=("Courier New", 20, "bold"), 
         bg="#1a1a2e", fg="#e94560").pack(pady=30)

# Main Container
main_frame = tk.Frame(root, bg="#16213e", padx=25, pady=25, highlightbackground="#0f3460", highlightthickness=3)
main_frame.pack(pady=10, padx=30, fill="both")

label_style = {"bg": "#16213e", "fg": "#4cc9f0", "font": ("Arial", 10, "bold")}

# Name
tk.Label(main_frame, text="CLIENT NAME:", **label_style).pack(anchor="w")
entry_name = tk.Entry(main_frame, font=("Arial", 12), bg="#0f3460", fg="white", borderwidth=0)
entry_name.pack(fill="x", pady=(5, 15))

# Service Selection
tk.Label(main_frame, text="SELECT SERVICE TYPE:", **label_style).pack(anchor="w")
service_options = ["Room Reservation (Hours)", "Equipment Rental (Days)", "Consultancy (Sessions)"]
service_var = tk.StringVar(root)
service_var.set(service_options[0])

menu = tk.OptionMenu(main_frame, service_var, *service_options)
menu.config(bg="#480ca8", fg="white", font=("Arial", 10, "bold"), borderwidth=0)
menu["menu"].config(bg="#480ca8", fg="white")
menu.pack(fill="x", pady=(5, 15))

# Quantity
tk.Label(main_frame, text="QUANTITY (NUMBER):", **label_style).pack(anchor="w")
entry_value = tk.Entry(main_frame, font=("Arial", 12), bg="#0f3460", fg="white", borderwidth=0)
entry_value.pack(fill="x", pady=(5, 5))

# Help text for the user
tk.Label(main_frame, text="*Enter hours, days or sessions as selected above", 
         bg="#16213e", fg="#7f8c8d", font=("Arial", 8, "italic")).pack(anchor="w", pady=(0, 15))

# Submit Button
submit_btn = tk.Button(root, text="PROCESS RESERVATION", command=process_form, 
bg="#4cc9f0", fg="#1a1a2e", font=("Arial", 12, "bold"), 
 activebackground="#4361ee", borderwidth=0, cursor="hand2")
submit_btn.pack(pady=30, ipadx=20, ipady=10)



root.mainloop()