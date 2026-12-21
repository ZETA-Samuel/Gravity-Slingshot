(() => {
  "use strict";
  const canvas = document.querySelector("#game");
  const ctx = canvas.getContext("2d");
  const W = 800, H = 600, G = 20000, moonMass = 10, moonRadius = 75;
  const anchor = { x: W / 4, y: H / 2 };
  const levels = [
    { name: "Level 1 · Earth", image: "earth.png", mass: 50, radius: 100, pos: [W * .8, H / 2], target: [W / 2, 110] },
    { name: "Level 2 · Jupiter", image: "jupiter.png", mass: 120, radius: 105, pos: [W * .75, H / 2], target: [W / 2, 520] },
    { name: "Level 3 · Black Hole", image: "bh.png", mass: 200, radius: 40, pos: [W * .8, H / 2], target: [690, 90] },
  ].map(level => ({ ...level, sprite: load(`assets/${level.image}`) }));
  const moon = load("assets/moon.png");
  const stars = Array.from({ length: 105 }, (_, i) => ({ x: (i * 137.5 + 31) % W, y: (i * 83.1 + 19) % H, r: i % 5 === 0 ? 1.5 : .8 }));
  let level = 0, mp, bp, mv, bv, launched, dragging = false, drag = { ...anchor }, collided, won, timer, trail, last = performance.now(), angle = 0;
  function load(src) { const image = new Image(); image.src = src; return image; }
  function setup(index = level) { level = index; const p = levels[level].pos; mp = { ...anchor }; bp = { x:p[0], y:p[1] }; mv = {x:0,y:0}; bv = {x:0,y:0}; launched = dragging = collided = won = false; timer = 0; trail = []; drag = { ...anchor }; }
  const target = () => ({x:levels[level].target[0], y:levels[level].target[1]});
  const dist = (a,b) => Math.hypot(b.x-a.x,b.y-a.y);
  function accel(a,b,ma,mb) { const dx=b.x-a.x, dy=b.y-a.y, r=Math.max(Math.hypot(dx,dy),1); const s=G*ma*mb/(r*r*r); return {x:dx*s,y:dy*s}; }
  function clampPull(p) { let x=p.x-anchor.x, y=p.y-anchor.y, d=Math.hypot(x,y); if(d>150){x*=150/d;y*=150/d;} return {x:anchor.x+x,y:anchor.y+y}; }
  function velocity(p) { return {x:(anchor.x-p.x)*1.5,y:(anchor.y-p.y)*1.5}; }
  function preview() { let a={...anchor}, b={x:levels[level].pos[0],y:levels[level].pos[1]}, v=velocity(drag), u={x:-v.x*moonMass/levels[level].mass,y:-v.y*moonMass/levels[level].mass}; const dots=[]; for(let i=0;i<900;i++){const f=accel(a,b,moonMass,levels[level].mass),h=.006; v.x+=f.x/moonMass*h;v.y+=f.y/moonMass*h;u.x-=f.x/levels[level].mass*h;u.y-=f.y/levels[level].mass*h;a.x+=v.x*h;a.y+=v.y*h;b.x+=u.x*h;b.y+=u.y*h;if(dist(a,b)<moonRadius+levels[level].radius)return {dots,hit:true};if(i%12===0)dots.push(a);} return {dots,hit:false}; }
  function reset() { setup(level); }
  function pointer(e) { const r=canvas.getBoundingClientRect(); return {x:(e.clientX-r.left)*W/r.width,y:(e.clientY-r.top)*H/r.height}; }
  canvas.addEventListener("pointerdown", e => { const p=pointer(e); if(!launched && dist(p,mp)<=moonRadius){dragging=true;drag=clampPull(p);canvas.setPointerCapture(e.pointerId);} });
  canvas.addEventListener("pointermove", e => { if(dragging)drag=clampPull(pointer(e)); });
  canvas.addEventListener("pointerup", e => { if(!dragging)return;drag=clampPull(pointer(e));dragging=false;if(dist(anchor,drag)>=8){mv=velocity(drag);bv={x:-mv.x*moonMass/levels[level].mass,y:-mv.y*moonMass/levels[level].mass};launched=true;} });
  window.addEventListener("keydown", e=>{if(e.key.toLowerCase()==="r")reset();if(e.key.toLowerCase()==="n"&&won&&level<levels.length-1)setup(level+1);});
  function text(value,x,y,size=17,color="#fff",align="left",weight=500){ctx.font=`${weight} ${size}px system-ui,sans-serif`;ctx.textAlign=align;ctx.fillStyle=color;ctx.fillText(value,x,y);}
  function drawPlanet(image,x,y,w,h,fallback) { if(image.complete&&image.naturalWidth)ctx.drawImage(image,x-w/2,y-h/2,w,h); else {ctx.fillStyle=fallback;ctx.beginPath();ctx.arc(x,y,Math.max(w,h)/2,0,Math.PI*2);ctx.fill();} }
  function render(now) {
    const dt=Math.min((now-last)/1000,.05); last=now;
    if(launched&&!collided&&!won){const l=levels[level],h=dt/8;for(let i=0;i<8;i++){const f=accel(mp,bp,moonMass,l.mass);mv.x+=f.x/moonMass*h;mv.y+=f.y/moonMass*h;bv.x-=f.x/l.mass*h;bv.y-=f.y/l.mass*h;mp.x+=mv.x*h;mp.y+=mv.y*h;if(dist(mp,bp)<moonRadius+l.radius){collided=true;break;}}const t=target();if(dist(mp,t)<=55){timer+=dt;if(timer>=.5)won=true;}else timer=0;trail.push({...mp});if(trail.length>300)trail.shift();angle=(angle+1)%360;}
    ctx.clearRect(0,0,W,H);ctx.fillStyle="#091626";ctx.fillRect(0,0,W,H);const glow=ctx.createRadialGradient(390,285,30,390,285,520);glow.addColorStop(0,"#162d49");glow.addColorStop(1,"#091626");ctx.fillStyle=glow;ctx.fillRect(0,0,W,H);ctx.fillStyle="#b8d6ff";stars.forEach(s=>{ctx.globalAlpha=.55+(Math.sin(now/900+s.x)*.25);ctx.beginPath();ctx.arc(s.x,s.y,s.r,0,Math.PI*2);ctx.fill();});ctx.globalAlpha=1;
    const t=target();ctx.strokeStyle=dist(mp,t)<=55?"#78ff9c":"#f5f7ff";ctx.lineWidth=3;ctx.beginPath();ctx.arc(t.x,t.y,55,0,Math.PI*2);ctx.stroke();ctx.beginPath();ctx.arc(t.x,t.y,4,0,Math.PI*2);ctx.fillStyle=ctx.strokeStyle;ctx.fill();if(timer>0){ctx.beginPath();ctx.arc(t.x,t.y,61,Math.PI/2,Math.PI/2+Math.PI*2*Math.min(timer/.5,1));ctx.lineWidth=6;ctx.stroke();}
    if(trail.length>1){ctx.beginPath();trail.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.strokeStyle="#ffc8aa";ctx.lineWidth=2;ctx.stroke();}
    const l=levels[level];drawPlanet(l.sprite,bp.x,bp.y,l.image==="jupiter.png"?250:l.image==="bh.png"?150:160,l.image==="jupiter.png"?130:l.image==="bh.png"?75:160,l.image==="bh.png"?"#080914":l.image==="jupiter.png"?"#d69443":"#2676c8");
    let draw=mp;if(dragging){const p=preview();p.dots.forEach(d=>{ctx.beginPath();ctx.arc(d.x,d.y,2.5,0,Math.PI*2);ctx.fillStyle="#fff";ctx.fill();});if(p.hit)text("Preview: hits the planet",12,76,14,"#fff078");else text("Preview: no collision · approx. 7 sec",12,76,14,"#aaffbc");ctx.strokeStyle="#542d22";ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(anchor.x,anchor.y);ctx.lineTo(drag.x,drag.y);ctx.stroke();draw=drag;}
    ctx.save();ctx.translate(draw.x,draw.y);ctx.rotate(angle*Math.PI/180);if(moon.complete&&moon.naturalWidth)ctx.drawImage(moon,-46,-46,92,92);else{ctx.fillStyle="#cfd8e3";ctx.beginPath();ctx.arc(0,0,34,0,Math.PI*2);ctx.fill();}ctx.restore();
    const radius=dist(mp,bp),force=G*moonMass*l.mass/Math.max(radius*radius,1);ctx.fillStyle="#07111de8";ctx.fillRect(0,0,W,47);text(`DISTANCE ${radius.toFixed(0)}   ·   GRAVITY ${force.toFixed(1)}`,14,29,14,"#fff","left",650);text(l.name,W-14,29,15,"#bde2ff","right",700);
    if(!launched&&!dragging)text("Pull the moon back, then release toward the target ring",W/2,H-24,17,"#f5f7ff","center",600);
    if(won)text(level<2?"Level complete! Press N for next level":"All 3 levels complete! Press R to play again",W/2,H-24,17,"#78ff9c","center",700);else if(collided)text("Collision! Press R to try again",W/2,H-24,17,"#fff","center",650);
    requestAnimationFrame(render);
  }
  setup(0);requestAnimationFrame(render);
})();
