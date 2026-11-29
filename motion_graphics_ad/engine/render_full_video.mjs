import { spawn } from 'child_process';

console.log('=== Launching Headless Chromium Motion Graphics Engine ===');

const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
  '--headless',
  '--remote-debugging-port=9337',
  '--window-size=1920,1080',
  '--hide-scrollbars',
  '--no-sandbox',
  '--disable-gpu-vsync',
  '--allow-file-access-from-files',
  'file:///Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/engine/ad_template.html'
]);

await new Promise(r => setTimeout(r, 1500));

const res = await fetch('http://127.0.0.1:9337/json');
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
const encoder = spawn('/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/engine/encoder', [], {
  stdio: ['pipe', 'inherit', 'inherit']
});

const fps = 30;
const totalDuration = 32.0;
const totalFrames = Math.round(fps * totalDuration); // 960 frames

console.log(`Starting deterministic 1080p render: ${totalFrames} frames @ ${fps} FPS (32.0s duration)...`);
const startTime = Date.now();

for (let i = 0; i < totalFrames; i++) {
  const t = i / fps;
  
  // Set deterministic frame time
  await send('Runtime.evaluate', { expression: `window.renderFrame(${t})` });
  
  // Capture frame
  const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 95 });
  const buf = Buffer.from(shot.data, 'base64');
  
  // Send length prefix + JPEG buffer to encoder stdin
  const header = Buffer.alloc(4);
  header.writeUInt32LE(buf.length, 0);
  encoder.stdin.write(header);
  encoder.stdin.write(buf);
}

encoder.stdin.end();
await new Promise(r => encoder.on('close', r));

const elapsed = (Date.now() - startTime) / 1000;
console.log(`\n=== Motion Graphics Render Complete in ${elapsed.toFixed(1)}s (${(totalFrames / elapsed).toFixed(1)} FPS) ===`);

ws.close();
chrome.kill();
