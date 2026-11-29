import { spawn } from 'child_process';
import { execSync } from 'child_process';

console.log('=== Step 1: Launching Headless Chrome Motion Graphics Engine ===');

const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
  '--headless',
  '--remote-debugging-port=9345',
  '--window-size=1920,1080',
  '--hide-scrollbars',
  '--no-sandbox',
  '--disable-gpu-vsync',
  '--allow-file-access-from-files',
  'file:///Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/apple_style/ad_template.html'
]);

await new Promise(r => setTimeout(r, 1500));

const res = await fetch('http://127.0.0.1:9345/json');
const targets = await res.json();
const wsUrl = targets[0].webSocketDebuggerUrl;

const ws = new WebSocket(wsUrl);
await new Promise(r => ws.onopen = r);

let id = 1;
function send(method, params = {}) {
  return new Promise(resolve => {
    const curId = id++;
    const handler = (e) => {
      const msg = JSON.parse(e.data);
      if (msg.id === curId) {
        ws.removeEventListener('message', handler);
        resolve(msg.result);
      }
    };
    ws.addEventListener('message', handler);
    ws.send(JSON.stringify({ id: curId, method, params }));
  });
}

await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', {
  width: 1920,
  height: 1080,
  deviceScaleFactor: 1,
  mobile: false
});

// Launch native hardware AVAssetWriter encoder
console.log('=== Step 2: Initializing Native Apple Silicon Hardware Encoder ===');
const encoder = spawn('/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/engine/encoder', [], {
  stdio: ['pipe', 'inherit', 'inherit']
});

const fps = 30;
const totalDuration = 32.0;
const totalFrames = Math.round(fps * totalDuration); // 960 frames

console.log(`=== Step 3: Rendering 1080p 30fps Video: ${totalFrames} frames (32.0s) ===`);
const startTime = Date.now();

for (let i = 0; i < totalFrames; i++) {
  const t = i / fps;
  
  // Deterministic frame update
  await send('Runtime.evaluate', { expression: `window.renderFrame(${t})` });
  
  // Capture frame
  const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 95 });
  const buf = Buffer.from(shot.data, 'base64');
  
  // Stream to encoder stdin (4-byte length prefix + JPEG buffer)
  const header = Buffer.alloc(4);
  header.writeUInt32LE(buf.length, 0);
  encoder.stdin.write(header);
  encoder.stdin.write(buf);

  if ((i + 1) % 60 === 0 || i + 1 === totalFrames) {
    const pct = Math.round(((i + 1) / totalFrames) * 100);
    const elapsedSec = (Date.now() - startTime) / 1000;
    const curFps = ((i + 1) / elapsedSec).toFixed(1);
    console.log(`Rendered frame ${i + 1}/${totalFrames} (${pct}%) @ ${curFps} fps`);
  }
}

encoder.stdin.end();
await new Promise(r => encoder.on('close', r));

const elapsed = (Date.now() - startTime) / 1000;
console.log(`\n=== Visual Render Complete in ${elapsed.toFixed(1)}s (${(totalFrames / elapsed).toFixed(1)} FPS) ===`);

ws.close();
chrome.kill();

console.log('\n=== Step 4: Merging High-Energy Commercial Audio & Fade-Out ===');
execSync('swift /Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/merge_audio.swift', { stdio: 'inherit' });

// Copy final with music to GasFlow_SaaS_Ad_Final.mp4 so both point to the complete video
execSync('cp /Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/GasFlow_SaaS_Ad_With_Music.mp4 /Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/GasFlow_SaaS_Ad_Final.mp4');

console.log('\n=== ALL COMPLETE: GasFlow SaaS Commercial Ad Ready ===');
