import speech_recognition as sr
import pyttsx3
import threading
import time
from utils.logger import logger
from utils.config import Config

class Voice:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.is_speaking = False
        self.stop_speaking = False
        
    def listen(self):
        """Listens for a single command."""
        with sr.Microphone() as source:
            logger.info("Listening...")
            try:
                audio = self.recognizer.listen(source, timeout=5)
                text = self.recognizer.recognize_google(audio)
                logger.info(f"Heard: {text}")
                return text
            except sr.UnknownValueError:
                return None
            except sr.WaitTimeoutError:
                return None
            except Exception as e:
                logger.error(f"Listen error: {e}")
                return None

    def speak(self, text):
        """Speaks text, interruptible."""
        self.is_speaking = True
        self.stop_speaking = False
        
        def _monitor_interruption():
            with sr.Microphone() as source:
                while self.is_speaking:
                    try:
                        # Short listen for hotwords
                        audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=1)
                        # This is a naive implementation; real barge-in needs faster processing
                        # or a separate wake-word engine like Porcupine.
                        # For now, we just check if *any* sound is detected above threshold
                        pass 
                    except:
                        pass
        
        # Start interruption monitor (Placeholder logic)
        # monitor_thread = threading.Thread(target=_monitor_interruption)
        # monitor_thread.start()

        logger.info(f"Speaking: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
        self.is_speaking = False

    def stop(self):
        self.engine.stop()
