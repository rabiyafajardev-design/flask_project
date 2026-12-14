
from flask import Flask, render_template_string

app = Flask(__name__)

GAME = r"""
<!DOCTYPE html>
<html>
<head>
<title>Cricket Champions</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    background: #06170d;
    color: white;
    font-family: Arial, sans-serif;
    text-align: center;
}

header {
    padding: 18px;
    background: #071e12;
    border-bottom: 2px solid #d6b44b;
}

h1 {
    margin: 0;
    color: #f6d76b;
    letter-spacing: 3px;
}

.subtitle {
    color: #b4d8b9;
    font-size: 12px;
    margin-top: 7px;
}

.scoreboard {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 12px;
    padding: 15px;
}

.scorebox {
    background: #102c1b;
    border: 1px solid #bda54b;
    border-radius: 8px;
    min-width: 110px;
    padding: 12px;
}

.scorebox small {
    color: #b4d8b9;
    display: block;
}

.scorebox strong {
    display: block;
    font-size: 25px;
    color: #ffdc72;
    margin-top: 5px;
}

.game-area {
    width: min(950px, 96%);
    margin: auto;
}

canvas {
    width: 100%;
    display: block;
    background: #276b35;
    border: 3px solid #c9a74a;
    border-radius: 8px;
    touch-action: manipulation;
}

.message {
    min-height: 35px;
    margin: 12px;
    color: #ffe38b;
    font-size: 18px;
    font-weight: bold;
}

.controls {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 10px;
    padding: 12px;
}

button {
    border: none;
    border-radius: 7px;
    padding: 13px 19px;
    font-size: 14px;
    font-weight: bold;
    cursor: pointer;
    background: #f0ca54;
    color: #102516;
}

button:hover {
    background: white;
    transform: translateY(-2px);
}

button:disabled {
    opacity: .4;
    cursor: not-allowed;
}

#hit {
    background: #e83c3c;
    color: white;
    padding: 16px 35px;
    font-size: 19px;
}

#hit:disabled {
    background: #555;
}

.instructions {
    color: #b8d7bc;
    font-size: 13px;
    padding: 15px;
}

footer {
    color: #91aa91;
    padding: 20px;
    font-size: 12px;
}

@media(max-width:500px) {
    .scorebox { min-width: 85px; padding: 8px; }
    .scorebox strong { font-size: 20px; }
    button { padding: 12px; }
}
</style>
</head>

<body>

<header>
    <h1>🏏 CRICKET CHAMPIONS</h1>
    <div class="subtitle">WORLD CUP EDITION • THE ULTIMATE BATTING CHALLENGE</div>
</header>

<div class="scoreboard">
    <div class="scorebox">
        <small>SCORE</small>
        <strong id="score">0/0</strong>
    </div>
    <div class="scorebox">
        <small>OVERS</small>
        <strong id="overs">0.0</strong>
    </div>
    <div class="scorebox">
        <small>RUN RATE</small>
        <strong id="rate">0.00</strong>
    </div>
    <div class="scorebox">
        <small>LAST BALL</small>
        <strong id="last">-</strong>
    </div>
</div>

<div class="game-area">
    <canvas id="game" width="900" height="510"></canvas>

    <div class="message" id="message">
        Welcome! Press START MATCH to begin.
    </div>

    <div class="controls">
        <button onclick="startMatch()">START / RESTART</button>
        <button onclick="newBall()" id="bowl" disabled>NEXT BALL</button>
        <button id="hit" onclick="hitBall()" disabled>🏏 HIT!</button>
    </div>

    <div class="controls">
        <button onclick="direction='left'">⬅ LEFT SHOT</button>
        <button onclick="direction='straight'">⬆ STRAIGHT</button>
        <button onclick="direction='right'">RIGHT SHOT ➡</button>
    </div>

    <div class="instructions">
        SPACE = HIT THE BALL &nbsp; | &nbsp;
        LEFT / RIGHT ARROWS = SHOT DIRECTION<br>
        Time your shot carefully. Perfect timing can earn you a SIX!
    </div>
</div>

<footer>
    CRICKET CHAMPIONS • BUILT WITH FLASK
</footer>

<script>
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const scoreEl = document.getElementById("score");
const oversEl = document.getElementById("overs");
const rateEl = document.getElementById("rate");
const lastEl = document.getElementById("last");
const message = document.getElementById("message");
const hitButton = document.getElementById("hit");
const bowlButton = document.getElementById("bowl");

let runs = 0;
let wickets = 0;
let balls = 0;
let state = "waiting";
let ball = null;
let direction = "straight";
let resultText = "";
let resultTimer = 0;
let shot = null;
let matchOver = false;
let particles = [];

const maxBalls = 30;

function updateScore() {
    scoreEl.textContent = runs + "/" + wickets;

    oversEl.textContent =
        Math.floor(balls / 6) + "." + (balls % 6);

    rateEl.textContent =
        balls ? (runs / (balls / 6)).toFixed(2) : "0.00";

    hitButton.disabled = state !== "bowling";
    bowlButton.disabled = state !== "waiting" || matchOver;
}

function startMatch() {
    runs = 0;
    wickets = 0;
    balls = 0;
    state = "waiting";
    matchOver = false;
    ball = null;
    shot = null;
    particles = [];

    lastEl.textContent = "-";
    message.textContent = "Match started! Get ready to bat.";

    updateScore();
    newBall();
}

function newBall() {
    if (matchOver || state !== "waiting") return;

    state = "bowling";

    let speed = 3.8 + Math.random() * 1.8;

    ball = {
        x: 450 + (Math.random() - .5) * 65,
        y: 155,
        speed: speed,
        startX: 450 + (Math.random() - .5) * 65,
        curve: (Math.random() - .5) * 30,
        size: 5
    };

    direction = "straight";

    message.textContent = "Bowler is running in... WATCH THE BALL!";
    updateScore();
}

function hitBall() {
    if (state !== "bowling" || !ball) return;

    let timing = Math.abs(ball.y - 390);

    if (timing > 85) {
        wickets++;
        lastEl.textContent = "W";
        message.textContent = "BOWLED! You missed the ball!";
        finishDelivery("out");
        return;
    }

    let quality = timing < 13 ? "perfect" :
                  timing < 34 ? "good" : "poor";

    let baseRuns;

    if (quality === "perfect") {
        baseRuns = 6;
    } else if (quality === "good") {
        baseRuns = 4;
    } else {
        baseRuns = Math.random() < .5 ? 1 : 2;
    }

    // Direction influences the animation, not the run result.
    let dx = direction === "left" ? -1 :
             direction === "right" ? 1 : 0;

    shot = {
        x: ball.x,
        y: ball.y,
        dx: dx,
        dy: -1,
        frames: 0,
        runs: baseRuns
    };

    state = "shot";
    message.textContent =
        quality === "perfect" ? "PERFECT TIMING! WHAT A SHOT!" :
        quality === "good" ? "GOOD SHOT!" : "POOR TIMING!";

    updateScore();
}

function finishDelivery(type) {
    state = "waiting";
    ball = null;
    shot = null;

    balls++;

    if (balls >= maxBalls || wickets >= 10) {
        matchOver = true;
        state = "finished";
        message.textContent =
            "🏆 INNINGS COMPLETE! FINAL SCORE: " +
            runs + "/" + wickets;
    }

    updateScore();
}

function completeShot() {
    if (!shot) return;

    let scored = shot.runs;

    runs += scored;
    lastEl.textContent = scored;

    message.textContent =
        scored === 6 ? "SIX!!! MASSIVE HIT! 🚀" :
        scored === 4 ? "FOUR! BEAUTIFUL BOUNDARY!" :
        scored + " RUN(S)!";

    for (let i = 0; i < 22; i++) {
        particles.push({
            x: shot.x,
            y: shot.y,
            vx: (Math.random() - .5) * 9,
            vy: (Math.random() - .5) * 9,
            life: 1
        });
    }

    finishDelivery("runs");
}

function drawField() {
    // Grass
    ctx.fillStyle = "#27733c";
    ctx.fillRect(0, 0, 900, 510);

    // Grass stripes
    for (let i = 0; i < 9; i++) {
        ctx.fillStyle = i % 2 ? "#2b7940" : "#246a36";
        ctx.fillRect(i * 100, 0, 50, 510);
    }

    // Boundary
    ctx.strokeStyle = "#e8d77c";
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.ellipse(450, 255, 420, 235, 0, 0, Math.PI * 2);
    ctx.stroke();

    // Pitch
    ctx.fillStyle = "#bda27b";
    ctx.fillRect(365, 90, 170, 330);

    ctx.fillStyle = "#d4bc91";
    ctx.fillRect(390, 90, 120, 330);

    // Creases
    ctx.strokeStyle = "white";
    ctx.lineWidth = 3;

    [155, 385].forEach(y => {
        ctx.beginPath();
        ctx.moveTo(375, y);
        ctx.lineTo(525, y);
        ctx.stroke();
    });

    // Fielders
    const fielders = [
        [140,130],[750,120],[200,380],[690,370],
        [300,60],[600,60],[80,260],[820,260]
    ];

    fielders.forEach(([x,y]) => {
        drawPlayer(x,y,"#f5dc45",.65);
    });
}

function drawWickets(x,y) {
    ctx.strokeStyle = "#f8e6bc";
    ctx.lineWidth = 4;

    for (let i = -1; i <= 1; i++) {
        ctx.beginPath();
        ctx.moveTo(x+i*9,y);
        ctx.lineTo(x+i*9,y-32);
        ctx.stroke();
    }

    ctx.beginPath();
    ctx.moveTo(x-12,y-33);
    ctx.lineTo(x+12,y-33);
    ctx.stroke();
}

function drawPlayer(x,y,color,scale=1) {
    ctx.save();
    ctx.translate(x,y);
    ctx.scale(scale,scale);

    // Head
    ctx.fillStyle = "#d99b72";
    ctx.beginPath();
    ctx.arc(0,-28,10,0,Math.PI*2);
    ctx.fill();

    // Helmet
    ctx.fillStyle = "#152c50";
    ctx.beginPath();
    ctx.arc(0,-32,11,Math.PI,Math.PI*2);
    ctx.fill();

    // Body
    ctx.fillStyle = color;
    ctx.fillRect(-11,-18,22,35);

    // Legs
    ctx.strokeStyle = "#f1f1f1";
    ctx.lineWidth = 6;

    ctx.beginPath();
    ctx.moveTo(-5,17);
    ctx.lineTo(-9,39);
    ctx.moveTo(5,17);
    ctx.lineTo(9,39);
    ctx.stroke();

    // Arms
    ctx.strokeStyle = "#d99b72";
    ctx.lineWidth = 6;

    ctx.beginPath();
    ctx.moveTo(-10,-12);
    ctx.lineTo(-18,5);
    ctx.moveTo(10,-12);
    ctx.lineTo(17,2);
    ctx.stroke();

    ctx.restore();
}

function drawBat() {
    ctx.save();
    ctx.translate(465,385);
    ctx.rotate(state === "shot" ? -.8 : -.25);

    ctx.strokeStyle = "#dfbd78";
    ctx.lineWidth = 9;
    ctx.lineCap = "round";

    ctx.beginPath();
    ctx.moveTo(0,10);
    ctx.lineTo(35,-65);
    ctx.stroke();

    ctx.restore();
}

function drawBall() {
    if (!ball) return;

    ctx.save();
    ctx.shadowBlur = 12;
    ctx.shadowColor = "red";

    ctx.fillStyle = "#d92736";
    ctx.beginPath();
    ctx.arc(ball.x,ball.y,ball.size,0,Math.PI*2);
    ctx.fill();

    ctx.strokeStyle = "white";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.arc(ball.x,ball.y,ball.size*.6,0,Math.PI);
    ctx.stroke();

    ctx.restore();
}

function drawShot() {
    if (!shot) return;

    ctx.fillStyle = "#e52d36";
    ctx.shadowBlur = 15;
    ctx.shadowColor = "red";

    ctx.beginPath();
    ctx.arc(shot.x,shot.y,6,0,Math.PI*2);
    ctx.fill();

    ctx.shadowBlur = 0;
}

function drawParticles() {
    particles.forEach(p => {
        p.x += p.vx;
        p.y += p.vy;
        p.life -= .025;

        ctx.globalAlpha = Math.max(0,p.life);
        ctx.fillStyle = "#ffe36d";
        ctx.fillRect(p.x,p.y,4,4);
    });

    ctx.globalAlpha = 1;
    particles = particles.filter(p=>p.life>0);
}

function animate() {
    drawField();

    // Bowler at the far end
    drawPlayer(450,140,"#e7e9ee",.9);
    drawWickets(450,165);

    // Batsman at the near end
    drawPlayer(450,420,"#f2f2f2",1.05);
    drawBat();
    drawWickets(450,425);

    // Shot and ball
    drawBall();
    drawShot();
    drawParticles();

    // Update ball delivery
    if (state === "bowling" && ball) {
        ball.y += ball.speed;
        ball.x += (450-ball.x)*.006 + ball.curve*.0005;

        if (ball.y > 455) {
            wickets++;
            lastEl.textContent = "W";
            message.textContent = "BOWLED! You missed your shot!";
            finishDelivery("out");
        }
    }

    // Update hit ball
    if (state === "shot" && shot) {
        shot.frames++;
        shot.y -= 7;
        shot.x += shot.dx * 6;

        if (shot.frames > 45) {
            completeShot();
        }
    }

    requestAnimationFrame(animate);
}

document.addEventListener("keydown",e=>{
    if (e.code === "Space") {
        e.preventDefault();
        hitBall();
    }

    if (e.key === "ArrowLeft") direction = "left";
    if (e.key === "ArrowRight") direction = "right";
    if (e.key === "ArrowUp") direction = "straight";
});

startMatch();
animate();
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(GAME)

if __name__ == "__main__":
    app.run(debug=True)
