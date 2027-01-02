// Original canvas-drawn dyed-cloth cavalry standard. It reuses the
// existing escort's ground/seat anchor and the same muted red palette;
// no borrowed symbols, writing, models or game art. Decorative only.
function qasimBanner(p,pose=null,now=0){
 const yaw=pose?.yaw??0,phase=pose?.phase??0,moving=!!pose?.moving;
 const sway=moving?Math.sin(phase*TAU)*.38:0;
 const baseX=p.x+1+Math.cos(yaw)*.55,baseY=p.y-12+(moving?Math.abs(Math.sin(phase*TAU))*.30:0);
 const topX=baseX+sway,topY=baseY-23;
 // The pole stays visibly held at saddle/torso height. Fine timber
 // highlight and a restrained brass ferrule replace the flat UI stick.
 x.save();x.lineCap='round';x.lineJoin='round';
 x.beginPath();x.moveTo(baseX,baseY);x.lineTo(topX,topY);x.strokeStyle='#4e3826';x.lineWidth=1.15;x.stroke();
 x.beginPath();x.moveTo(baseX+.24,baseY-.3);x.lineTo(topX+.24,topY+.45);x.strokeStyle='#ad8955';x.lineWidth=.38;x.stroke();
 x.translate(topX,topY);
 x.fillStyle='#bd9559';x.beginPath();x.ellipse(0,-.55,.69,1.02,0,0,TAU);x.fill();
 // A short textile in a light wind; small deterministic folds, no
 // snapping or oscillating marker. Fits inside the old flag's envelope.
 const w=Math.sin(now*2.7+phase*TAU*.36)*(moving?.68:.36),v=Math.sin(now*2.1+.8)*(moving?.55:.28);
 const cloth=x.createLinearGradient(.3,0,11,1.5);
 cloth.addColorStop(0,'#7d3429');cloth.addColorStop(.27,'#aa5038');cloth.addColorStop(.52,'#82382b');cloth.addColorStop(.78,'#a74c35');cloth.addColorStop(1,'#743126');
 x.beginPath();x.moveTo(.35,.72);x.bezierCurveTo(3.1,.22+w*.35,6.5,1.45+w,10.85,1.12+v);
 x.lineTo(10.05,4.2+v*.65);x.lineTo(10.7,7.82+v);
 x.bezierCurveTo(6.45,7.3+w*.7,3.1,7.12+w*.32,.35,7.0);x.closePath();
 x.fillStyle=cloth;x.fill();x.strokeStyle='#643329';x.lineWidth=.45;x.stroke();
 // Worn ochre edge stitching and a few broad cloth folds at sprite size.
 x.beginPath();x.moveTo(.8,1.25);x.bezierCurveTo(3.3,.9+w*.35,6.4,2+w,10.35,1.75+v);
 x.moveTo(.8,6.48);x.bezierCurveTo(3.1,6.55+w*.32,6.4,6.75+w*.7,10.15,7.18+v);
 x.strokeStyle='#c29b60b5';x.lineWidth=.42;x.stroke();
 x.beginPath();x.moveTo(3.9,1.2+w*.45);x.quadraticCurveTo(3.6,4.1+w*.5,4.25,6.85+w*.4);
 x.moveTo(7.35,2.0+w);x.quadraticCurveTo(7.0,4.4+w*.7,7.55,7.0+w*.6);
 x.strokeStyle='#63302275';x.lineWidth=.46;x.stroke();
 x.restore()
}
