import pyautogui
import subprocess
import time
import platform
from utils.logger import logger

# Safety fail-safe
pyautogui.FAILSAFE = True

class Automation:
    def __init__(self):
        self.screen_width, self.screen_height = pyautogui.size()
        
    def run_terminal_command(self, command):
        """Executes a shell command and returns output."""
        try:
            logger.info(f"Executing command: {command}")
            result = subprocess.run(
                command, 
                shell=True, 
                capture_output=True, 
                text=True,
                timeout=30
            )
            return result.stdout if result.returncode == 0 else result.stderr
        except Exception as e:
            return str(e)

    def move_mouse(self, x, y):
        """Moves mouse to x, y coordinates."""
        try:
            pyautogui.moveTo(x, y, duration=0.5)
            return "Mouse moved."
        except Exception as e:
            return f"Error moving mouse: {e}"

    def click(self, x=None, y=None, clicks=1):
        """Clicks at current position or specific coordinates."""
        try:
            if x and y:
                pyautogui.click(x, y, clicks=clicks)
            else:
                pyautogui.click(clicks=clicks)
            return "Clicked."
        except Exception as e:
            return f"Error clicking: {e}"

    def type_text(self, text, interval=0.05):
        """Types text."""
        try:
            pyautogui.write(text, interval=interval)
            return "Text typed."
        except Exception as e:
            return f"Error typing: {e}"

    def press_key(self, key):
        """Presses a specific key (e.g., 'enter', 'esc')."""
        try:
            pyautogui.press(key)
            return f"Pressed {key}."
        except Exception as e:
            return f"Error pressing key: {e}"
            
    def open_app(self, app_name):
        """Opens an application (Mac/Windows support)."""
        system = platform.system()
        if system == "Darwin": # Mac
            return self.run_terminal_command(f"open -a '{app_name}'")
        elif system == "Windows":
            return self.run_terminal_command(f"start {app_name}")
        else:
            return "Unsupported OS for app opening."
