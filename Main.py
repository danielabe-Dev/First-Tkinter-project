import tkinter as tk

# Constants
CARS = ["Mclarean", "Ferrari", "Lambo", "Honda", "Toyota", "Hyundai"]
PRICES = {"Mclarean": 900, "Ferrari": 800, "Lambo": 700, "Honda": 400, "Toyota": 300, "Hyundai": 200}
MAX_CARS = 5
EXTRA_LAPS_PRICE = 50  


root = tk.Tk()
root.title("Supercar Experience Calculator")

# Customer details
details = tk.LabelFrame(root, text="Customer details", padx=10, pady=5)
details.pack(padx=15, pady=10, fill="x")

tk.Label(details, text="Name:").grid(row=0, column=0, sticky="w")
# Allows for the client to input their name
name_entry = tk.Entry(details, width=30)
name_entry.grid(row=0, column=1, pady=2)
# Allows for them to input their address
tk.Label(details, text="Address:").grid(row=2, column=0, sticky="w")
Address_entry = tk.Entry(details, width=30)
Address_entry.grid(row=2, column=1, pady=2)
# Allow phone number
tk.Label(details, text="Phone Number:").grid(row=1, column=0, sticky="w")
Phone_Number_entry = tk.Entry(details, width=30)
Phone_Number_entry.grid(row=1, column=1, pady=2)

# Experience options 
options = tk.LabelFrame(root, text="Your experience", padx=10, pady=5)
options.pack(padx=15, pady=5, fill="x")

tk.Label(options, text="Number of cars:").grid(row=0, column=0, sticky="w")
num_cars = tk.Spinbox(options, from_=1, to=MAX_CARS, width=4)
num_cars.grid(row=0, column=1, sticky="w")

# One checkbox per car. Each has its own variable that is 1 when ticked
car_vars = {}
for i, car in enumerate(CARS):
    car_vars[car] = tk.IntVar()
    tk.Checkbutton(options, text=car, variable=car_vars[car]).grid(
        row=i + 1, column=0, columnspan=2, sticky="w"
    )

# Extra laps: created once, in the row below the cars
tk.Label(options, text="Extra Laps").grid(row=len(CARS) + 1, column=0, sticky="w")
Extra_Laps = tk.Spinbox(options, from_=0, to=5, width=4)
Extra_Laps.grid(row=len(CARS) + 1, column=1, sticky="w")

# Result area 
result = tk.Text(root, height=14, width=40)
result.pack(padx=15, pady=10)


def calculate():
    name = name_entry.get()
    cars_wanted = int(num_cars.get())
    laps = int(Extra_Laps.get())
    Address = Address_entry.get()
    Number = Phone_Number_entry.get()

    chosen = []
    for car in CARS:
        if car_vars[car].get() == 1:
            chosen.append(car)

    if len(chosen) != cars_wanted:
        result.delete("1.0", "end")
        result.insert("end", "Number of ticked cars does not match.\n")
        return

    # Costs of cars
    cars_cost = 0
    for car in chosen:
        cars_cost = cars_cost + PRICES[car]

    # Cost of extra laps
    Lap_cost = laps * EXTRA_LAPS_PRICE

    # Total price
    total = cars_cost + Lap_cost

    # Output of given results
    result.delete("1.0", "end")
    result.insert("end", f"Name: {name}\n")
    result.insert("end", f"Address: {Address}\n")
    result.insert("end", f"Phone: {Number}\n")
    result.insert("end", f"Total cars: {len(chosen)}\n")
    result.insert("end", f"Cars chosen: {', '.join(chosen)}\n")

    # Extra laps only show if the customer chose any
    if laps > 0:
        result.insert("end", f"Extra laps: {laps}\n")

    # Breakdown of costs
    result.insert("end", "\nBreakdown\n")
    result.insert("end", f"Cars cost: £{cars_cost:.2f}\n")
    if laps > 0:
        result.insert("end", f"Extra laps cost: £{Lap_cost:.2f}\n")
    result.insert("end", f"TOTAL: £{total:.2f}\n")


tk.Button(root, text="Calculate", command=calculate).pack(pady=(0, 15))

root.mainloop() 
