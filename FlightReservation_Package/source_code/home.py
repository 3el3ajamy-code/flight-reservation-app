"""
Home page for Flight Reservation System
Main navigation page with options to book flights or view reservations.
"""

import tkinter as tk
from tkinter import ttk

class HomePage:
    def __init__(self, parent, app):
        self.parent = parent
        self.app = app
        self.frame = tk.Frame(parent, bg='#f0f0f0')
        self.create_widgets()
    
    def create_widgets(self):
        """Create home page widgets"""
        # Title
        title_label = tk.Label(
            self.frame,
            text="Flight Reservation System",
            font=("Arial", 24, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=(50, 30))
        
        # Subtitle
        subtitle_label = tk.Label(
            self.frame,
            text="Welcome to your personal flight booking assistant",
            font=("Arial", 12),
            bg='#f0f0f0',
            fg='#7f8c8d'
        )
        subtitle_label.pack(pady=(0, 40))
        
        # Button frame
        button_frame = tk.Frame(self.frame, bg='#f0f0f0')
        button_frame.pack(pady=20)
        
        # Book Flight button
        book_btn = tk.Button(
            button_frame,
            text="📝 Book New Flight",
            font=("Arial", 14, "bold"),
            bg='#3498db',
            fg='white',
            padx=30,
            pady=15,
            relief='raised',
            bd=2,
            cursor='hand2',
            command=lambda: self.app.show_page("booking")
        )
        book_btn.pack(pady=10)
        
        # View Reservations button
        view_btn = tk.Button(
            button_frame,
            text="📋 View All Reservations",
            font=("Arial", 14, "bold"),
            bg='#2ecc71',
            fg='white',
            padx=30,
            pady=15,
            relief='raised',
            bd=2,
            cursor='hand2',
            command=lambda: self.app.show_page("reservations")
        )
        view_btn.pack(pady=10)
        
        # Info frame
        info_frame = tk.Frame(self.frame, bg='#ecf0f1', relief='ridge', bd=1)
        info_frame.pack(pady=40, padx=50, fill='x')
        
        info_label = tk.Label(
            info_frame,
            text="✈️ Quick and easy flight reservations\n"
                 "📊 Manage all your bookings in one place\n"
                 "🔄 Update or cancel reservations anytime",
            font=("Arial", 10),
            bg='#ecf0f1',
            fg='#34495e',
            justify='left'
        )
        info_label.pack(pady=15, padx=20)
    
    def show(self, **kwargs):
        """Show the home page"""
        self.frame.pack(fill="both", expand=True)
    
    def hide(self):
        """Hide the home page"""
        self.frame.pack_forget()