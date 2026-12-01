from pathlib import Path

root = Path(__file__).resolve().parent
source = (root / 'index.html').read_text(encoding='utf-8')
source = source.replace('<title>圣诞树 · 手势与回忆</title>', '<title>手机圣诞树 · 指尖与星光</title>', 1)
source = source.replace('(max-width:700px),(pointer:coarse) and (max-height:500px)', '(max-width:900px),(pointer:coarse)')
source = source.replace('const mobileRenderProfile=mobileLayout.matches;', 'const mobileRenderProfile=true;', 1)
source = source.replace('<img id="focused-photo"', '<img id="focused-photo" draggable="false"', 1)
source = source.replace('<body>', '<body class="phone-edition">', 1)
source = source.replace('<div id="top-right-controls">', '<div id="top-right-controls"><button id="phone-camera" class="elegant-btn glass-panel" onclick="enablePhoneCamera()">开启手势</button>', 1)
source = source.replace('</style>', '''
.phone-edition #top-right-controls { flex-direction:row;left:12px;justify-content:space-between; }
#phone-camera { min-height:44px;padding:8px 14px;font-size:14px; }
.phone-edition:not(.phone-camera-open) #webcam-wrapper { display:none; }
.phone-edition #canvas-container { touch-action:none; }
.phone-edition #gesture-hint { right:12px;max-width:none; }
.phone-edition.phone-camera-open #gesture-hint { right:168px; }
.phone-edition #photo-stage { touch-action:pan-y; }
.phone-edition #focused-photo { user-select:none;-webkit-user-drag:none; }
</style>''', 1)
source = source.replace('init().catch', '''
window.enablePhoneCamera=()=>{
  document.body.classList.add('phone-camera-open');
  STATE.cameraVisible=true;
  document.getElementById('webcam-wrapper').classList.remove('camera-hidden');
  startGesture();
};
function setupPhoneTouch(){
  const canvas=renderer.domElement;let last=null,moved=false;
  canvas.addEventListener('pointerdown',event=>{
    if(!event.isPrimary || event.button!==0)return;
    last={x:event.clientX,y:event.clientY};moved=false;canvas.setPointerCapture(event.pointerId);
  });
  canvas.addEventListener('pointermove',event=>{
    if(!last)return;
    const dx=event.clientX-last.x,dy=event.clientY-last.y;
    if(Math.abs(dx)+Math.abs(dy)>2)moved=true;
    STATE.rotation.y+=dx*.008;
    STATE.rotation.x=THREE.MathUtils.clamp(STATE.rotation.x+dy*.005,-.6,.6);
    last={x:event.clientX,y:event.clientY};
  });
  const release=()=>{last=null;if(moved)setGestureHint('可拖动旋转 · 点「照片」查看回忆 · 点「开启手势」使用摄像头');};
  canvas.addEventListener('pointerup',release);canvas.addEventListener('pointercancel',release);
  const stage=document.getElementById('photo-stage');let start=null;
  stage.addEventListener('pointerdown',event=>{if(event.isPrimary)start={x:event.clientX,y:event.clientY};});
  stage.addEventListener('pointerup',event=>{if(!start)return;const dx=event.clientX-start.x,dy=event.clientY-start.y;start=null;if(Math.abs(dx)>55 && Math.abs(dx)>Math.abs(dy)*1.3)window.stepPhoto(dx<0?1:-1);});
  stage.addEventListener('pointercancel',()=>{start=null;});
  setGestureHint('拖动旋转圣诞树 · 点「照片」查看回忆');
}
init().then(setupPhoneTouch).catch''', 1)
source = source.replace("if(!camRunning && !camStarting)setGestureHint('点右下角「启用手势」开启镜头交互');", "if(!camRunning && !camStarting)setGestureHint('拖动旋转 · 点顶部「开启手势」启用摄像头');", 1)
source = '\n'.join(line.rstrip() for line in source.splitlines()) + '\n'
(root / 'mobile.html').write_text(source, encoding='utf-8')
print('Built mobile.html')
