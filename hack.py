
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>NEON // COMMAND CENTER</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background: #030807;
    color: #00ff99;
    font-family: Consolas, monospace;
    overflow-x: hidden;
}

canvas {
    position: fixed;
    inset: 0;
    z-index: -1;
    opacity: .35;
}

header {
    padding: 25px 7%;
    display: flex;
    justify-content: space-between;
    border-bottom: 1px solid #00ff9944;
    background: #00100dcc;
}

.logo {
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 3px;
    text-shadow: 0 0 15px #00ff99;
}

.status {
    color: #00ff99;
    font-size: 12px;
}

main {
    width: 86%;
    margin: 45px auto;
}

h1 {
    font-size: clamp(30px, 6vw, 65px);
    letter-spacing: 5px;
    text-shadow: 0 0 25px #00ff99;
}

.subtitle {
    color: #6ca98d;
    margin: 12px 0 35px;
}

.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 20px;
}

.card {
    background: #06140fdd;
    border: 1px solid #00ff9955;
    padding: 25px;
    min-height: 135px;
    box-shadow: 0 0 20px #00ff9910;
    transition: .3s;
}

.card:hover {
    transform: translateY(-5px);
    border-color: #00ff99;
    box-shadow: 0 0 25px #00ff9933;
}

.card h3 {
    font-size: 13px;
    color: #76aa91;
}

.number {
    font-size: 30px;
    margin-top: 20px;
    text-shadow: 0 0 12px #00ff99;
}

.clock {
    font-size: 38px;
    margin: 30px 0;
    text-shadow: 0 0 20px #00ff99;
}

.terminal {
    margin-top: 30px;
    border: 1px solid #00ff9977;
    background: #020a07ee;
    padding: 25px;
}

.terminal h2 {
    font-size: 16px;
    margin-bottom: 18px;
}

.output {
    min-height: 120px;
    max-height: 200px;
    overflow-y: auto;
    color: #9affc8;
    font-size: 13px;
    line-height: 1.8;
}

.input-area {
    display: flex;
    margin-top: 15px;
}

input {
    flex: 1;
    min-width: 0;
    background: transparent;
    border: 1px solid #00ff9966;
    color: #00ff99;
    padding: 12px;
    outline: none;
    font-family: inherit;
}

button {
    background: #00ff99;
    color: #00170d;
    border: none;
    padding: 12px 20px;
    cursor: pointer;
    font-weight: bold;
    font-family: inherit;
    transition: .2s;
}

button:hover {
    background: white;
    box-shadow: 0 0 20px #00ff99;
}

.actions {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin-top: 25px;
}

footer {
    text-align: center;
    padding: 30px;
    color: #467a60;
    font-size: 11px;
}

@media(max-width:600px) {
    header { padding: 20px; }
    main { width: 90%; }
    .logo { font-size: 16px; }
}
</style>
</head>

<body>

<canvas id="matrix"></canvas>

<header>
    <div class="logo">NEON // SYSTEM</div>
    <div class="status">● SYSTEM ONLINE</div>
</header>

<main>

    <h1>COMMAND CENTER</h1>
    <p class="subtitle">WELCOME BACK, OPERATOR. YOUR DIGITAL WORLD AWAITS.</p>

    <div class="clock" id="clock">00:00:00</div>

    <section class="grid">

        <div class="card">
            <h3>NETWORK STATUS</h3>
            <div class="number">ONLINE</div>
        </div>

        <div class="card">
            <h3>SECURITY STATUS</h3>
            <div class="number">ACTIVE</div>
        </div>

        <div class="card">
            <h3>RANDOM SIGNAL</h3>
            <div class="number" id="signal">---</div>
        </div>

        <div class="card">
            <h3>SESSION</h3>
            <div class="number" id="session">READY</div>
        </div>

    </section>

    <section class="terminal">
        <h2> > TERMINAL ACCESS</h2>

        <div class="output" id="output">
            > NEON interface initialized.<br>
            > Type HELP to see available commands.
        </div>

        <div class="input-area">
            <input id="command" placeholder="Enter command..." autocomplete="off">
            <button onclick="runCommand()">EXECUTE</button>
        </div>
    </section>

    <div class="actions">
        <button onclick="newSignal()">GENERATE SIGNAL</button>
        <button onclick="changeMode()">CHANGE MODE</button>
        <button onclick="clearTerminal()">CLEAR TERMINAL</button>
    </div>

</main>

<footer>
    NEON COMMAND CENTER // BUILT WITH FLASK
</footer>

<script>

// DIGITAL CLOCK
function updateClock() {
    document.getElementById("clock").textContent =
        new Date().toLocaleTimeString();
}
setInterval(updateClock, 1000);
updateClock();

// RANDOM SIGNAL
function newSignal() {
    document.getElementById("signal").textContent =
        Math.floor(Math.random() * 90000 + 10000);
}
newSignal();

// MODE SWITCH
let dark = true;

function changeMode() {
    dark = !dark;
    document.body.style.background = dark ? "#030807" : "#101b24";
    document.getElementById("session").textContent =
        dark ? "DARK MODE" : "BLUE MODE";
}

// TERMINAL
const output = document.getElementById("output");
const input = document.getElementById("command");

function print(text) {
    output.innerHTML += "<br>> " + text;
    output.scrollTop = output.scrollHeight;
}

function runCommand() {
    let cmd = input.value.trim().toLowerCase();

    if (!cmd) return;

    print("operator: " + cmd);

    const commands = {
        "help": "Commands: HELP, TIME, DATE, STATUS, HELLO, ABOUT, CLEAR",
        "hello": "Hello, operator! Welcome to NEON.",
        "time": "Current time: " + new Date().toLocaleTimeString(),
        "date": "Current date: " + new Date().toLocaleDateString(),
        "status": "Interface operational. All visual systems active.",
        "about": "NEON is a futuristic Flask-powered dashboard."
    };

    if (cmd === "clear") {
        clearTerminal();
    } else {
        print(commands[cmd] || "Unknown command. Type HELP.");
    }

    input.value = "";
}

input.addEventListener("keydown", function(e) {
    if (e.key === "Enter") runCommand();
});

function clearTerminal() {
    output.innerHTML = "> Terminal cleared.";
}

// MATRIX ANIMATION
const canvas = document.getElementById("matrix");
const ctx = canvas.getContext("2d");

function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
}
resize();
window.addEventListener("resize", resize);

const chars = "01ABCDEFGHIJKLMNOPQRSTUVWXYZ";
let drops = [];

function setupDrops() {
    drops = Array(Math.ceil(canvas.width / 18)).fill(1);
}
setupDrops();

window.addEventListener("resize", setupDrops);

function drawMatrix() {
    ctx.fillStyle = "rgba(3, 8, 7, 0.08)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.fillStyle = "#00ff99";
    ctx.font = "15px monospace";

    drops.forEach((y, i) => {
        const char = chars[Math.floor(Math.random() * chars.length)];
        ctx.fillText(char, i * 18, y * 18);

        if (y * 18 > canvas.height && Math.random() > 0.975) {
            drops[i] = 0;
        }

        drops[i]++;
    });
}

setInterval(drawMatrix, 45);

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)
