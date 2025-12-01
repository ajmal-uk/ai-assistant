const chatBox = document.getElementById('chat-box');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const statusDiv = document.getElementById('status');
const micBtn = document.getElementById('mic-btn');

let ws = new WebSocket(`ws://${window.location.host}/ws`);

ws.onopen = () => {
    statusDiv.innerText = 'ONLINE';
    statusDiv.style.color = '#0f0';
};

ws.onclose = () => {
    statusDiv.innerText = 'OFFLINE';
    statusDiv.style.color = 'red';
};

ws.onmessage = (event) => {
    const visualizer = document.getElementById('visualizer');
    visualizer.classList.add('visualizer-active');
    setTimeout(() => visualizer.classList.remove('visualizer-active'), 2000); // Simulate speaking duration
    addMessage('assistant', event.data);
};

function addMessage(role, text) {
    const div = document.createElement('div');
    div.className = `message ${role}`;
    div.innerText = text;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    addMessage('user', text);
    ws.send(text);
    userInput.value = '';
}

sendBtn.onclick = sendMessage;
userInput.onkeypress = (e) => {
    if (e.key === 'Enter') sendMessage();
};

// Simple mic toggle simulation (Backend handles real voice)
let isListening = false;
micBtn.onclick = () => {
    isListening = !isListening;
    micBtn.style.background = isListening ? '#f00' : 'transparent';
    micBtn.style.color = isListening ? '#fff' : '#0f0';
    // In a real browser implementation, we'd use Web Speech API here
    // For now, we rely on the backend's voice module if triggered via text command
};
