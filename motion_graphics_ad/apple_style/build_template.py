import base64
import os

def get_b64(path):
    with open(path, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:image/png;base64,{b64}"

img_dashboard = get_b64("/Users/soravsarkar/Desktop/SuperGas-/02_dashboard.png")
img_dues = get_b64("/Users/soravsarkar/Desktop/SuperGas-/06_due_cylinders.png")
img_invoice = get_b64("/Users/soravsarkar/Desktop/SuperGas-/09_create_invoice.png")
img_inventory = get_b64("/Users/soravsarkar/Desktop/SuperGas-/21_inventory_dashboard.png")
img_reports = get_b64("/Users/soravsarkar/Desktop/SuperGas-/28_reports_hub.png")
img_mobile_orders = get_b64("/Users/soravsarkar/.gemini/antigravity/brain/60889976-4b95-4f27-b09c-3fc08be86f6e/mobile_orders_drawer_closed.png")

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>GasFlow • Apple Keynote SaaS Ad</title>
  <style>
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Helvetica Neue", Inter, sans-serif;
      -webkit-font-smoothing: antialiased;
      transition: none !important;
      animation: none !important;
    }}
    body, html {{
      width: 1920px;
      height: 1080px;
      overflow: hidden;
      background-color: #030509;
      color: #ffffff;
    }}
    #stage {{
      position: relative;
      width: 1920px;
      height: 1080px;
      overflow: hidden;
      background: radial-gradient(circle at 50% 35%, #070e1a 0%, #020306 100%);
    }}

    /* High-End Studio Environment */
    .studio-grid {{
      position: absolute;
      inset: 0;
      background-size: 80px 80px;
      background-image: 
        linear-gradient(to right, rgba(255, 255, 255, 0.02) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(255, 255, 255, 0.02) 1px, transparent 1px);
      pointer-events: none;
    }}
    .ambient-glow {{
      position: absolute;
      border-radius: 50%;
      filter: blur(150px);
      pointer-events: none;
      opacity: 0.38;
    }}
    #glow-cyan {{
      width: 900px;
      height: 900px;
      background: radial-gradient(circle, #0284c7 0%, rgba(2, 132, 199, 0) 70%);
      top: -150px;
      left: 100px;
    }}
    #glow-indigo {{
      width: 1000px;
      height: 1000px;
      background: radial-gradient(circle, #4f46e5 0%, rgba(79, 70, 229, 0) 70%);
      bottom: -250px;
      right: 100px;
    }}

    /* Apple SF Pro Kinetic Typography Deck */
    #copy-deck {{
      position: absolute;
      top: 48px;
      left: 0;
      right: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      z-index: 100;
      pointer-events: none;
    }}
    .apple-badge {{
      font-family: "SF Mono", Menlo, Consolas, monospace;
      font-size: 13px;
      letter-spacing: 2.2px;
      text-transform: uppercase;
      color: #38bdf8;
      background: rgba(56, 189, 248, 0.12);
      border: 1px solid rgba(56, 189, 248, 0.35);
      padding: 6px 20px;
      border-radius: 9999px;
      font-weight: 600;
      margin-bottom: 12px;
      box-shadow: 0 0 20px rgba(56, 189, 248, 0.2);
    }}
    .apple-headline {{
      font-size: 56px;
      font-weight: 800;
      letter-spacing: -2.2px;
      line-height: 1.08;
      background: linear-gradient(180deg, #FFFFFF 40%, #CBD5E1 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      filter: drop-shadow(0 10px 25px rgba(0, 0, 0, 0.8));
    }}
    .apple-subline {{
      font-size: 22px;
      font-weight: 400;
      color: #94a3b8;
      letter-spacing: -0.4px;
      margin-top: 8px;
      max-width: 950px;
    }}

    /* 3D Hardware Chamber */
    .chamber-3d {{
      position: absolute;
      inset: 0;
      perspective: 1600px;
      transform-style: preserve-3d;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    /* Apple Studio Display Chassis (Exact 16:10 Ratio for 1440x900 screenshots) */
    #desktop-rig {{
      position: absolute;
      width: 1240px;
      height: 775px;
      top: 235px;
      border-radius: 26px;
      background: #10131a;
      border: 3.5px solid rgba(255, 255, 255, 0.18);
      box-shadow: 
        0 45px 110px -15px rgba(0, 0, 0, 0.95),
        0 0 60px rgba(6, 182, 212, 0.14),
        inset 0 0 0 1px rgba(255, 255, 255, 0.12);
      overflow: hidden;
      transform-style: preserve-3d;
      will-change: transform;
    }}
    .desktop-notch {{
      position: absolute;
      top: 0;
      left: 50%;
      transform: translateX(-50%);
      width: 130px;
      height: 15px;
      background: #08090d;
      border-bottom-left-radius: 10px;
      border-bottom-right-radius: 10px;
      z-index: 50;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .camera-lens {{
      width: 5px;
      height: 5px;
      background: #0284c7;
      border-radius: 50%;
      box-shadow: 0 0 4px #0284c7;
    }}
    .screen-viewport {{
      position: relative;
      width: 100%;
      height: 100%;
      background: #000000;
      overflow: hidden;
    }}
    .screen-layer {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      opacity: 0;
    }}
    .glass-glare {{
      position: absolute;
      inset: 0;
      background: linear-gradient(135deg, rgba(255, 255, 255, 0.08) 0%, rgba(255, 255, 255, 0) 45%, rgba(255, 255, 255, 0.02) 100%);
      pointer-events: none;
      z-index: 40;
    }}

    /* iPhone 16 Pro Chassis */
    #mobile-rig {{
      position: absolute;
      width: 310px;
      height: 640px;
      top: 310px;
      right: 220px;
      border-radius: 48px;
      background: #0a0c10;
      border: 3.5px solid rgba(255, 255, 255, 0.22);
      box-shadow: 
        0 40px 90px -10px rgba(0, 0, 0, 0.95),
        0 0 50px rgba(99, 102, 241, 0.25);
      overflow: hidden;
      transform-style: preserve-3d;
      z-index: 60;
      display: none;
      opacity: 0;
      will-change: transform, opacity;
    }}
    .dynamic-island {{
      position: absolute;
      top: 13px;
      left: 50%;
      transform: translateX(-50%);
      width: 92px;
      height: 25px;
      background: #000000;
      border-radius: 16px;
      z-index: 70;
      display: flex;
      align-items: center;
      justify-content: flex-end;
      padding-right: 8px;
    }}
    .island-cam {{
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: #111827;
      border: 1px solid rgba(255,255,255,0.15);
    }}
    .mobile-screen {{
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}

    /* Grand Finale Stage Overlay */
    #finale-container {{
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      z-index: 200;
      opacity: 0;
      pointer-events: none;
      text-align: center;
    }}
  </style>
</head>
<body>
<div id="stage">
  <div class="studio-grid"></div>
  <div class="ambient-glow" id="glow-cyan"></div>
  <div class="ambient-glow" id="glow-indigo"></div>

  <!-- Dynamic Typography Deck -->
  <div id="copy-deck">
    <div class="apple-badge" id="deck-badge">SUPERGAS GASFLOW</div>
    <div class="apple-headline" id="deck-title">Meet The Operating System.</div>
    <div class="apple-subline" id="deck-sub">Every cylinder, order, and rupee accounted for in real time.</div>
  </div>

  <!-- 3D Hardware Chamber with User's Real App Screens -->
  <div class="chamber-3d">
    <!-- Desktop Apple Studio Display -->
    <div id="desktop-rig">
      <div class="desktop-notch"><div class="camera-lens"></div></div>
      <div class="screen-viewport">
        <img class="screen-layer" id="screen-dashboard" src="{img_dashboard}">
        <img class="screen-layer" id="screen-inventory" src="{img_inventory}">
        <img class="screen-layer" id="screen-dues" src="{img_dues}">
        <img class="screen-layer" id="screen-invoice" src="{img_invoice}">
        <img class="screen-layer" id="screen-reports" src="{img_reports}">
        <div class="glass-glare"></div>
      </div>
    </div>

    <!-- iPhone 16 Pro Floating Companion -->
    <div id="mobile-rig">
      <div class="dynamic-island"><div class="island-cam"></div></div>
      <img class="mobile-screen" id="screen-mobile" src="{img_mobile_orders}">
      <div class="glass-glare"></div>
    </div>
  </div>

  <!-- Finale Stage Overlay (27.0s - 32.0s) -->
  <div id="finale-container">
    <div class="apple-badge" style="font-size: 14px; padding: 7px 24px; color: #34d399; background: rgba(52, 211, 153, 0.12); border-color: rgba(52, 211, 153, 0.35); box-shadow: 0 0 25px rgba(52, 211, 153, 0.2);">
      ENTERPRISE CYLINDER MANAGEMENT
    </div>
    <h1 style="font-size: 78px; font-weight: 900; letter-spacing: -3px; line-height: 1.05; margin-top: 16px; background: linear-gradient(180deg, #FFFFFF 20%, #CBD5E1 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(0 15px 30px rgba(0,0,0,0.9));">
      GASFLOW BY SUPERGAS
    </h1>
    <p style="font-size: 26px; color: #cbd5e1; font-weight: 400; letter-spacing: -0.5px; margin-top: 14px; max-width: 900px; text-shadow: 0 2px 20px rgba(0,0,0,0.8);">
      Zero lost cylinders. Zero deposit disputes. 100% automated.
    </p>
    <div style="margin-top: 36px; display: flex; align-items: center; gap: 24px;">
      <div style="background: #ffffff; color: #000000; padding: 16px 44px; border-radius: 9999px; font-weight: 700; font-size: 20px; box-shadow: 0 10px 40px rgba(255, 255, 255, 0.25);">
        Book A Demo
      </div>
      <div style="font-size: 20px; font-weight: 600; color: #38bdf8; letter-spacing: 0.5px;">
        supergas.com
      </div>
    </div>
  </div>
</div>

<script>
  function easeOutCubic(t) {{ return 1 - Math.pow(1 - t, 3); }}
  function easeInOutCubic(t) {{ return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }}
  function clamp(v, min, max) {{ return Math.max(min, Math.min(max, v)); }}

  const desktop = document.getElementById('desktop-rig');
  const mobile = document.getElementById('mobile-rig');
  const deckBadge = document.getElementById('deck-badge');
  const deckTitle = document.getElementById('deck-title');
  const deckSub = document.getElementById('deck-sub');
  const finale = document.getElementById('finale-container');
  const copyDeck = document.getElementById('copy-deck');

  // Screens
  const sDash = document.getElementById('screen-dashboard');
  const sInv = document.getElementById('screen-inventory');
  const sDues = document.getElementById('screen-dues');
  const sInvModal = document.getElementById('screen-invoice');
  const sReports = document.getElementById('screen-reports');

  function setScreen(active) {{
    [sDash, sInv, sDues, sInvModal, sReports].forEach(s => {{
      s.style.opacity = (s === active) ? '1' : '0';
    }});
  }}

  window.renderFrame = function(t) {{
    // -------------------------------------------------------------
    // SCENE 1: The Macro Reveal (0.0s - 4.5s)
    // Close-up glide easing out smoothly to full 3D rig
    if (t < 4.5) {{
      setScreen(sDash);
      copyDeck.style.display = 'flex';
      mobile.style.display = 'none';
      finale.style.opacity = '0';

      deckBadge.innerText = 'SUPERGAS GASFLOW';
      deckTitle.innerHTML = 'Meet The Operating System.';
      deckSub.innerText = 'Every cylinder, order, and rupee accounted for in real time.';

      const p = easeInOutCubic(clamp(t / 4.2, 0, 1));
      const scale = 1.25 - p * 0.25;
      const rx = 10 - p * 7;
      const ry = -12 + p * 12;
      const tx = 60 - p * 60;
      const ty = 85 - p * 85;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(${{tx}}px, ${{ty}}px, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 2: Multi-Depot Inventory Mastery (4.5s - 9.0s)
    // Banks into 3D isometric perspective, reveals 21_inventory_dashboard.png
    else if (t >= 4.5 && t < 9.0) {{
      const lt = t - 4.5;
      setScreen(sInv);
      copyDeck.style.display = 'flex';
      mobile.style.display = 'none';
      finale.style.opacity = '0';

      deckBadge.innerText = 'INVENTORY INTELLIGENCE';
      deckTitle.innerHTML = 'Total Depot Clarity.';
      deckSub.innerText = 'Track Filled, Empty, and In-Transit cylinders across all depots.';

      const p = easeInOutCubic(clamp(lt / 4.5, 0, 1));
      const rx = 8 + Math.sin(p * Math.PI) * 4;
      const ry = -16 + p * 8;
      const scale = 1.0 + p * 0.04;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(0, 0, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 3: Customer Dues & Deposit Ledger (9.0s - 13.5s)
    // 06_due_cylinders.png with elegant 3D banking
    else if (t >= 9.0 && t < 13.5) {{
      const lt = t - 9.0;
      setScreen(sDues);
      copyDeck.style.display = 'flex';
      mobile.style.display = 'none';
      finale.style.opacity = '0';

      deckBadge.innerText = 'ZERO DEPOSIT LEAKAGE';
      deckTitle.innerHTML = 'Customer Dues. Solved.';
      deckSub.innerText = 'Automated security deposit matching and overdue cylinder alerts.';

      const p = easeInOutCubic(clamp(lt / 4.5, 0, 1));
      const rx = 10 - p * 5;
      const ry = 14 - p * 8;
      const scale = 1.04 + Math.sin(p * Math.PI) * 0.03;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(${{(p - 0.5) * -30}}px, 0, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 4: Mobile Cloud Sync — Multi-Device (13.5s - 18.0s)
    // iPhone 16 Pro enters foreground beside desktop display!
    else if (t >= 13.5 && t < 18.0) {{
      const lt = t - 13.5;
      setScreen(sDash);
      copyDeck.style.display = 'flex';
      mobile.style.display = 'block';
      finale.style.opacity = '0';

      deckBadge.innerText = 'SEAMLESS CLOUD MOBILITY';
      deckTitle.innerHTML = 'Desktop Power. Field Agility.';
      deckSub.innerText = 'Drivers dispatch, deliver, and collect cylinders with live cloud sync.';

      // Desktop shifts left
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(-260px, 0, -80px) scale(0.85) rotateY(12deg) rotateX(4deg)`;

      // Mobile enters from right
      const mp = easeOutCubic(clamp(lt / 1.0, 0, 1));
      mobile.style.opacity = `${{mp}}`;
      const mx = (1 - mp) * 150;
      const my = Math.sin(lt * 1.5) * 8;
      mobile.style.transform = `translate3d(${{mx}}px, ${{my}}px, 80px) scale(1.02) rotateY(-14deg) rotateX(6deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 5: Two-Click Invoicing & GSTR-1 (18.0s - 22.5s)
    // Desktop pushes in on 09_create_invoice.png
    else if (t >= 18.0 && t < 22.5) {{
      const lt = t - 18.0;
      setScreen(sInvModal);
      copyDeck.style.display = 'flex';
      mobile.style.display = 'none';
      finale.style.opacity = '0';

      deckBadge.innerText = 'GST & COMPLIANCE';
      deckTitle.innerHTML = 'Invoicing in Two Clicks.';
      deckSub.innerText = 'Automated multi-rate tax computation and instant digital dispatch.';

      const p = easeInOutCubic(clamp(lt / 4.5, 0, 1));
      const scale = 1.04 + p * 0.06;
      const rx = 6 - p * 4;
      const ry = -6 + p * 10;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(0, 0, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 6: Executive Intelligence & Reports (22.5s - 27.0s)
    // Display transitions to 28_reports_hub.png
    else if (t >= 22.5 && t < 27.0) {{
      const lt = t - 22.5;
      setScreen(sReports);
      copyDeck.style.display = 'flex';
      mobile.style.display = 'none';
      finale.style.opacity = '0';

      deckBadge.innerText = 'EXECUTIVE INTELLIGENCE';
      deckTitle.innerHTML = 'Clarity at Any Scale.';
      deckSub.innerText = 'Actionable sales velocity, ledger audit trails, and tax exports.';

      const p = easeInOutCubic(clamp(lt / 4.5, 0, 1));
      const rx = 8 + Math.cos(p * Math.PI) * 3;
      const ry = 12 - p * 6;
      const scale = 1.06 - p * 0.04;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(0, 0, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 7: Apple Grand Finale (27.0s - 32.0s)
    // Both devices float in deep background, Apple Keynote CTA locks in
    else if (t >= 27.0) {{
      const lt = t - 27.0;
      setScreen(sDash);
      copyDeck.style.display = 'none';
      mobile.style.display = 'block';

      const fp = easeOutCubic(clamp(lt / 1.0, 0, 1));
      finale.style.opacity = `${{fp}}`;
      finale.style.transform = `scale(${{0.94 + fp * 0.06}})`;

      // Both devices recede gracefully into background
      const bp = easeOutCubic(clamp(lt / 1.2, 0, 1));
      const dScale = 0.82 - bp * 0.12;
      desktop.style.opacity = `${{0.24 - bp * 0.08}}`;
      desktop.style.transform = `translate3d(-200px, 80px, -200px) scale(${{dScale}}) rotateX(10deg) rotateY(10deg)`;

      mobile.style.opacity = `${{0.24 - bp * 0.08}}`;
      mobile.style.transform = `translate3d(120px, 90px, -120px) scale(0.80) rotateX(8deg) rotateY(-12deg)`;
    }}
  }};

  window.renderFrame(0);
</script>
</body>
</html>
'''

with open("/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/apple_style/ad_template.html", "w") as f:
    f.write(html)

print("Regenerated apple_style/ad_template.html successfully!")
