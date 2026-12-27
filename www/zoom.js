let scale=1, panX=0, panY=0, startDist=0, startScale=1, isPanning=false, startPan={x:0,y:0};
const wrap=document.querySelector(".canvas-wrap");
canvas.style.transformOrigin="0 0";
function updateTransform(){ canvas.style.transform=`translate(${panX}px,${panY}px) scale(${scale})`; }
wrap.addEventListener("touchstart",e=>{
  if(e.touches.length===2){
    drawing=false; isPanning=true;
    startDist=Math.hypot(e.touches[0].clientX-e.touches[1].clientX, e.touches[0].clientY-e.touches[1].clientY);
    startScale=scale;
    startPan={x:(e.touches[0].clientX+e.touches[1].clientX)/2 - panX, y:(e.touches[0].clientY+e.touches[1].clientY)/2 - panY};
  }
},{passive:false});
wrap.addEventListener("touchmove",e=>{
  if(e.touches.length===2 && isPanning){
    e.preventDefault();
    const dist=Math.hypot(e.touches[0].clientX-e.touches[1].clientX, e.touches[0].clientY-e.touches[1].clientY);
    scale=Math.min(Math.max(1, startScale*(dist/startDist)), 4);
    const midX=(e.touches[0].clientX+e.touches[1].clientX)/2, midY=(e.touches[0].clientY+e.touches[1].clientY)/2;
    panX=midX-startPan.x; panY=midY-startPan.y;
    if(scale===1){panX=0;panY=0;}
    updateTransform();
  }
},{passive:false});
wrap.addEventListener("touchend",e=>{ if(e.touches.length<2) isPanning=false; });
