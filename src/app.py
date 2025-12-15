"""
Main application class for Xbox Code Checker GUI
"""

import customtkinter as ctk
import tkinter as tk
import threading
import os
import logging
import logging.handlers
from typing import Optional

from .gui.main_window import MainWindow
from .data.models import AppConfig
from .data.file_manager import FileManager


class XboxCodeCheckerApp:
    """Main application class"""
    
    def __init__(self):
        # Setup basic logging
        self.setup_logging()
        
        # Initialize CustomTkinter
        ctk.set_appearance_mode("dark")  # Default to dark mode
        ctk.set_default_color_theme("blue")
        
        # Load configuration
        self.config = AppConfig.load_from_file("config.json")
        
        # Apply theme from config
        ctk.set_appearance_mode(self.config.theme)
        
        # Initialize file manager
        self.file_manager = FileManager()
        
        # Create main window
        self.root = ctk.CTk()
        self.main_window: Optional[MainWindow] = None
        
        # Setup window
        self.setup_window()
        
        # Create main window
        self.main_window = MainWindow(self.root, self.config, self.file_manager)
        
        # Setup close handler
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Log application start
        logging.info("Xbox Code Checker GUI started")
    
    def setup_logging(self) -> None:
        """Setup basic logging configuration"""
        # Create RotatingFileHandler
        # Max size: 5 MB, Backup count: 3
        file_handler = logging.handlers.RotatingFileHandler(
            'app.log',
            maxBytes=5*1024*1024,
            backupCount=3,
            encoding='utf-8'
        )

        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                file_handler,
                logging.StreamHandler()
            ]
        )
    
    def setup_window(self) -> None:
        """Setup the main window properties"""
        self.root.title("Xbox Code Checker GUI - Проверка Xbox кодов")
        self.root.geometry(f"{self.config.window_width}x{self.config.window_height}")
        
        # Set minimum size
        self.root.minsize(800, 600)
        
        # Center window on screen
        self.center_window()
        
        # Set icon if available
        self._set_icon()

    def _set_icon(self) -> None:
        """Set application icon safely across platforms"""
        import platform
        system = platform.system()

        try:
            if system == "Windows":
                icon_path = os.path.join("assets", "icon.ico")
                if os.path.exists(icon_path):
                    self.root.iconbitmap(icon_path)
            elif system == "Linux":
                # For Linux we prefer PNG
                icon_path = os.path.join("assets", "icon.png")
                if os.path.exists(icon_path):
                    # For tkinter on Linux we often use PhotoImage for iconphoto
                    icon_image = tk.PhotoImage(file=icon_path)
                    self.root.iconphoto(True, icon_image)
            # macOS typically handles app icons via the bundle, but we can try iconbitmap if needed
            # or just rely on default system handling to avoid errors
        except Exception as e:
            logging.warning(f"Could not load icon: {e}")
            pass  # Ignore if icon can't be loaded
    
    def center_window(self) -> None:
        """Center the window on the screen"""
        self.root.update_idletasks()
        
        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Calculate position
        x = (screen_width - self.config.window_width) // 2
        y = (screen_height - self.config.window_height) // 2
        
        # Set position
        self.root.geometry(f"{self.config.window_width}x{self.config.window_height}+{x}+{y}")
    
    def on_closing(self) -> None:
        """Handle application closing"""
        try:
            # Save current window size
            self.config.window_width = self.root.winfo_width()
            self.config.window_height = self.root.winfo_height()
            
            # Save configuration
            self.config.save_to_file("config.json")
            
            # Cleanup main window
            if self.main_window:
                self.main_window.cleanup()
            
        except Exception as e:
            print(f"Error during cleanup: {e}")
        finally:
            self.root.destroy()
    
    def run(self) -> None:
        """Run the application"""
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.on_closing()
        except Exception as e:
            print(f"Application error: {e}")
            self.on_closing()
