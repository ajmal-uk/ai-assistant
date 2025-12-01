from flask import Flask, send_from_directory
from flask_sock import Sock
import os
from core.agent import Agent
from utils.logger import logger
import json
import asyncio

app = Flask(__name__, static_folder='static')
sock = Sock(app)

# Initialize Agent
agent = Agent()

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('static', path)

@sock.route('/ws')
def websocket(ws):
    logger.info("WebSocket connected")
    try:
        while True:
            data = ws.receive()
            if data:
                logger.info(f"Received: {data}")
                # Process with Agent
                # Agent is async, but Flask (standard) is sync. 
                # We need to run the async agent method in a sync context.
                response = asyncio.run(agent.process_input(data))
                ws.send(response)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
    finally:
        logger.info("WebSocket disconnected")

if __name__ == "__main__":
    # Run on port 8000 to match previous config
    app.run(host="0.0.0.0", port=8000)
