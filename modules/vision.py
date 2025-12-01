import pyautogui
from PIL import Image
import io
import base64
from utils.logger import logger

class Vision:
    def capture_screen(self):
        """Captures the screen and returns PIL Image."""
        try:
            screenshot = pyautogui.screenshot()
            return screenshot
        except Exception as e:
            logger.error(f"Screenshot failed: {e}")
            return None

    def get_screen_base64(self):
        """Returns screen capture as base64 string for LLM."""
        img = self.capture_screen()
        if img:
            buffered = io.BytesIO()
            img.save(buffered, format="JPEG")
            img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
            return img_str
        return None
