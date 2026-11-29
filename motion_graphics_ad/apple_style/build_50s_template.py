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
  <title>GasFlow • 50s Master SaaS Commercial</title>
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
      max-width: 1050px;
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

    /* Floating Feature HUD Cards (IoT, Alert Cards, Telemetry) */
    .hud-card {{
      position: absolute;
      background: rgba(13, 20, 36, 0.88);
      backdrop-filter: blur(24px);
      -webkit-backdrop-filter: blur(24px);
      border: 1px solid rgba(56, 189, 248, 0.35);
      box-shadow: 0 25px 60px -10px rgba(0, 0, 0, 0.8), 0 0 35px rgba(56, 189, 248, 0.18);
      border-radius: 20px;
      padding: 24px 30px;
      z-index: 80;
      display: none;
      opacity: 0;
      will-change: transform, opacity;
    }}
    .hud-title {{
      font-size: 13px;
      font-family: "SF Mono", monospace;
      letter-spacing: 1.5px;
      text-transform: uppercase;
      color: #38bdf8;
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 8px;
    }}
    .hud-val {{
      font-size: 38px;
      font-weight: 800;
      letter-spacing: -1px;
      color: #ffffff;
      line-height: 1.1;
    }}
    .hud-desc {{
      font-size: 15px;
      color: #94a3b8;
      margin-top: 6px;
      line-height: 1.4;
    }}

    /* Chaos Hook Cards (Act 1) */
    #chaos-container {{
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      z-index: 150;
      display: none;
      opacity: 0;
      pointer-events: none;
    }}
    .alert-box {{
      background: rgba(22, 12, 16, 0.88);
      border: 1px solid rgba(239, 68, 68, 0.45);
      box-shadow: 0 20px 60px rgba(239, 68, 68, 0.2);
      border-radius: 20px;
      padding: 22px 36px;
      margin: 12px;
      display: flex;
      align-items: center;
      gap: 20px;
      backdrop-filter: blur(20px);
    }}
    .alert-icon {{
      font-size: 36px;
    }}
    .alert-text-main {{
      font-size: 24px;
      font-weight: 700;
      color: #fca5a5;
    }}
    .alert-text-sub {{
      font-size: 16px;
      color: #fda4af;
      margin-top: 4px;
    }}

    /* Grand Finale Stage Overlay (Act 5) */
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
    <div class="apple-badge" id="deck-badge">THE MODERN LPG OS</div>
    <div class="apple-headline" id="deck-title">Meet GasFlow.</div>
    <div class="apple-subline" id="deck-sub">Complete cloud intelligence for regional cylinder distributors.</div>
  </div>

  <!-- Chaos Problem Overlay (0.0s - 4.5s) -->
  <div id="chaos-container">
    <div class="apple-badge" style="color: #ef4444; background: rgba(239, 68, 68, 0.15); border-color: rgba(239, 68, 68, 0.4); box-shadow: 0 0 25px rgba(239, 68, 68, 0.2);">
      THE DISTRIBUTION BOTTLENECK
    </div>
    <h1 style="font-size: 68px; font-weight: 900; letter-spacing: -2.5px; margin-top: 14px; text-align: center;">
      Still Tracking Cylinders On Paper?
    </h1>
    <p style="font-size: 22px; color: #94a3b8; margin-top: 10px; max-width: 850px; text-align: center;">
      Missing stock. Unclaimed security deposits. Zero field visibility.
    </p>
    <div style="margin-top: 36px; display: flex; gap: 24px;">
      <div class="alert-box">
        <div class="alert-icon">⚠️</div>
        <div>
          <div class="alert-text-main">₹3,42,000 Uncollected Deposits</div>
          <div class="alert-text-sub">142 overdue cylinders with zero audit trail</div>
        </div>
      </div>
      <div class="alert-box">
        <div class="alert-icon">❌</div>
        <div>
          <div class="alert-text-main">Ghost Cylinder Leakage</div>
          <div class="alert-text-sub">Depot stock discrepancies eating away margins</div>
        </div>
      </div>
    </div>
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

    <!-- Floating HUD Cards for IoT Telemetry & Metrics (Scene 5) -->
    <div class="hud-card" id="hud-iot-weight" style="top: 320px; right: 140px; width: 480px;">
      <div class="hud-title"><span>⚖️</span> DIGITAL LOADCELL TELEMETRY</div>
      <div class="hud-val" style="color: #38bdf8;">13.22 kg Net</div>
      <div class="hud-desc">Tare: 15.4 kg • Precision 0.05% • Auto-detects theft & leaks in real time.</div>
    </div>

    <div class="hud-card" id="hud-iot-gps" style="top: 500px; right: 140px; width: 480px;">
      <div class="hud-title" style="color: #34d399;"><span>📍</span> GEO-FENCED FLEET SECURITY</div>
      <div class="hud-val" style="color: #34d399; font-size: 32px;">Depot North Zone A</div>
      <div class="hud-desc">Tamper Armored Seal • GPS Locked • Live 60 FPS Telemetry stream.</div>
    </div>
  </div>

  <!-- Finale Stage Overlay (43.5s - 50.0s) -->
  <div id="finale-container">
    <div class="apple-badge" style="font-size: 14px; padding: 7px 24px; color: #34d399; background: rgba(52, 211, 153, 0.12); border-color: rgba(52, 211, 153, 0.35); box-shadow: 0 0 25px rgba(52, 211, 153, 0.2);">
      THE MODERN STANDARD FOR GAS DISTRIBUTORS
    </div>
    <h1 style="font-size: 78px; font-weight: 900; letter-spacing: -3px; line-height: 1.05; margin-top: 16px; background: linear-gradient(180deg, #FFFFFF 20%, #CBD5E1 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(0 15px 30px rgba(0,0,0,0.9));">
      GASFLOW BY SUPERGAS
    </h1>
    <p style="font-size: 26px; color: #cbd5e1; font-weight: 400; letter-spacing: -0.5px; margin-top: 14px; max-width: 950px; text-shadow: 0 2px 20px rgba(0,0,0,0.8);">
      Zero lost cylinders. Zero deposit disputes. 100% automated.
    </p>
    <div style="margin-top: 36px; display: flex; align-items: center; gap: 24px;">
      <div style="background: #ffffff; color: #000000; padding: 16px 44px; border-radius: 9999px; font-weight: 700; font-size: 20px; box-shadow: 0 10px 40px rgba(255, 255, 255, 0.25);">
        Book A Demo
      </div>
      <div style="font-size: 20px; font-weight: 600; color: #38bdf8; letter-spacing: 0.5px;">
        supergas.com • Call: +91 800 GASFLOW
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
  const chaos = document.getElementById('chaos-container');
  const copyDeck = document.getElementById('copy-deck');
  const hudWeight = document.getElementById('hud-iot-weight');
  const hudGps = document.getElementById('hud-iot-gps');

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
    // Declarative visibility controls for 100% deterministic rendering
    chaos.style.display = (t < 4.5) ? 'flex' : 'none';
    copyDeck.style.display = (t >= 4.5 && t < 43.5) ? 'flex' : 'none';
    hudWeight.style.display = (t >= 20.0 && t < 25.5) ? 'block' : 'none';
    hudGps.style.display = (t >= 20.0 && t < 25.5) ? 'block' : 'none';
    mobile.style.display = ((t >= 25.5 && t < 31.5) || t >= 43.5) ? 'block' : 'none';
    finale.style.display = (t >= 43.5) ? 'flex' : 'none';

    // -------------------------------------------------------------
    // SCENE 1: The Chaos Hook (0.0s - 4.5s)
    // Dark alert cards showcasing industry pain points
    if (t < 4.5) {{
      desktop.style.opacity = '0';
      finale.style.opacity = '0';

      const p = easeOutCubic(clamp(t / 1.0, 0, 1));
      chaos.style.opacity = `${{p}}`;
      chaos.style.transform = `scale(${{0.95 + p * 0.05}})`;

      if (t >= 3.8) {{
        const outP = (t - 3.8) / 0.7;
        chaos.style.opacity = `${{1 - outP}}`;
      }}
    }}

    // -------------------------------------------------------------
    // SCENE 2: Meet GasFlow & Live Command Center (4.5s - 9.0s)
    // 3D Apple Studio Display emerges with live 02_dashboard.png
    else if (t >= 4.5 && t < 9.0) {{
      const lt = t - 4.5;
      setScreen(sDash);
      finale.style.opacity = '0';

      deckBadge.innerText = 'NEXT-GENERATION CLOUD ERP';
      deckTitle.innerHTML = 'Meet GasFlow.';
      deckSub.innerText = 'Real-time sales velocity, live cylinder counts, and outstanding receivables on one screen.';

      const p = easeInOutCubic(clamp(lt / 4.2, 0, 1));
      const scale = 1.25 - p * 0.25;
      const rx = 10 - p * 7;
      const ry = -12 + p * 12;
      const tx = 60 - p * 60;
      const ty = 85 - p * 85;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(${{tx}}px, ${{ty}}px, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 3: Multi-Depot Inventory Mastery (9.0s - 14.5s)
    // 21_inventory_dashboard.png - Central, Branch & Transit Stock
    else if (t >= 9.0 && t < 14.5) {{
      const lt = t - 9.0;
      setScreen(sInv);
      finale.style.opacity = '0';

      deckBadge.innerText = 'MULTI-DEPOT INVENTORY';
      deckTitle.innerHTML = 'Total Depot Clarity.';
      deckSub.innerText = 'Track Filled (6,113), Empty (37,800), and In-Transit cylinders across central and branch depots.';

      const p = easeInOutCubic(clamp(lt / 5.5, 0, 1));
      const rx = 8 + Math.sin(p * Math.PI) * 4;
      const ry = -16 + p * 8;
      const scale = 1.0 + p * 0.04;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(0, 0, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 4: Customer Dues & Deposit Ledger (14.5s - 20.0s)
    // 06_due_cylinders.png - Zero Deposit Leakage
    else if (t >= 14.5 && t < 20.0) {{
      const lt = t - 14.5;
      setScreen(sDues);
      finale.style.opacity = '0';

      deckBadge.innerText = 'ZERO DEPOSIT LEAKAGE';
      deckTitle.innerHTML = 'Customer Dues. Solved.';
      deckSub.innerText = 'Automated security deposit matching, overdue aging alerts, and cylinder return reconciliation.';

      const p = easeInOutCubic(clamp(lt / 5.5, 0, 1));
      const rx = 10 - p * 5;
      const ry = 14 - p * 8;
      const scale = 1.04 + Math.sin(p * Math.PI) * 0.03;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(${{(p - 0.5) * -30}}px, 0, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 5: Smart IoT Telemetry & Fleet Security (20.0s - 25.5s)
    // Digital loadcell weight + GPS truck route security cards!
    else if (t >= 20.0 && t < 25.5) {{
      const lt = t - 20.0;
      setScreen(sDash);
      finale.style.opacity = '0';

      deckBadge.innerText = 'IOT TELEMETRY & SECURITY';
      deckTitle.innerHTML = 'Connected Hardware Intelligence.';
      deckSub.innerText = 'Digital scale integration, tare & net weight verification, and geo-fenced truck routes.';

      // Desktop moves slightly left and back
      desktop.style.opacity = '0.50';
      desktop.style.transform = `translate3d(-240px, 0, -80px) scale(0.86) rotateY(10deg)`;

      const hp1 = easeOutCubic(clamp(lt / 0.8, 0, 1));
      hudWeight.style.opacity = `${{hp1}}`;
      hudWeight.style.transform = `translate3d(${{(1 - hp1) * 60}}px, 0, 0)`;

      const hp2 = easeOutCubic(clamp((lt - 0.4) / 0.8, 0, 1));
      hudGps.style.opacity = `${{hp2}}`;
      hudGps.style.transform = `translate3d(${{(1 - hp2) * 60}}px, 0, 0)`;
    }}

    // -------------------------------------------------------------
    // SCENE 6: Mobile Cloud Mobility — Desktop + iPhone (25.5s - 31.5s)
    // iPhone 16 Pro enters foreground showing mobile_orders_drawer_closed.png
    else if (t >= 25.5 && t < 31.5) {{
      const lt = t - 25.5;
      setScreen(sDash);
      finale.style.opacity = '0';

      deckBadge.innerText = 'SEAMLESS CLOUD MOBILITY';
      deckTitle.innerHTML = 'Desktop Power. Field Agility.';
      deckSub.innerText = 'Delivery drivers dispatch orders, record cylinder returns, and collect digital payments in the field.';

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
    // SCENE 7: Two-Click Invoicing & GST Automation (31.5s - 37.5s)
    // 09_create_invoice.png modal with glass sheen
    else if (t >= 31.5 && t < 37.5) {{
      const lt = t - 31.5;
      setScreen(sInvModal);
      finale.style.opacity = '0';

      deckBadge.innerText = 'GST & TAX AUTOMATION';
      deckTitle.innerHTML = 'Invoicing in Two Clicks.';
      deckSub.innerText = 'Automated multi-cylinder rate calculations, CGST/SGST tax breakdown, and instant WhatsApp PDF dispatch.';

      const p = easeInOutCubic(clamp(lt / 6.0, 0, 1));
      const scale = 1.04 + p * 0.06;
      const rx = 6 - p * 4;
      const ry = -6 + p * 10;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(0, 0, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 8: Executive Intelligence & Reports Hub (37.5s - 43.5s)
    // 28_reports_hub.png - Velocity & Financial Audits
    else if (t >= 37.5 && t < 43.5) {{
      const lt = t - 37.5;
      setScreen(sReports);
      finale.style.opacity = '0';

      deckBadge.innerText = 'EXECUTIVE INTELLIGENCE';
      deckTitle.innerHTML = 'Clarity at Any Scale.';
      deckSub.innerText = 'Actionable sales velocity, ledger audit trails, supplier payables, and automated GSTR-1 exports.';

      const p = easeInOutCubic(clamp(lt / 6.0, 0, 1));
      const rx = 8 + Math.cos(p * Math.PI) * 3;
      const ry = 12 - p * 6;
      const scale = 1.06 - p * 0.04;
      desktop.style.opacity = '1';
      desktop.style.transform = `translate3d(0, 0, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 9: Apple Grand Finale (43.5s - 50.0s)
    // Both devices float in deep background, Apple Keynote CTA locks in
    else if (t >= 43.5) {{
      const lt = t - 43.5;
      setScreen(sDash);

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

with open("/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/apple_style/ad_template_50s.html", "w") as f:
    f.write(html)

print("Regenerated 50-second template: apple_style/ad_template_50s.html successfully!")
