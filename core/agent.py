import json
import asyncio
from core.llm_manager import LLMManager
from core.memory import Memory
from modules.automation import Automation
from modules.vision import Vision
from modules.web import Web
from modules.calendar import Calendar
from utils.logger import logger

class Agent:
    def __init__(self):
        self.llm = LLMManager()
        self.memory = Memory()
        self.automation = Automation()
        self.vision = Vision()
        self.web = Web()
        self.calendar = Calendar()
        
        self.system_prompt = """
        You are Jarvis, an advanced AI assistant with full system control.
        You can see the screen, control the mouse/keyboard, browse the web, and manage the calendar.
        
        AVAILABLE TOOLS:
        - automation.run_terminal_command(command)
        - automation.move_mouse(x, y)
        - automation.click(x, y)
        - automation.type_text(text)
        - automation.open_app(app_name)
        - vision.get_screen_base64()
        - web.search(query)
        - calendar.add_event(title, date)
        - calendar.get_events(date)
        - memory.add_reminder(task, due_date)
        
        RESPONSE FORMAT:
        You must respond in JSON format ONLY.
        {
            "thought": "Reasoning about what to do...",
            "action": "tool_name" OR "response",
            "args": ["arg1", "arg2"] OR "Text response to user"
        }
        
        Example 1 (Action):
        {
            "thought": "User wants to open calculator.",
            "action": "automation.open_app",
            "args": ["Calculator"]
        }
        
        Example 2 (Response):
        {
            "thought": "User asked how I am.",
            "action": "response",
            "args": "I am functioning within normal parameters."
        }
        """

    async def process_input(self, user_input, image_data=None):
        """Processes user input and returns a response."""
        
        # 1. Add to memory
        self.memory.add_message("user", user_input)
        
        # 2. Check for due reminders (Proactive)
        due_reminders = self.memory.check_due_reminders()
        if due_reminders:
            return f"Reminder: {', '.join(due_reminders)}"

        # 3. Construct Prompt
        history = self.memory.get_recent_history(limit=5)
        history_str = "\n".join([f"{m['role']}: {m['content']}" for m in history])
        
        full_prompt = f"{self.system_prompt}\n\nCONVERSATION HISTORY:\n{history_str}\n\nUSER: {user_input}"
        
        # 4. LLM Inference
        try:
            response_text = await self.llm.generate(full_prompt, image_data)
            logger.info(f"LLM Raw Response: {response_text}")
            
            # Clean up response (sometimes LLMs add markdown code blocks)
            response_text = response_text.replace("```json", "").replace("```", "").strip()
            
            response_data = json.loads(response_text)
            
            # 5. Execute Action
            if response_data["action"] == "response":
                final_response = response_data["args"]
            else:
                # Tool execution logic
                tool_name = response_data["action"]
                args = response_data["args"]
                
                result = self._execute_tool(tool_name, args)
                final_response = f"Executed {tool_name}. Result: {result}"
                
                # Optional: Feed result back to LLM for final natural language response
                # For now, just returning the result
            
            self.memory.add_message("assistant", final_response)
            return final_response
            
        except json.JSONDecodeError:
            # Fallback if LLM doesn't output valid JSON
            logger.error("LLM failed to output JSON.")
            return response_text
        except Exception as e:
            logger.error(f"Error in process_input: {e}")
            return "I encountered an error processing your request."

    def _execute_tool(self, tool_name, args):
        """Executes the specified tool."""
        try:
            # Automation
            if tool_name == "automation.run_terminal_command":
                return self.automation.run_terminal_command(args[0])
            elif tool_name == "automation.open_app":
                return self.automation.open_app(args[0])
            elif tool_name == "automation.move_mouse":
                return self.automation.move_mouse(int(args[0]), int(args[1]))
            elif tool_name == "automation.click":
                return self.automation.click()
            elif tool_name == "automation.type_text":
                return self.automation.type_text(args[0])
                
            # Web
            elif tool_name == "web.search":
                return self.web.search(args[0])
                
            # Calendar
            elif tool_name == "calendar.add_event":
                return self.calendar.add_event(args[0], args[1])
            elif tool_name == "calendar.get_events":
                return self.calendar.get_events(args[0] if args else None)
                
            # Memory
            elif tool_name == "memory.add_reminder":
                return self.memory.add_reminder(args[0], args[1])
                
            else:
                return f"Unknown tool: {tool_name}"
        except Exception as e:
            return f"Tool execution error: {e}"
