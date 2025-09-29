"""
Flight Reservation Desktop Application
Main entry point that initializes the application and manages page navigation.
"""

import tkinter as tk
from tkinter import ttk
import sqlite3
from database import DatabaseManager
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditReservationPage

class FlightReservationApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Flight Reservation System")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize database
        self.db_manager = DatabaseManager()
        
        # Container for pages
        self.container = tk.Frame(self.root, bg='#f0f0f0')
        self.container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Dictionary to store page instances
        self.pages = {}
        self.current_page = None
        
        # Initialize pages
        self.create_pages()
        
        # Show home page initially
        self.show_page("home")
    
    def create_pages(self):
        """Create all application pages"""
        self.pages["home"] = HomePage(self.container, self)
        self.pages["booking"] = BookingPage(self.container, self)
        self.pages["reservations"] = ReservationsPage(self.container, self)
        self.pages["edit"] = EditReservationPage(self.container, self)
    
    def show_page(self, page_name, **kwargs):
        """Show specified page and hide others"""
        # Hide current page
        if self.current_page:
            self.pages[self.current_page].hide()
        
        # Show new page
        self.pages[page_name].show(**kwargs)
        self.current_page = page_name
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

if __name__ == "__main__":
    app = FlightReservationApp()
    app.run()