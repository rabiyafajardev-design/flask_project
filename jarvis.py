
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>J.A.R.V.I.S. - Personal Assistant</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background: #050b16;
    color: #d9f7ff;
    font-family: Arial, sans-serif;
    min-height: 100vh;
    overflow-x: hidden;
}

body::before {
    content: "";
    position: fixed;
    inset: 0;
    background:
      linear-gradient(rgba(0,210,255,.035) 1px, transparent 1px),
      linear-gradient(90deg, rgba(0,210,255,.035) 1px, transparent 1px);
    background-size: 35px 35px;
    pointer-events: none;
}

header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 22px 5%;
    border-bottom: 1px solid #12364c;
    position: relative;
    z-index: 2;
}

.logo {
    color: #00eaff;
    font-size: 25px;
    font-weight: bold;
    letter-spacing: 5px;
    text-shadow: 0 0 15px #00cfff;
}

.status {
    color: #54ffb0;
    font-size: 12px;
    letter-spacing: 2px;
}

.container {
    max-width: 1150px;
    margin: auto;
    padding: 35px 20px;
    position: relative;
    z-index: 1;
}

.top {
    text-align: center;
    margin-bottom: 25px;
}

.top h1 {
    font-size: 32px;
    letter-spacing: 5px;
    color: white;
}

.top p {
    color: #7299ad;
    margin-top: 10px;
    letter-spacing: 2px;
    font-size: 12px;
}

.clock {
    color: #00eaff;
    font-size: 19px;
    margin-top: 15px;
    letter-spacing: 3px;
}

.main {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 25px;
    align-items: stretch;
}

.panel {
    background: rgba(7, 24, 42, .85);
    border: 1px solid #16465d;
    border-radius: 15px;
    padding: 25px;
    box-shadow: 0 0 25px rgba(0,180,255,.06);
}

.core-panel {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 390px;
}

.core {
    width: 210px;
    height: 210px;
    border: 2px solid #00dfff;
    border-radius: 50%;
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    box-shadow: 0 0 20px #007b9b, inset 0 0 30px #007b9b;
    animation: pulse 3s infinite;
}

.core::before, .core::after {
    content: "";
    position: absolute;
    border: 1px solid #00dfff;
    border-radius: 50%;
}

.core::before {
    inset: 13px;
    border-style: dashed;
    animation: spin 15s linear infinite;
}

.core::after {
    inset: 30px;
    box-shadow: 0 0 25px #00cfff;
}

.core span {
    z-index: 2;
    font-size: 35px;
    color: white;
    font-weight: bold;
    text-shadow: 0 0 20px #00eaff;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}

@keyframes pulse {
    50% { box-shadow: 0 0 45px #00cfff, inset 0 0 40px #007b9b; }
}

.listening .core {
    border-color: #55ffb0;
    box-shadow: 0 0 45px #00ff9d;
}

.core-label {
    margin-top: 25px;
    letter-spacing: 4px;
    color: #00eaff;
    font-size: 13px;
}

.response {
    margin-top: 15px;
    color: #a4c8d9;
    text-align: center;
    line-height: 1.6;
    min-height: 45px;
}

.section-title {
    color: #00eaff;
    font-size: 13px;
    letter-spacing: 3px;
    margin-bottom: 20px;
}

.chat {
    height: 270px;
    overflow-y: auto;
    padding-right: 8px;
}

.message {
    padding: 12px;
    margin-bottom: 12px;
    border-radius: 9px;
    font-size: 14px;
    line-height: 1.5;
    overflow-wrap: anywhere;
}

.jarvis {
    background: #092c40;
    border-left: 3px solid #00eaff;
}

.user {
    background: #16263a;
    border-left: 3px solid #7a9cff;
    text-align: right;
}

.controls {
    display: flex;
    gap: 10px;
    margin-top: 17px;
}

input {
    flex: 1;
    min-width: 0;
    background: #061523;
    border: 1px solid #1b5269;
    color: white;
    border-radius: 8px;
    padding: 14px;
    outline: none;
}

input:focus {
    border-color: #00eaff;
}

button {
    background: #00bcd4;
    color: #00121a;
    border: none;
    border-radius: 8px;
    padding: 12px 17px;
    cursor: pointer;
    font-weight: bold;
    transition: .2s;
}

button:hover {
    background: #73f4ff;
    box-shadow: 0 0 15px #00cfff;
}

.mic {
    margin-top: 15px;
    background: #12394d;
    color: #00eaff;
    border: 1px solid #00bddd;
    width: 100%;
}

.features {
    margin-top: 25px;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 13px;
}

.feature {
    padding: 19px 10px;
    text-align: center;
    background: #091d30;
    border: 1px solid #16465d;
    border-radius: 10px;
    color: #9bc9d8;
    font-size: 13px;
    cursor: pointer;
    transition: .2s;
}

.feature:hover {
    transform: translateY(-4px);
    border-color: #00eaff;
    color: #00eaff;
}

.notes {
    margin-top: 25px;
}

.notes textarea {
    width: 100%;
    height: 90px;
    resize: vertical;
    margin-top: 10px;
    background: #061523;
    border: 1px solid #16465d;
    color: white;
    padding: 12px;
    border-radius: 8px;
    font-family: Arial;
}

.note-buttons {
    display: flex;
    gap: 10px;
    margin-top: 10px;
}

footer {
    text-align: center;
    padding: 30px;
    color: #426a7c;
    font-size: 11px;
    letter-spacing: 3px;
}

@media(max-width: 750px) {
    .main { grid-template-columns: 1fr; }
    .features { grid-template-columns: repeat(2, 1fr); }
    header { padding: 18px; }
    .logo { font-size: 19px; }
    .core { width: 180px; height: 180px; }
}
</style>
</head>

<body>

<header>
    <div class="logo">J.A.R.V.I.S.</div>
    <div class="status">● SYSTEM ONLINE</div>
</header>

<div class="container">

    <div class="top">
        <h1>PERSONAL AI INTERFACE</h1>
        <p>JUST A RATHER VERY INTELLIGENT SYSTEM</p>
        <div class="clock" id="clock">00:00:00</div>
    </div>

    <div class="main">

        <div class="panel core-panel" id="corePanel">
            <div class="core">
                <span>J</span>
            </div>
            <div class="core-label" id="coreLabel">SYSTEM READY</div>
            <div class="response" id="response">
                Good day. I am JARVIS. How may I assist you?
            </div>
            <button class="mic" onclick="listen()">🎙 ACTIVATE VOICE COMMAND</button>
        </div>

        <div class="panel">
            <div class="section-title">COMMAND CENTER</div>

            <div class="chat" id="chat">
                <div class="message jarvis">
                    JARVIS: Systems initialized. Awaiting your command, sir.
                </div>
            </div>

            <div class="controls">
                <input id="command" placeholder="Type a command..." 
                       onkeydown="if(event.key==='Enter') sendCommand()">
                <button onclick="sendCommand()">SEND</button>
            </div>

            <button class="mic" id="voiceToggle" onclick="toggleVoice()">
                🔊 VOICE: ON
            </button>
        </div>

    </div>

    <div class="section-title" style="margin-top:30px">
        QUICK ACTIONS
    </div>

    <div class="features">
        <div class="feature" onclick="runQuick('What time is it?')">🕒<br><br>TIME</div>
        <div class="feature" onclick="runQuick('Open Google')">🌐<br><br>GOOGLE</div>
        <div class="feature" onclick="runQuick('Open YouTube')">▶️<br><br>YOUTUBE</div>
        <div class="feature" onclick="runQuick('Tell me a joke')">😎<br><br>JOKE</div>
        <div class="feature" onclick="runQuick('Calculate 25 * 4')">🧮<br><br>CALCULATOR</div>
        <div class="feature" onclick="runQuick('What is your name?')">🤖<br><br>ABOUT</div>
        <div class="feature" onclick="runQuick('Help')">❓<br><br>HELP</div>
        <div class="feature" onclick="runQuick('What is the date?')">📅<br><br>DATE</div>
    </div>

    <div class="panel notes">
        <div class="section-title">PERSONAL MEMORY / NOTES</div>
        <textarea id="notes" placeholder="Write something important..."></textarea>
        <div class="note-buttons">
            <button onclick="saveNotes()">SAVE NOTES</button>
            <button onclick="clearNotes()">CLEAR</button>
        </div>
        <p id="noteStatus" style="color:#54ffb0;margin-top:10px;font-size:12px"></p>
    </div>

</div>

<footer>J.A.R.V.I.S. INTERFACE // ALL SYSTEMS OPERATIONAL</footer>

<script>
let voiceEnabled = true;

const clock = document.getElementById("clock");
const chat = document.getElementById("chat");
const responseBox = document.getElementById("response");
const corePanel = document.getElementById("corePanel");
const coreLabel = document.getElementById("coreLabel");

function updateClock() {
    const now = new Date();
    clock.textContent = now.toLocaleTimeString();
}
setInterval(updateClock, 1000);
updateClock();

function addMessage(text, type) {
    const div = document.createElement("div");
    div.className = "message " + type;
    div.textContent = (type === "user" ? "YOU: " : "JARVIS: ") + text;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

function speak(text) {
    if (!voiceEnabled || !("speechSynthesis" in window)) return;

    window.speechSynthesis.cancel();
    const speech = new SpeechSynthesisUtterance(text);
    speech.rate = 1;
    speech.pitch = 0.9;
    speechSynthesis.speak(speech);
}

function reply(text) {
    addMessage(text, "jarvis");
    responseBox.textContent = text;
    coreLabel.textContent = "PROCESSING COMPLETE";
    speak(text);
}

function toggleVoice() {
    voiceEnabled = !voiceEnabled;
    document.getElementById("voiceToggle").textContent =
        voiceEnabled ? "🔊 VOICE: ON" : "🔇 VOICE: OFF";

    if (!voiceEnabled && "speechSynthesis" in window) {
        speechSynthesis.cancel();
    }
}

function openSite(url, message) {
    window.open(url, "_blank");
    reply(message);
}

function calculate(expression) {
    const cleaned = expression.replace(/[^0-9+\-*/().% ]/g, "");
    if (!cleaned.trim()) return "I could not understand that calculation.";

    try {
        const result = Function('"use strict"; return (' + cleaned + ')')();
        if (!Number.isFinite(result)) return "That calculation is not valid.";
        return "The answer is " + result;
    } catch {
        return "Sorry, I could not calculate that.";
    }
}

function processCommand(command) {
    const text = command.toLowerCase().trim();

    if (!text) return;

    addMessage(command, "user");
    coreLabel.textContent = "ANALYZING COMMAND";

    if (text.includes("hello") || text.includes("hi jarvis")) {
        reply("Hello! All systems are functioning perfectly.");
    }

    else if (text.includes("time")) {
        reply("The current time is " + new Date().toLocaleTimeString());
    }

    else if (text.includes("date") || text.includes("day")) {
        reply("Today's date is " + new Date().toDateString());
    }

    else if (text.includes("open google")) {
        openSite("https://www.google.com", "Opening Google now.");
    }

    else if (text.includes("open youtube")) {
        openSite("https://www.youtube.com", "Opening YouTube now.");
    }

    else if (text.includes("open gmail")) {
        openSite("https://mail.google.com", "Opening Gmail.");
    }

    else if (text.includes("open wikipedia")) {
        openSite("https://www.wikipedia.org", "Opening Wikipedia.");
    }

    else if (text.includes("open github")) {
        openSite("https://github.com", "Opening GitHub.");
    }

    else if (text.startsWith("search youtube for ")) {
        const query = command.slice(19).trim();
        if (query) {
            openSite(
                "https://www.youtube.com/results?search_query=" + encodeURIComponent(query),
                "Searching YouTube for " + query
            );
        } else {
            reply("Please tell me what to search for.");
        }
    }

    else if (text.startsWith("search for ")) {
        const query = command.slice(11).trim();
        if (query) {
            openSite(
                "https://www.google.com/search?q=" + encodeURIComponent(query),
                "Searching Google for " + query
            );
        } else {
            reply("Please tell me what to search for.");
        }
    }

    else if (text.startsWith("calculate ")) {
        reply(calculate(command.slice(10)));
    }

    else if (text.startsWith("what is ") && /[0-9]/.test(text)) {
        reply(calculate(command.slice(8)));
    }

    else if (text.includes("your name")) {
        reply("I am JARVIS, your personal desktop assistant. At your service.");
    }

    else if (text.includes("who created you")) {
        reply("You did, sir. I am your custom-built JARVIS interface.");
    }

    else if (text.includes("joke")) {
        const jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why was the computer cold? It left its Windows open!",
            "I told my computer I needed a break. Now it will not stop sending me KitKat ads."
        ];
        reply(jokes[Math.floor(Math.random() * jokes.length)]);
    }

    else if (text.includes("how are you")) {
        reply("All systems operational. I am functioning at maximum capacity.");
    }

    else if (text.includes("help")) {
        reply("Try: open Google, open YouTube, search for cats, search YouTube for music, what time is it, what is the date, calculate 25 times 4, or tell me a joke.");
    }

    else if (text.includes("thank you")) {
        reply("Always happy to help. That is what I am here for.");
    }

    else {
        reply("I do not have a command for that yet. Type Help to see what I can do.");
    }
}

function sendCommand() {
    const input = document.getElementById("command");
    const value = input.value.trim();
    if (!value) return;
    input.value = "";
    processCommand(value);
}

function runQuick(command) {
    processCommand(command);
}

function listen() {
    const SpeechRecognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        reply("Voice recognition is not supported by this browser. Please use Google Chrome.");
        return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = "en-US";
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    coreLabel.textContent = "LISTENING...";
    corePanel.classList.add("listening");

    recognition.onresult = function(event) {
        const command = event.results[0][0].transcript;
        document.getElementById("command").value = command;
        processCommand(command);
    };

    recognition.onerror = function(event) {
        reply("Voice recognition error: " + event.error + ". Please try again.");
    };

    recognition.onend = function() {
        corePanel.classList.remove("listening");
        if (coreLabel.textContent === "LISTENING...") {
            coreLabel.textContent = "SYSTEM READY";
        }
    };

    recognition.start();
}

function saveNotes() {
    const notes = document.getElementById("notes").value;
    localStorage.setItem("jarvisNotes", notes);
    document.getElementById("noteStatus").textContent =
        "✓ Notes saved successfully!";
}

function clearNotes() {
    document.getElementById("notes").value = "";
    localStorage.removeItem("jarvisNotes");
    document.getElementById("noteStatus").textContent = "Notes cleared.";
}

document.getElementById("notes").value =
    localStorage.getItem("jarvisNotes") || "";

document.getElementById("command").focus();
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(debug=True)
