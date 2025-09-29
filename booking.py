"""
Flight booking page for Flight Reservation System
Allows users to create new flight reservations.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date
import re

class BookingPage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.frame = tk.Frame(parent, bg='#f0f0f0')
        self.create_widgets()
    
    def create_widgets(self):
        """Create booking page widgets"""
        # Title
        title_label = tk.Label(
            self.frame,
            text="Book New Flight",
            font=("Arial", 20, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=(20, 30))
        
        # Form frame
        form_frame = tk.Frame(self.frame, bg='white', relief='ridge', bd=2)
        form_frame.pack(padx=50, pady=20, fill='both', expand=True)
        
        # Form title
        form_title = tk.Label(
            form_frame,
            text="Flight Reservation Details",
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
        
        # Submit button
        submit_btn = tk.Button(
            button_frame,
            text="Book Flight",
            font=("Arial", 12, "bold"),
            bg='#3498db',
            fg='white',
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.submit_booking
        )
        submit_btn.pack(side='left', padx=10)
        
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
            command=lambda: self.app.show_page("home")
        )
        cancel_btn.pack(side='left', padx=10)
    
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
            if flight_date < date.today():
                messagebox.showerror("Validation Error", "Flight date cannot be in the past")
                return False
        except ValueError:
            messagebox.showerror("Validation Error", "Please enter date in YYYY-MM-DD format")
            return False
        
        if not self.seat_number_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter seat number")
            return False
        
        return True
    
    def submit_booking(self):
        """Submit the booking form"""
        if not self.validate_form():
            return
        
        try:
            # Create reservation in database
            reservation_id = self.app.db_manager.create_reservation(
                self.name_var.get().strip(),
                self.flight_number_var.get().strip(),
                self.departure_var.get().strip(),
                self.destination_var.get().strip(),
                self.date_var.get().strip(),
                self.seat_number_var.get().strip()
            )
            
            messagebox.showinfo("Success", f"Flight booked successfully!\nReservation ID: {reservation_id}")
            self.clear_form()
            self.app.show_page("home")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to book flight: {str(e)}")
    
    def clear_form(self):
        """Clear all form fields"""
        self.name_var.set("")
        self.flight_number_var.set("")
        self.departure_var.set("")
        self.destination_var.set("")
        self.date_var.set("")
        self.seat_number_var.set("")
    
    def show(self, **kwargs):
        """Show the booking page"""
        self.clear_form()
        self.frame.pack(fill="both", expand=True)
    
    def hide(self):
        """Hide the booking page"""
        self.frame.pack_forget()