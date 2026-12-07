import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

from database import get_connection



RED = "#C62828"
DARK_RED = "#8E0000"
WHITE = "#FFFFFF"
LIGHT = "#F5F5F5"
TEXT = "#333333"
GREEN = "#2E7D32"
YELLOW = "#F9A825"



root = tk.Tk()
root.title("Blood Bridge")
root.geometry("900x600")
root.configure(bg=LIGHT)



def donor_registration():

    donor_window = tk.Toplevel(root)
    donor_window.title("Donor Registration")
    donor_window.geometry("500x700")
    donor_window.configure(bg=LIGHT)

    tk.Label(
        donor_window,
        text="🩸 Donor Registration",
        font=("Arial", 22, "bold"),
        bg=LIGHT,
        fg=RED
    ).pack(pady=20)

    fields = {}

    field_names = [
        "Name",
        "Age",
        "Gender",
        "Blood Group",
        "Phone",
        "Email",
        "City",
        "Address"
    ]

    for field in field_names:

        tk.Label(
            donor_window,
            text=field,
            font=("Arial", 12),
            bg=LIGHT,
            fg=TEXT
        ).pack()

        entry = tk.Entry(
            donor_window,
            font=("Arial", 12),
            width=35
        )
        entry.pack(pady=5)

        fields[field] = entry

    def save_donor():

        name = fields["Name"].get().strip()
        age = fields["Age"].get().strip()
        gender = fields["Gender"].get().strip()
        blood_group = fields["Blood Group"].get().strip().upper()
        phone = fields["Phone"].get().strip()
        email = fields["Email"].get().strip()
        city = fields["City"].get().strip()
        address = fields["Address"].get().strip()

        if not name or not age or not blood_group or not phone:
            messagebox.showwarning(
                "Missing Information",
                "Please fill Name, Age, Blood Group and Phone."
            )
            return

        try:
            age = int(age)
        except ValueError:
            messagebox.showwarning(
                "Invalid Age",
                "Please enter a valid age."
            )
            return

        valid_groups = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

        if blood_group not in valid_groups:
            messagebox.showwarning(
                "Invalid Blood Group",
                "Enter a valid blood group."
            )
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            INSERT INTO donors
            (name, age, gender, blood_group, phone, email, city, address)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """

            values = (name, age, gender, blood_group, phone, email, city, address)

            cursor.execute(query, values)
            conn.commit()

            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Donor registered successfully!")
            donor_window.destroy()

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    tk.Button(
        donor_window,
        text="REGISTER DONOR",
        font=("Arial", 13, "bold"),
        bg=RED,
        fg=WHITE,
        activebackground=DARK_RED,
        activeforeground=WHITE,
        width=25,
        height=2,
        bd=0,
        cursor="hand2",
        command=save_donor
    ).pack(pady=20)




def search_donor():

    search_window = tk.Toplevel(root)
    search_window.title("Search Donor")
    search_window.geometry("750x600")
    search_window.configure(bg=LIGHT)

    tk.Label(
        search_window,
        text="🔍 Search Blood Donor",
        font=("Arial", 22, "bold"),
        bg=LIGHT,
        fg=RED
    ).pack(pady=20)

    search_frame = tk.Frame(search_window, bg=LIGHT)
    search_frame.pack(pady=10)

    tk.Label(
        search_frame,
        text="Blood Group:",
        font=("Arial", 12, "bold"),
        bg=LIGHT
    ).grid(row=0, column=0, padx=10)

    blood_search = tk.Entry(search_frame, font=("Arial", 12), width=15)
    blood_search.grid(row=0, column=1, padx=10)

    tk.Label(
        search_frame,
        text="City:",
        font=("Arial", 12, "bold"),
        bg=LIGHT
    ).grid(row=0, column=2, padx=10)

    city_search = tk.Entry(search_frame, font=("Arial", 12), width=15)
    city_search.grid(row=0, column=3, padx=10)

    results_frame = tk.Frame(search_window, bg=WHITE, bd=1, relief="solid")
    results_frame.pack(fill="both", expand=True, padx=30, pady=20)

    def perform_search():

        for widget in results_frame.winfo_children():
            widget.destroy()

        blood_group = blood_search.get().strip().upper()
        city = city_search.get().strip()

        if not blood_group or not city:
            messagebox.showwarning("Search", "Please enter Blood Group and City.")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            SELECT donor_id, name, age, gender, blood_group, phone, email, city, address
            FROM donors
            WHERE blood_group = %s
            AND city = %s
            AND availability = 'Available'
            """

            cursor.execute(query, (blood_group, city))
            donors = cursor.fetchall()

            cursor.close()
            conn.close()

            if not donors:
                tk.Label(
                    results_frame,
                    text="❌ No available donor found.",
                    font=("Arial", 16, "bold"),
                    bg=WHITE,
                    fg=RED
                ).pack(pady=50)
                return

            tk.Label(
                results_frame,
                text=f"Found {len(donors)} donor(s)",
                font=("Arial", 15, "bold"),
                bg=WHITE,
                fg=GREEN
            ).pack(pady=10)

            for donor in donors:

                card = tk.Frame(results_frame, bg="#FAFAFA", bd=1, relief="solid")
                card.pack(fill="x", padx=20, pady=8)

                tk.Label(
                    card,
                    text=f"🩸 {donor[1]}",
                    font=("Arial", 15, "bold"),
                    bg="#FAFAFA",
                    fg=RED
                ).pack(anchor="w", padx=15, pady=5)

                tk.Label(
                    card,
                    text=f"Blood Group: {donor[4]}   |   Age: {donor[2]}   |   Gender: {donor[3]}",
                    font=("Arial", 11),
                    bg="#FAFAFA"
                ).pack(anchor="w", padx=15)

                tk.Label(
                    card,
                    text=f"📞 Phone: {donor[5]}",
                    font=("Arial", 11),
                    bg="#FAFAFA"
                ).pack(anchor="w", padx=15)

                tk.Label(
                    card,
                    text=f"📧 Email: {donor[6]}",
                    font=("Arial", 11),
                    bg="#FAFAFA"
                ).pack(anchor="w", padx=15)

                tk.Label(
                    card,
                    text=f"📍 {donor[7]} - {donor[8]}",
                    font=("Arial", 11),
                    bg="#FAFAFA"
                ).pack(anchor="w", padx=15, pady=(0, 8))

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    tk.Button(
        search_window,
        text="SEARCH DONOR",
        font=("Arial", 12, "bold"),
        bg=RED,
        fg=WHITE,
        activebackground=DARK_RED,
        activeforeground=WHITE,
        width=20,
        height=2,
        bd=0,
        cursor="hand2",
        command=perform_search
    ).pack(pady=5)



def blood_request():

    request_window = tk.Toplevel(root)
    request_window.title("Blood Request")
    request_window.geometry("650x750")
    request_window.configure(bg=LIGHT)

    tk.Label(
        request_window,
        text="🏥 Blood Request",
        font=("Arial", 22, "bold"),
        bg=LIGHT,
        fg=RED
    ).pack(pady=20)

    fields = {}

    field_names = [
        "Patient Name",
        "Hospital Name",
        "Blood Group",
        "Units Required",
        "Contact Number",
        "City"
    ]

    for field in field_names:

        tk.Label(
            request_window,
            text=field,
            font=("Arial", 12),
            bg=LIGHT,
            fg=TEXT
        ).pack()

        entry = tk.Entry(request_window, font=("Arial", 12), width=38)
        entry.pack(pady=5)

        fields[field] = entry

    # Urgency

    tk.Label(
        request_window,
        text="Urgency",
        font=("Arial", 12),
        bg=LIGHT,
        fg=TEXT
    ).pack(pady=(10, 0))

    urgency_var = tk.StringVar()
    urgency_var.set("Normal")

    urgency_menu = tk.OptionMenu(request_window, urgency_var, "Normal", "Urgent")
    urgency_menu.config(font=("Arial", 11), width=30)
    urgency_menu.pack(pady=5)


    tk.Label(
        request_window,
        text="Submitted Requests",
        font=("Arial", 14, "bold"),
        bg=LIGHT,
        fg=RED
    ).pack(pady=(15, 5))

    requests_frame = tk.Frame(request_window, bg=WHITE)
    requests_frame.pack(fill="both", expand=True, padx=20, pady=5)

    def show_requests():

        for widget in requests_frame.winfo_children():
            widget.destroy()

        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT patient_name, hospital_name, blood_group,
                       units_required, city, urgency, request_status
                FROM blood_requests
            """)

            requests = cursor.fetchall()

            cursor.close()
            conn.close()

            headers = ["Patient", "Hospital", "Blood", "Units", "City", "Urgency", "Status"]

            for col, header in enumerate(headers):
                tk.Label(
                    requests_frame,
                    text=header,
                    font=("Arial", 10, "bold"),
                    bg=RED,
                    fg=WHITE,
                    width=13
                ).grid(row=0, column=col, padx=1, pady=1)

            if not requests:
                tk.Label(
                    requests_frame,
                    text="No requests submitted yet.",
                    font=("Arial", 11),
                    bg=WHITE,
                    fg=TEXT
                ).grid(row=1, column=0, columnspan=len(headers), pady=15)
                return

            for row, request in enumerate(requests, start=1):
                for col, value in enumerate(request):
                    tk.Label(
                        requests_frame,
                        text=str(value),
                        font=("Arial", 10),
                        bg=WHITE,
                        fg=RED if col == 6 else TEXT,
                        width=13
                    ).grid(row=row, column=col, padx=1, pady=3)

        except Exception as e:
            messagebox.showerror("Database Error", str(e))



    def submit_request():

        patient_name = fields["Patient Name"].get().strip()
        hospital_name = fields["Hospital Name"].get().strip()
        blood_group = fields["Blood Group"].get().strip().upper()
        units_required = fields["Units Required"].get().strip()
        contact_number = fields["Contact Number"].get().strip()
        city = fields["City"].get().strip()
        urgency = urgency_var.get()

        if (
            not patient_name
            or not hospital_name
            or not blood_group
            or not units_required
            or not contact_number
            or not city
        ):
            messagebox.showwarning("Missing Information", "Please fill all fields.")
            return

        valid_groups = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

        if blood_group not in valid_groups:
            messagebox.showwarning("Invalid Blood Group", "Enter a valid blood group.")
            return

        try:
            units_required = int(units_required)
            if units_required <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid Units", "Units must be a positive number.")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
            INSERT INTO blood_requests
            (patient_name, hospital_name, blood_group, units_required,
             contact_number, city, urgency, request_status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """

            values = (
                patient_name,
                hospital_name,
                blood_group,
                units_required,
                contact_number,
                city,
                urgency,
                "Pending"
            )

            cursor.execute(query, values)
            conn.commit()

            cursor.close()
            conn.close()

            messagebox.showinfo(
                "Request Submitted",
                "Blood request submitted successfully!\n\nRequest Status: Pending"
            )

            for entry in fields.values():
                entry.delete(0, tk.END)
            urgency_var.set("Normal")

            # Refresh the requests table instead of closing the window,
            # so the user can see their new request right away.
            show_requests()

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    tk.Button(
        request_window,
        text="SUBMIT BLOOD REQUEST",
        font=("Arial", 13, "bold"),
        bg=RED,
        fg=WHITE,
        activebackground=DARK_RED,
        activeforeground=WHITE,
        width=28,
        height=2,
        bd=0,
        cursor="hand2",
        command=submit_request
    ).pack(pady=20)

    tk.Button(
        request_window,
        text="REFRESH REQUESTS",
        font=("Arial", 12, "bold"),
        bg=GREEN,
        fg=WHITE,
        width=20,
        height=2,
        bd=0,
        cursor="hand2",
        command=show_requests
    ).pack(pady=5)

    # Load the existing requests as soon as the window opens.
    show_requests()



def blood_inventory():

    inventory_window = tk.Toplevel(root)
    inventory_window.title("Blood Inventory")
    inventory_window.geometry("600x600")
    inventory_window.configure(bg=LIGHT)

    tk.Label(
        inventory_window,
        text="📦 Blood Inventory",
        font=("Arial", 22, "bold"),
        bg=LIGHT,
        fg=RED
    ).pack(pady=20)

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT blood_group, units_available
            FROM blood_inventory
            ORDER BY blood_group
        """)

        inventory = cursor.fetchall()

        cursor.close()
        conn.close()

        header = tk.Frame(inventory_window, bg=RED)
        header.pack(fill="x", padx=40, pady=10)

        tk.Label(
            header,
            text="Blood Group",
            font=("Arial", 12, "bold"),
            bg=RED,
            fg=WHITE,
            width=20
        ).grid(row=0, column=0, padx=10, pady=10)

        tk.Label(
            header,
            text="Available Units",
            font=("Arial", 12, "bold"),
            bg=RED,
            fg=WHITE,
            width=20
        ).grid(row=0, column=1, padx=10, pady=10)

        for blood_group, units in inventory:

            row = tk.Frame(inventory_window, bg=WHITE)
            row.pack(fill="x", padx=40, pady=2)

            tk.Label(
                row,
                text=blood_group,
                font=("Arial", 12, "bold"),
                bg=WHITE,
                width=20
            ).grid(row=0, column=0, pady=8)

            tk.Label(
                row,
                text=f"{units} units",
                font=("Arial", 12),
                bg=WHITE,
                fg=GREEN if units > 5 else RED,
                width=20
            ).grid(row=0, column=1, pady=8)

    except Exception as e:
        messagebox.showerror("Database Error", str(e))





def open_main_dashboard():
    """Show the main BloodBridge dashboard."""
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg=LIGHT)

    header = tk.Frame(root, bg=RED, height=80)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="🩸  BLOOD BRIDGE",
        font=("Arial", 25, "bold"),
        bg=RED,
        fg=WHITE
    ).pack(pady=20)

    tk.Label(
        root,
        text="Blood Donation Management System",
        font=("Arial", 18, "bold"),
        bg=LIGHT,
        fg=TEXT
    ).pack(pady=(25, 15))

    button_frame = tk.Frame(root, bg=LIGHT)
    button_frame.pack()

    def create_button(text, row, column, command):
        button = tk.Button(
            button_frame,
            text=text,
            font=("Arial", 13, "bold"),
            bg=RED,
            fg=WHITE,
            activebackground=DARK_RED,
            activeforeground=WHITE,
            width=22,
            height=3,
            bd=0,
            cursor="hand2",
            command=command
        )
        button.grid(row=row, column=column, padx=15, pady=15)

    create_button("👤 Donor Registration", 0, 0, donor_registration)
    create_button("🔍 Search Donor", 0, 1, search_donor)
    create_button("🏥 Blood Request", 1, 0, blood_request)
    create_button("📦 Blood Inventory", 1, 1, blood_inventory)

    tk.Button(
        root,
        text="← Back to Welcome Page",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=RED,
        activebackground="#EEEEEE",
        bd=1,
        relief="solid",
        cursor="hand2",
        command=show_welcome_page
    ).pack(pady=8)

    tk.Label(
        root,
        text="Blood Bridge © 2026",
        font=("Arial", 10),
        bg=LIGHT,
        fg="#777777"
    ).pack(side="bottom", pady=12)


def show_welcome_page():
    """Simple professional welcome page for BloodBridge."""
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg=WHITE)

    # Top navigation / logo
    nav = tk.Frame(root, bg=WHITE, height=70)
    nav.pack(fill="x", padx=35, pady=(10, 0))
    nav.pack_propagate(False)

    tk.Label(
        nav,
        text="🩸 BLOODBRIDGE",
        font=("Arial", 20, "bold"),
        bg=WHITE,
        fg=RED
    ).pack(side="left", pady=15)

    tk.Label(
        nav,
        text="Blood Donation Management System",
        font=("Arial", 9),
        bg=WHITE,
        fg="#777777"
    ).pack(side="right", pady=22)

    # Main hero area
    hero = tk.Frame(root, bg=WHITE)
    hero.pack(fill="both", expand=True, padx=45, pady=10)

    # Left side
    left = tk.Frame(hero, bg=WHITE)
    left.pack(side="left", fill="both", expand=True, padx=(20, 10))

    tk.Label(
        left,
        text="Welcome to",
        font=("Arial", 16),
        bg=WHITE,
        fg=TEXT
    ).pack(anchor="w", pady=(65, 0))

    tk.Label(
        left,
        text="BloodBridge",
        font=("Arial", 34, "bold"),
        bg=WHITE,
        fg=RED
    ).pack(anchor="w", pady=(0, 5))

    tk.Label(
        left,
        text="Every drop builds a Bridge to Life",
        font=("Arial", 18, "bold"),
        bg=WHITE,
        fg=TEXT,
        justify="left"
    ).pack(anchor="w", pady=(0, 15))

    tk.Label(
        left,
        text=(
            "Find available donors, submit blood requests,\n"
            "and check blood availability — all in one place."
        ),
        font=("Arial", 11),
        bg=WHITE,
        fg="#666666",
        justify="left"
    ).pack(anchor="w", pady=(0, 20))

    tk.Button(
        left,
        text="GET STARTED  →",
        font=("Arial", 12, "bold"),
        bg=RED,
        fg=WHITE,
        activebackground=DARK_RED,
        activeforeground=WHITE,
        width=20,
        height=2,
        bd=0,
        cursor="hand2",
        command=open_main_dashboard
    ).pack(anchor="w", pady=(0, 20))

    # Small feature icons
    feature_row = tk.Frame(left, bg=WHITE)
    feature_row.pack(anchor="w", pady=5)

    features = [
        ("👤", "Find Donor"),
        ("🩸", "Request Blood"),
        ("❤️", "Save Lives")
    ]

    for icon, text in features:
        box = tk.Frame(feature_row, bg="#FFF5F5", padx=9, pady=7)
        box.pack(side="left", padx=(0, 8))

        tk.Label(
            box,
            text=icon,
            font=("Arial", 14),
            bg="#FFF5F5",
            fg=RED
        ).pack(side="left")

        tk.Label(
            box,
            text=text,
            font=("Arial", 9, "bold"),
            bg="#FFF5F5",
            fg=TEXT
        ).pack(side="left", padx=(4, 0))

    # Right side: actual BloodBridge project illustration
    right = tk.Frame(hero, bg="#FFF5F5", width=355, height=350)
    right.pack(side="right", fill="y", padx=(10, 20), pady=35)
    right.pack_propagate(False)

    welcome_img = Image.open("bloodbridge_welcome.png")
    welcome_img = welcome_img.resize((250, 315), Image.LANCZOS)
    welcome_photo = ImageTk.PhotoImage(welcome_img)

    image_label = tk.Label(
        right,
        image=welcome_photo,
        bg="#FFF5F5",
        bd=0
    )
    image_label.image = welcome_photo
    image_label.pack(pady=(12, 5))

    tk.Label(
        right,
        text="DONOR  →  BLOODBRIDGE  →  PATIENT",
        font=("Arial", 10, "bold"),
        bg="#FFF5F5",
        fg=RED
    ).pack(pady=(3, 5))

    tk.Label(
        right,
        text="Connecting people when blood is needed.",
        font=("Arial", 10),
        bg="#FFF5F5",
        fg="#666666"
    ).pack()

    tk.Label(
        root,
        text="Blood Bridge © 2026",
        font=("Arial", 9),
        bg=WHITE,
        fg="#999999"
    ).pack(side="bottom", pady=8)


# Start with the welcome page
show_welcome_page()

root.mainloop()
