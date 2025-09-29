"""
Reservations list page for Flight Reservation System
Displays all reservations with options to edit or delete.
"""

import tkinter as tk
from tkinter import ttk, messagebox

class ReservationsPage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.frame = tk.Frame(parent, bg='#f0f0f0')
        self.create_widgets()
    
    def create_widgets(self):
        """Create reservations page widgets"""
        # Title
        title_label = tk.Label(
            self.frame,
            text="Flight Reservations",
            font=("Arial", 20, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=(20, 10))
        
        # Button frame
        button_frame = tk.Frame(self.frame, bg='#f0f0f0')
        button_frame.pack(pady=10)
        
        # Refresh button
        refresh_btn = tk.Button(
            button_frame,
            text="🔄 Refresh",
            font=("Arial", 10),
            bg='#3498db',
            fg='white',
            padx=15,
            pady=5,
            cursor='hand2',
            command=self.refresh_reservations
        )
        refresh_btn.pack(side='left', padx=5)
        
        # Back to home button
        home_btn = tk.Button(
            button_frame,
            text="🏠 Home",
            font=("Arial", 10),
            bg='#95a5a6',
            fg='white',
            padx=15,
            pady=5,
            cursor='hand2',
            command=lambda: self.app.show_page("home")
        )
        home_btn.pack(side='left', padx=5)
        
        # Treeview frame
        tree_frame = tk.Frame(self.frame, bg='white', relief='ridge', bd=2)
        tree_frame.pack(padx=20, pady=20, fill='both', expand=True)
        
        # Create Treeview with scrollbar
        self.tree = ttk.Treeview(tree_frame)
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Define columns
        self.tree["columns"] = ("Name", "Flight", "Departure", "Destination", "Date", "Seat")
        self.tree["show"] = "tree headings"
        
        # Configure columns
        self.tree.column("#0", width=50, minwidth=50)
        self.tree.column("Name", width=120, minwidth=100)
        self.tree.column("Flight", width=80, minwidth=60)
        self.tree.column("Departure", width=100, minwidth=80)
        self.tree.column("Destination", width=100, minwidth=80)
        self.tree.column("Date", width=100, minwidth=80)
        self.tree.column("Seat", width=60, minwidth=50)
        
        # Configure headings
        self.tree.heading("#0", text="ID", anchor="center")
        self.tree.heading("Name", text="Passenger Name", anchor="center")
        self.tree.heading("Flight", text="Flight #", anchor="center")
        self.tree.heading("Departure", text="Departure", anchor="center")
        self.tree.heading("Destination", text="Destination", anchor="center")
        self.tree.heading("Date", text="Date", anchor="center")
        self.tree.heading("Seat", text="Seat", anchor="center")
        
        # Pack treeview and scrollbar
        self.tree.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side="right", fill="y", padx=(0, 10), pady=10)
        
        # Action buttons frame
        action_frame = tk.Frame(self.frame, bg='#f0f0f0')
        action_frame.pack(pady=10)
        
        # Edit button
        edit_btn = tk.Button(
            action_frame,
            text="✏️ Edit Selected",
            font=("Arial", 10, "bold"),
            bg='#f39c12',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            command=self.edit_selected
        )
        edit_btn.pack(side='left', padx=10)
        
        # Delete button
        delete_btn = tk.Button(
            action_frame,
            text="🗑️ Delete Selected",
            font=("Arial", 10, "bold"),
            bg='#e74c3c',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            command=self.delete_selected
        )
        delete_btn.pack(side='left', padx=10)
    
    def refresh_reservations(self):
        """Refresh the reservations list"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Load reservations from database
        reservations = self.app.db_manager.get_all_reservations()
        
        if not reservations:
            # Show message if no reservations
            self.tree.insert("", "end", text="", values=("No reservations found", "", "", "", "", ""))
            return
        
        # Populate treeview
        for reservation in reservations:
            self.tree.insert("", "end", text=str(reservation[0]), values=(
                reservation[1],  # name
                reservation[2],  # flight_number
                reservation[3],  # departure
                reservation[4],  # destination
                reservation[5],  # date
                reservation[6]   # seat_number
            ))
    
    def edit_selected(self):
        """Edit the selected reservation"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a reservation to edit")
            return
        
        # Get reservation ID
        item = self.tree.item(selected_item[0])
        reservation_id = int(item["text"])
        
        # Switch to edit page
        self.app.show_page("edit", reservation_id=reservation_id)
    
    def delete_selected(self):
        """Delete the selected reservation"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a reservation to delete")
            return
        
        # Confirm deletion
        if messagebox.askyesno("Confirm Deletion", "Are you sure you want to delete this reservation?"):
            # Get reservation ID
            item = self.tree.item(selected_item[0])
            reservation_id = int(item["text"])
            
            try:
                # Delete from database
                if self.app.db_manager.delete_reservation(reservation_id):
                    messagebox.showinfo("Success", "Reservation deleted successfully")
                    self.refresh_reservations()
                else:
                    messagebox.showerror("Error", "Failed to delete reservation")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete reservation: {str(e)}")
    
    def show(self, **kwargs):
        """Show the reservations page"""
        self.frame.pack(fill="both", expand=True)
        self.refresh_reservations()
    
    def hide(self):
        """Hide the reservations page"""
        self.frame.pack_forget()