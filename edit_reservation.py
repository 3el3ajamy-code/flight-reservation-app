"""
Edit reservation page for Flight Reservation System
Allows users to update existing flight reservations.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date

class EditReservationPage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.frame = tk.Frame(parent, bg='#f0f0f0')
        self.reservation_id = None
        self.create_widgets()
    
    def create_widgets(self):
        """Create edit reservation page widgets"""
        # Title
        self.title_label = tk.Label(
            self.frame,
            text="Edit Flight Reservation",
            font=("Arial", 20, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        self.title_label.pack(pady=(20, 30))
        
        # Form frame
        form_frame = tk.Frame(self.frame, bg='white', relief='ridge', bd=2)
        form_frame.pack(padx=50, pady=20, fill='both', expand=True)
        
        # Form title
        form_title = tk.Label(
            form_frame,
            text="Update Reservation Details",
            font=("Arial", 14, "bold"),
            bg='white',
            fg='#2c3e50'
        )
        form_title.grid(row=0, column=0, columnspan=2, pady=(20, 30))
        
        # Name field
        tk.Label(form_frame, text="Passenger Name:", font=("Arial", 10), bg='white').grid(row=1, column=0, sticky='e', padx=(20, 10), pady=10)
        self.name_var = tk.StringVar()
        name_entry = tk.Entry(form_frame, textvariable=self.name_var, font=("Arial", 10), width=30)
        name_entry.grid(row=1, column=1, padx=(0, 20), pady=10)
        
        # Flight Number field
        tk.Label(form_frame, text="Flight Number:", font=("Arial", 10), bg='white').grid(row=2, column=0, sticky='e', padx=(20, 10), pady=10)
        self.flight_number_var = tk.StringVar()
        flight_entry = tk.Entry(form_frame, textvariable=self.flight_number_var, font=("Arial", 10), width=30)
        flight_entry.grid(row=2, column=1, padx=(0, 20), pady=10)
        
        # Departure field
        tk.Label(form_frame, text="Departure City:", font=("Arial", 10), bg='white').grid(row=3, column=0, sticky='e', padx=(20, 10), pady=10)
        self.departure_var = tk.StringVar()
        departure_entry = tk.Entry(form_frame, textvariable=self.departure_var, font=("Arial", 10), width=30)
        departure_entry.grid(row=3, column=1, padx=(0, 20), pady=10)
        
        # Destination field
        tk.Label(form_frame, text="Destination City:", font=("Arial", 10), bg='white').grid(row=4, column=0, sticky='e', padx=(20, 10), pady=10)
        self.destination_var = tk.StringVar()
        destination_entry = tk.Entry(form_frame, textvariable=self.destination_var, font=("Arial", 10), width=30)
        destination_entry.grid(row=4, column=1, padx=(0, 20), pady=10)
        
        # Date field
        tk.Label(form_frame, text="Flight Date (YYYY-MM-DD):", font=("Arial", 10), bg='white').grid(row=5, column=0, sticky='e', padx=(20, 10), pady=10)
        self.date_var = tk.StringVar()
        date_entry = tk.Entry(form_frame, textvariable=self.date_var, font=("Arial", 10), width=30)
        date_entry.grid(row=5, column=1, padx=(0, 20), pady=10)
        
        # Seat Number field
        tk.Label(form_frame, text="Seat Number:", font=("Arial", 10), bg='white').grid(row=6, column=0, sticky='e', padx=(20, 10), pady=10)
        self.seat_number_var = tk.StringVar()
        seat_entry = tk.Entry(form_frame, textvariable=self.seat_number_var, font=("Arial", 10), width=30)
        seat_entry.grid(row=6, column=1, padx=(0, 20), pady=10)
        
        # Button frame
        button_frame = tk.Frame(form_frame, bg='white')
        button_frame.grid(row=7, column=0, columnspan=2, pady=30)
        
        # Update button
        update_btn = tk.Button(
            button_frame,
            text="Update Reservation",
            font=("Arial", 12, "bold"),
            bg='#2ecc71',
            fg='white',
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.update_reservation
        )
        update_btn.pack(side='left', padx=5)
        
        # Delete button
        delete_btn = tk.Button(
            button_frame,
            text="Delete Reservation",
            font=("Arial", 12, "bold"),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.delete_reservation
        )
        delete_btn.pack(side='left', padx=5)
        
        # Cancel button
        cancel_btn = tk.Button(
            button_frame,
            text="Cancel",
            font=("Arial", 12),
            bg='#95a5a6',
            fg='white',
            padx=20,
            pady=10,
            cursor='hand2',
            command=lambda: self.app.show_page("reservations")
        )
        cancel_btn.pack(side='left', padx=5)
    
    def load_reservation(self, reservation_id):
        """Load reservation data into form"""
        self.reservation_id = reservation_id
        reservation = self.app.db_manager.get_reservation(reservation_id)
        
        if reservation:
            self.name_var.set(reservation[1])
            self.flight_number_var.set(reservation[2])
            self.departure_var.set(reservation[3])
            self.destination_var.set(reservation[4])
            self.date_var.set(reservation[5])
            self.seat_number_var.set(reservation[6])
            
            # Update title with reservation ID
            self.title_label.config(text=f"Edit Reservation #{reservation_id}")
        else:
            messagebox.showerror("Error", "Reservation not found")
            self.app.show_page("reservations")
    
    def validate_form(self):
        """Validate form data"""
        if not self.name_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter passenger name")
            return False
        
        if not self.flight_number_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter flight number")
            return False
        
        if not self.departure_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter departure city")
            return False
        
        if not self.destination_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter destination city")
            return False
        
        # Validate date format
        date_str = self.date_var.get().strip()
        if not date_str:
            messagebox.showerror("Validation Error", "Please enter flight date")
            return False
        
        try:
            flight_date = datetime.strptime(date_str, "%Y-%m-%d").date()
            # Allow past dates for existing reservations (in case of historical data)
        except ValueError:
            messagebox.showerror("Validation Error", "Please enter date in YYYY-MM-DD format")
            return False
        
        if not self.seat_number_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter seat number")
            return False
        
        return True
    
    def update_reservation(self):
        """Update the reservation"""
        if not self.validate_form():
            return
        
        try:
            success = self.app.db_manager.update_reservation(
                self.reservation_id,
                self.name_var.get().strip(),
                self.flight_number_var.get().strip(),
                self.departure_var.get().strip(),
                self.destination_var.get().strip(),
                self.date_var.get().strip(),
                self.seat_number_var.get().strip()
            )
            
            if success:
                messagebox.showinfo("Success", "Reservation updated successfully!")
                self.app.show_page("reservations")
            else:
                messagebox.showerror("Error", "Failed to update reservation")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update reservation: {str(e)}")
    
    def delete_reservation(self):
        """Delete the reservation"""
        if messagebox.askyesno("Confirm Deletion", 
                              f"Are you sure you want to delete reservation #{self.reservation_id}?\n\n"
                              "This action cannot be undone."):
            try:
                success = self.app.db_manager.delete_reservation(self.reservation_id)
                
                if success:
                    messagebox.showinfo("Success", "Reservation deleted successfully!")
                    self.app.show_page("reservations")
                else:
                    messagebox.showerror("Error", "Failed to delete reservation")
                    
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete reservation: {str(e)}")
    
    def clear_form(self):
        """Clear all form fields"""
        self.name_var.set("")
        self.flight_number_var.set("")
        self.departure_var.set("")
        self.destination_var.set("")
        self.date_var.set("")
        self.seat_number_var.set("")
        self.reservation_id = None
    
    def show(self, **kwargs):
        """Show the edit reservation page"""
        if 'reservation_id' in kwargs:
            self.load_reservation(kwargs['reservation_id'])
        self.frame.pack(fill="both", expand=True)
    
    def hide(self):
        """Hide the edit reservation page"""
        self.frame.pack_forget()