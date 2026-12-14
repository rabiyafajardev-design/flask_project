
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r"""
<!DOCTYPE html>
<html>
<head>
<title>GALAXY X | Space Explorer</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    background: #02020b;
    color: white;
    font-family: Consolas, monospace;
    overflow: hidden;
}

canvas {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
}

#ui {
    position: fixed;
    inset: 0;
    pointer-events: none;
}

header {
    position: absolute;
    top: 22px;
    left: 30px;
}

header h1 {
    color: #a78bfa;
    font-size: 27px;
    letter-spacing: 6px;
    text-shadow: 0 0 20px #8b5cf6;
    margin: 0;
}

header p {
    color: #9ca3af;
    font-size: 10px;
    letter-spacing: 3px;
}

#coordinates {
    position: absolute;
    right: 30px;
    top: 25px;
    color: #67e8f9;
    text-align: right;
    font-size: 12px;
    line-height: 2;
}

#info {
    position: absolute;
    bottom: 30px;
    left: 30px;
    width: min(350px, calc(100vw - 60px));
    padding: 20px;
    background: #08091cce;
    border: 1px solid #8b5cf666;
    backdrop-filter: blur(10px);
    box-shadow: 0 0 30px #8b5cf622;
}

#info h2 {
    color: #c4b5fd;
    margin-top: 0;
    letter-spacing: 3px;
}

#info p {
    color: #b6b9d5;
    font-size: 12px;
    line-height: 1.8;
}

#hint {
    position: absolute;
    bottom: 35px;
    right: 30px;
    color: #a5b4fc;
    text-align: right;
    font-size: 11px;
    line-height: 2;
}

#start {
    position: fixed;
    inset: 0;
    background: #02020be8;
    z-index: 10;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
}

#start h1 {
    font-size: clamp(40px, 8vw, 85px);
    color: #c4b5fd;
    text-shadow: 0 0 40px #8b5cf6;
    letter-spacing: 8px;
    margin: 10px;
}

#start p {
    color: #67e8f9;
    letter-spacing: 4px;
    font-size: 12px;
}

button {
    pointer-events: auto;
    background: linear-gradient(90deg, #8b5cf6, #06b6d4);
    color: white;
    padding: 15px 32px;
    border: 0;
    font-family: inherit;
    font-weight: bold;
    letter-spacing: 2px;
    cursor: pointer;
    margin-top: 25px;
    box-shadow: 0 0 25px #8b5cf677;
}

button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 40px #06b6d4;
}

#planetButtons {
    position: absolute;
    top: 125px;
    left: 30px;
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    max-width: 300px;
    pointer-events: auto;
}

#planetButtons button {
    margin: 0;
    padding: 9px 12px;
    font-size: 10px;
    background: #11122dcc;
    border: 1px solid #8b5cf677;
}

@media(max-width:600px) {
    header { left: 15px; top: 15px; }
    header h1 { font-size: 19px; }
    #coordinates { right: 15px; font-size: 10px; }
    #planetButtons { left: 15px; top: 100px; max-width: 240px; }
    #hint { display: none; }
    #info { left: 15px; bottom: 15px; }
}
</style>
</head>

<body>

<canvas id="space"></canvas>

<div id="ui">

<header>
    <h1>GALAXY X</h1>
    <p>INTERSTELLAR EXPLORATION SYSTEM</p>
</header>

<div id="coordinates">
    GALAXY: MILKY WAY<br>
    MISSION: EXPLORATION<br>
    TIME: <span id="clock"></span>
</div>

<div id="planetButtons">
    <button onclick="selectPlanet(0)">MERCURY</button>
    <button onclick="selectPlanet(1)">VENUS</button>
    <button onclick="selectPlanet(2)">EARTH</button>
    <button onclick="selectPlanet(3)">MARS</button>
    <button onclick="selectPlanet(4)">JUPITER</button>
    <button onclick="selectPlanet(5)">SATURN</button>
    <button onclick="selectPlanet(6)">URANUS</button>
    <button onclick="selectPlanet(7)">NEPTUNE</button>
</div>

<div id="info">
    <h2 id="planetName">WELCOME, EXPLORER</h2>
    <p id="planetText">
        Welcome to Galaxy X. Explore our solar system.
        Click any planet to discover its secrets.
    </p>
</div>

<div id="hint">
    CLICK A PLANET TO EXPLORE<br>
    MOVE YOUR MOUSE TO GUIDE THE SHIP<br>
    SCROLL TO ZOOM
</div>

</div>

<div id="start">
    <p>THE UNIVERSE IS WAITING</p>
    <h1>GALAXY X</h1>
    <p>YOUR JOURNEY BEGINS HERE</p>
    <button id="launch">LAUNCH MISSION 🚀</button>
</div>

<script>
const canvas = document.getElementById("space");
const ctx = canvas.getContext("2d");

let W, H, dpr;

function resize() {
    dpr = Math.min(devicePixelRatio || 1, 2);
    W = innerWidth;
    H = innerHeight;
    canvas.width = W * dpr;
    canvas.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
}
resize();
window.addEventListener("resize", resize);

const planets = [
    {name:"MERCURY", color:"#aaa69f", size:9, distance:85,
     text:"The smallest planet in our solar system. Mercury has an extremely thin atmosphere and a heavily cratered surface."},
    {name:"VENUS", color:"#e5a45c", size:14, distance:125,
     text:"Venus is the hottest planet. Its thick atmosphere traps heat and creates an extreme greenhouse effect."},
    {name:"EARTH", color:"#238cf0", size:16, distance:170,
     text:"Our home planet! Earth is the only world currently known to support life. It has oceans, clouds and a protective atmosphere."},
    {name:"MARS", color:"#e65d3d", size:12, distance:215,
     text:"The Red Planet. Mars has enormous volcanoes, ancient river valleys and two small moons."},
    {name:"JUPITER", color:"#d6a16f", size:29, distance:285,
     text:"The largest planet in our solar system. Jupiter has powerful storms, including its famous Great Red Spot."},
    {name:"SATURN", color:"#dfc18d", size:25, distance:355,
     text:"Saturn is famous for its spectacular rings made mostly of ice and rocky particles."},
    {name:"URANUS", color:"#7bd8dc", size:19, distance:420,
     text:"An ice giant that rotates almost on its side. Its atmosphere gives it a pale blue-green appearance."},
    {name:"NEPTUNE", color:"#426cf3", size:18, distance:480,
     text:"A distant ice giant with extremely powerful winds and a deep blue atmosphere."}
];

let stars = [];
let shooting = [];
let angle = 0;
let zoom = 1;
let selected = -1;
let mouse = {x:0, y:0};
let launched = false;

for (let i=0; i<450; i++) {
    stars.push({
        x:Math.random(),
        y:Math.random(),
        size:Math.random()*1.8+.3,
        speed:Math.random()*.6+.1,
        alpha:Math.random()
    });
}

function drawBackground() {
    let bg = ctx.createRadialGradient(
        W*.5,H*.5,10,W*.5,H*.5,Math.max(W,H)*.8
    );
    bg.addColorStop(0,"#15113a");
    bg.addColorStop(.5,"#08081c");
    bg.addColorStop(1,"#010108");

    ctx.fillStyle=bg;
    ctx.fillRect(0,0,W,H);

    // Nebula clouds
    for(let i=0;i<12;i++) {
        let x=(i*317+Math.sin(angle*.1+i)*80)%W;
        let y=(i*197)%H;
        let g=ctx.createRadialGradient(x,y,0,x,y,130);
        g.addColorStop(0,"#6338a022");
        g.addColorStop(1,"#6338a000");
        ctx.fillStyle=g;
        ctx.fillRect(x-130,y-130,260,260);
    }

    // Stars
    stars.forEach(s=>{
        s.alpha += .006*s.speed;
        let a=.3+.7*Math.abs(Math.sin(s.alpha));
        ctx.fillStyle="rgba(220,235,255,"+a+")";
        ctx.beginPath();
        ctx.arc(s.x*W,s.y*H,s.size,0,Math.PI*2);
        ctx.fill();
    });
}

function drawSun(cx,cy) {
    let g=ctx.createRadialGradient(cx,cy,2,cx,cy,75);
    g.addColorStop(0,"#fff7b0");
    g.addColorStop(.2,"#ffba36");
    g.addColorStop(.5,"#f56b28");
    g.addColorStop(1,"#ff4b0000");

    ctx.fillStyle=g;
    ctx.beginPath();
    ctx.arc(cx,cy,75,0,Math.PI*2);
    ctx.fill();

    ctx.fillStyle="#ffdf6b";
    ctx.beginPath();
    ctx.arc(cx,cy,20,0,Math.PI*2);
    ctx.fill();
}

function drawPlanet(p,x,y) {
    let r=p.size*zoom;

    ctx.save();
    ctx.shadowColor=p.color;
    ctx.shadowBlur=25;

    // Saturn's rings
    if(p.name==="SATURN") {
        ctx.strokeStyle="#e7c78c";
        ctx.lineWidth=7*zoom;
        ctx.beginPath();
        ctx.ellipse(x,y,r*1.8,r*.65,-.25,0,Math.PI*2);
        ctx.stroke();

        ctx.strokeStyle="#fff0bd";
        ctx.lineWidth=2*zoom;
        ctx.beginPath();
        ctx.ellipse(x,y,r*2,r*.72,-.25,0,Math.PI*2);
        ctx.stroke();
    }

    let g=ctx.createRadialGradient(
        x-r*.35,y-r*.4,r*.05,x,y,r*1.1
    );
    g.addColorStop(0,"#ffffff");
    g.addColorStop(.18,p.color);
    g.addColorStop(1,"#111127");

    ctx.fillStyle=g;
    ctx.beginPath();
    ctx.arc(x,y,r,0,Math.PI*2);
    ctx.fill();

    // Jupiter stripes
    if(p.name==="JUPITER") {
        ctx.save();
        ctx.beginPath();
        ctx.arc(x,y,r,0,Math.PI*2);
        ctx.clip();
        ctx.strokeStyle="#8f553b";
        ctx.lineWidth=3*zoom;
        for(let j=-2;j<=2;j++) {
            ctx.beginPath();
            ctx.moveTo(x-r,y+j*r*.35);
            ctx.lineTo(x+r,y+j*r*.35);
            ctx.stroke();
        }
        ctx.restore();
    }

    ctx.restore();

    ctx.fillStyle="#dce6ff";
    ctx.font="11px Consolas";
    ctx.textAlign="center";
    ctx.fillText(p.name,x,y+r+17);
}

function drawSolarSystem() {
    let cx=W*.5, cy=H*.52;
    let sunX=cx, sunY=cy;

    drawSun(sunX,sunY);

    planets.forEach((p,i)=>{
        let dist=p.distance*zoom;

        ctx.strokeStyle="#8585bb33";
        ctx.lineWidth=1;
        ctx.beginPath();
        ctx.ellipse(cx,cy,dist,dist*.62,0,0,Math.PI*2);
        ctx.stroke();

        let a=angle*(i%2===0?1:-.75)+i*.8;
        let x=cx+Math.cos(a)*dist;
        let y=cy+Math.sin(a)*dist*.62;

        drawPlanet(p,x,y);

        p.screenX=x;
        p.screenY=y;
    });
}

function drawSpaceship() {
    ctx.save();
    ctx.translate(mouse.x || W*.5,mouse.y || H*.85);

    ctx.shadowColor="#00eaff";
    ctx.shadowBlur=25;
    ctx.fillStyle="#a5f3fc";

    ctx.beginPath();
    ctx.moveTo(0,-18);
    ctx.lineTo(13,13);
    ctx.lineTo(0,7);
    ctx.lineTo(-13,13);
    ctx.closePath();
    ctx.fill();

    ctx.fillStyle="#ff39c8";
    ctx.fillRect(-4,10,8,12+Math.sin(angle*12)*4);

    ctx.restore();
}

function drawShootingStars() {
    if(Math.random()<.025) {
        shooting.push({
            x:Math.random()*W,
            y:Math.random()*H*.5,
            vx:8+Math.random()*7,
            vy:3+Math.random()*4,
            life:1
        });
    }

    shooting.forEach(s=>{
        s.x+=s.vx;
        s.y+=s.vy;
        s.life-=.018;

        ctx.strokeStyle="rgba(180,220,255,"+Math.max(0,s.life)+")";
        ctx.lineWidth=2;
        ctx.beginPath();
        ctx.moveTo(s.x,s.y);
        ctx.lineTo(s.x-s.vx*4,s.y-s.vy*4);
        ctx.stroke();
    });

    shooting=shooting.filter(s=>s.life>0);
}

function selectPlanet(i) {
    selected=i;
    document.getElementById("planetName").textContent=planets[i].name;
    document.getElementById("planetText").textContent=planets[i].text;
}

function draw() {
    angle+=.0025;

    drawBackground();
    drawSolarSystem();
    drawShootingStars();

    if(launched) drawSpaceship();

    requestAnimationFrame(draw);
}

canvas.addEventListener("mousemove",e=>{
    mouse.x=e.clientX;
    mouse.y=e.clientY;
});

canvas.addEventListener("click",e=>{
    let x=e.clientX, y=e.clientY;
    let nearest=-1, distance=Infinity;

    planets.forEach((p,i)=>{
        let d=Math.hypot(x-p.screenX,y-p.screenY);
        if(d<Math.max(30,p.size*zoom+12) && d<distance) {
            nearest=i;
            distance=d;
        }
    });

    if(nearest!==-1) selectPlanet(nearest);
});

canvas.addEventListener("wheel",e=>{
    zoom=Math.max(.55,Math.min(1.5,zoom+(e.deltaY<0?.08:-.08)));
},{passive:true});

document.getElementById("launch").onclick=()=>{
    launched=true;
    document.getElementById("start").style.display="none";
};

function clock() {
    document.getElementById("clock").textContent=
        new Date().toLocaleTimeString();
}
setInterval(clock,1000);
clock();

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
