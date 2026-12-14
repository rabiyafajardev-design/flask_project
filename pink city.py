
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r"""
<!DOCTYPE html>
<html>
<head>
<title>NEON CITY 2077</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    overflow: hidden;
    background: #03030c;
    color: white;
    font-family: Consolas, monospace;
}

canvas {
    display: block;
    width: 100vw;
    height: 100vh;
}

#hud {
    position: fixed;
    top: 20px;
    left: 22px;
    z-index: 2;
    pointer-events: none;
    text-shadow: 0 0 12px cyan;
}

#hud h1 {
    color: #00f7ff;
    font-size: 23px;
    letter-spacing: 4px;
    margin: 0;
}

#hud p {
    color: #b6faff;
    font-size: 12px;
}

#help {
    position: fixed;
    bottom: 20px;
    left: 20px;
    background: #080b20cc;
    border: 1px solid #00eaff88;
    padding: 14px;
    color: #b9faff;
    font-size: 12px;
    line-height: 1.8;
    z-index: 3;
}

#location {
    position: fixed;
    top: 20px;
    right: 22px;
    color: #ff40d8;
    text-align: right;
    font-size: 12px;
    text-shadow: 0 0 12px #ff40d8;
}

#start {
    position: fixed;
    inset: 0;
    background: #03030ce8;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    z-index: 5;
    text-align: center;
}

#start h1 {
    font-size: clamp(35px, 7vw, 75px);
    color: #00f7ff;
    text-shadow: 0 0 30px cyan;
    letter-spacing: 5px;
}

#start p {
    color: #ff64df;
    letter-spacing: 3px;
}

button {
    background: #00eaff;
    color: #03030c;
    padding: 15px 35px;
    border: none;
    font-weight: bold;
    font-family: inherit;
    cursor: pointer;
    margin-top: 20px;
    box-shadow: 0 0 25px #00eaff;
}

#crosshair {
    position: fixed;
    left: 50%;
    top: 50%;
    transform: translate(-50%, -50%);
    color: #00ffff;
    font-size: 20px;
    pointer-events: none;
}

@media(max-width:600px) {
    #help { font-size: 10px; }
    #hud h1 { font-size: 16px; }
}
</style>
</head>

<body>

<canvas id="city"></canvas>

<div id="hud">
    <h1>NEON CITY 2077</h1>
    <p>EXPLORATION SYSTEM ONLINE</p>
    <p id="speed">SPEED: 0</p>
</div>

<div id="location">
    SECTOR 07<br>
    NIGHT CITY<br>
    <span id="clock"></span>
</div>

<div id="crosshair">+</div>

<div id="help">
    <b>CONTROLS</b><br>
    W / ↑ : MOVE FORWARD<br>
    S / ↓ : MOVE BACKWARD<br>
    A / ← : MOVE LEFT<br>
    D / → : MOVE RIGHT<br>
    MOUSE : LOOK AROUND<br>
    SHIFT : RUN<br>
    ESC : RELEASE MOUSE
</div>

<div id="start">
    <h1>NEON CITY</h1>
    <p>WELCOME TO THE YEAR 2077</p>
    <p>YOUR CITY. YOUR WORLD. YOUR ADVENTURE.</p>
    <button id="play">ENTER THE CITY</button>
</div>

<script>
const canvas = document.getElementById("city");
const ctx = canvas.getContext("2d");

let W, H;
function resize() {
    W = canvas.width = innerWidth;
    H = canvas.height = innerHeight;
}
resize();
window.addEventListener("resize", resize);

let player = {x: 0, z: 0, angle: 0};
let keys = {};
let playing = false;
let rain = [];
let cars = [];
let time = 0;

const FOV = 500;
const buildings = [];

for (let x = -5; x <= 5; x++) {
    for (let z = 2; z <= 16; z++) {
        if (Math.abs(x) < 1.3) continue;

        buildings.push({
            x: x * 13 + (Math.random() - .5) * 2,
            z: z * 13 + 5,
            w: 8 + Math.random() * 3,
            d: 7 + Math.random() * 3,
            h: 15 + Math.random() * 60,
            color: Math.random() > .5 ? "#102050" : "#251044",
            neon: Math.random() > .5 ? "#00eaff" : "#ff24c8"
        });
    }
}

for (let i = 0; i < 160; i++) {
    rain.push({
        x: Math.random() * 2000,
        y: Math.random() * 1000,
        length: 8 + Math.random() * 15
    });
}

for (let i = 0; i < 8; i++) {
    cars.push({
        x: -70 + Math.random() * 140,
        z: 30 + Math.random() * 150,
        direction: Math.random() > .5 ? 1 : -1,
        color: Math.random() > .5 ? "#00ffff" : "#ff35cc",
        speed: .08 + Math.random() * .12
    });
}

function project(x, y, z) {
    let dx = x - player.x;
    let dz = z - player.z;

    let c = Math.cos(player.angle);
    let s = Math.sin(player.angle);

    let rx = dx * c - dz * s;
    let rz = dx * s + dz * c;

    if (rz < 1) return null;

    return {
        x: W / 2 + rx * FOV / rz,
        y: H * .55 - y * FOV / rz,
        depth: rz
    };
}

function polygon(points, color) {
    if (points.some(p => !p)) return;
    ctx.beginPath();
    ctx.moveTo(points[0].x, points[0].y);
    for (let p of points.slice(1)) ctx.lineTo(p.x, p.y);
    ctx.closePath();
    ctx.fillStyle = color;
    ctx.fill();
}

function drawSky() {
    let sky = ctx.createLinearGradient(0, 0, 0, H);
    sky.addColorStop(0, "#030312");
    sky.addColorStop(.55, "#17103b");
    sky.addColorStop(1, "#08091c");

    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, W, H);

    // Distant glowing moon
    ctx.shadowBlur = 40;
    ctx.shadowColor = "#ff3acb";
    ctx.fillStyle = "#ff64cf";
    ctx.beginPath();
    ctx.arc(W * .78, H * .19, 35, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;

    // Stars
    for (let i = 0; i < 100; i++) {
        let x = (i * 173) % W;
        let y = (i * 97) % (H * .42);
        ctx.fillStyle = "#a8eaff";
        ctx.fillRect(x, y, 2, 2);
    }
}

function drawGround() {
    let horizon = H * .55;

    ctx.fillStyle = "#080817";
    ctx.fillRect(0, horizon, W, H - horizon);

    // Perspective road
    for (let i = -12; i <= 12; i++) {
        let a = project(i * 4, 0, 1);
        let b = project(i * 4, 0, 220);
        if (!a || !b) continue;

        ctx.strokeStyle = i === 0 ? "#ff26c9" : "#123c73";
        ctx.lineWidth = i === 0 ? 3 : 1;
        ctx.beginPath();
        ctx.moveTo(a.x, a.y);
        ctx.lineTo(b.x, b.y);
        ctx.stroke();
    }

    for (let z = 5; z < 230; z += 8) {
        let a = project(-55, 0, z);
        let b = project(55, 0, z);
        if (!a || !b) continue;

        ctx.strokeStyle = "#15305c";
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(a.x, a.y);
        ctx.lineTo(b.x, b.y);
        ctx.stroke();
    }

    // Road center markings
    for (let z = 8; z < 180; z += 16) {
        let a = project(0, .05, z);
        let b = project(0, .05, z + 7);
        if (!a || !b) continue;

        ctx.strokeStyle = "#00eaff";
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(a.x, a.y);
        ctx.lineTo(b.x, b.y);
        ctx.stroke();
    }
}

function drawBuilding(b) {
    let x = b.x, z = b.z, w = b.w, d = b.d, h = b.h;

    let corners = [
        [x-w/2,0,z-d/2], [x+w/2,0,z-d/2],
        [x+w/2,0,z+d/2], [x-w/2,0,z+d/2],
        [x-w/2,h,z-d/2], [x+w/2,h,z-d/2],
        [x+w/2,h,z+d/2], [x-w/2,h,z+d/2]
    ];

    let p = corners.map(v => project(...v));
    if (p.some(v => !v)) return;

    if (p[0].depth < 2) return;

    // Side and front faces
    polygon([p[0],p[1],p[5],p[4]], "#102047");
    polygon([p[1],p[2],p[6],p[5]], "#20103b");
    polygon([p[4],p[5],p[6],p[7]], "#263c73");

    // Neon roof outline
    ctx.strokeStyle = b.neon;
    ctx.lineWidth = 2;
    ctx.shadowColor = b.neon;
    ctx.shadowBlur = 12;
    ctx.beginPath();
    [p[4],p[5],p[6],p[7],p[4]].forEach((v,i) => {
        if (i === 0) ctx.moveTo(v.x,v.y);
        else ctx.lineTo(v.x,v.y);
    });
    ctx.stroke();
    ctx.shadowBlur = 0;

    // Building windows
    for (let row = 1; row < 7; row++) {
        for (let col = 1; col < 4; col++) {
            let fx = col / 4;
            let fy = row / 7;

            let top = {
                x: p[0].x * (1-fx) + p[1].x * fx,
                y: p[4].y * (1-fy) + p[0].y * fy
            };

            let px = top.x;
            let py = p[0].y + (p[4].y-p[0].y) * fy;

            ctx.fillStyle = Math.random() > .997 ? "#ffffff" : b.neon;
            ctx.globalAlpha = .55;
            ctx.fillRect(px, py, Math.max(1, 20 / p[0].depth), Math.max(1, 15 / p[0].depth));
            ctx.globalAlpha = 1;
        }
    }
}

function drawCars() {
    cars.forEach(car => {
        car.x += car.direction * car.speed;

        if (car.x > 85) car.x = -85;
        if (car.x < -85) car.x = 85;

        let p = project(car.x, 5, car.z);
        if (!p) return;

        let size = Math.max(2, 650 / p.depth);

        ctx.save();
        ctx.shadowColor = car.color;
        ctx.shadowBlur = 20;
        ctx.fillStyle = car.color;

        ctx.fillRect(p.x-size, p.y-size*.2, size*2, size*.4);

        ctx.fillStyle = "#ffffff";
        ctx.fillRect(p.x-size*.5, p.y-size*.2, size, size*.15);

        ctx.restore();
    });
}

function drawRain() {
    ctx.strokeStyle = "#76dfff88";
    ctx.lineWidth = 1;

    rain.forEach(r => {
        r.y += 12;
        r.x -= 3;

        if (r.y > H) {
            r.y = -20;
            r.x = Math.random() * W;
        }

        ctx.beginPath();
        ctx.moveTo(r.x, r.y);
        ctx.lineTo(r.x - 4, r.y + r.length);
        ctx.stroke();
    });
}

function update() {
    let speed = keys["Shift"] ? .45 : .23;

    let forward = 0;
    let sideways = 0;

    if (keys["w"] || keys["ArrowUp"]) forward++;
    if (keys["s"] || keys["ArrowDown"]) forward--;
    if (keys["a"] || keys["ArrowLeft"]) sideways--;
    if (keys["d"] || keys["ArrowRight"]) sideways++;

    player.x += Math.sin(player.angle) * forward * speed;
    player.z += Math.cos(player.angle) * forward * speed;

    player.x += Math.cos(player.angle) * sideways * speed;
    player.z -= Math.sin(player.angle) * sideways * speed;

    document.getElementById("speed").textContent =
        "SPEED: " + (forward || sideways ? (keys["Shift"] ? "RUNNING" : "WALKING") : "0");
}

function draw() {
    time++;
    update();

    drawSky();
    drawGround();

    // Draw distant buildings first
    let visible = buildings.slice().sort((a,b) => {
        let da = Math.hypot(a.x-player.x, a.z-player.z);
        let db = Math.hypot(b.x-player.x, b.z-player.z);
        return db-da;
    });

    visible.forEach(drawBuilding);
    drawCars();
    drawRain();

    requestAnimationFrame(draw);
}

window.addEventListener("keydown", e => {
    keys[e.key] = true;
    if (["ArrowUp","ArrowDown","ArrowLeft","ArrowRight"," "].includes(e.key)) e.preventDefault();
});

window.addEventListener("keyup", e => keys[e.key] = false);

canvas.addEventListener("click", () => {
    if (playing && document.pointerLockElement !== canvas) {
        canvas.requestPointerLock?.();
    }
});

document.addEventListener("mousemove", e => {
    if (playing && document.pointerLockElement === canvas) {
        player.angle += e.movementX * .003;
    }
});

document.getElementById("play").onclick = () => {
    playing = true;
    document.getElementById("start").style.display = "none";
    canvas.requestPointerLock?.();
};

function updateClock() {
    document.getElementById("clock").textContent =
        new Date().toLocaleTimeString();
}
setInterval(updateClock, 1000);
updateClock();

draw();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(debug=True)
