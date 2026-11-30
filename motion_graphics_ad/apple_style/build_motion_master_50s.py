import base64
import os

def get_b64(path):
    with open(path, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:image/png;base64,{b64}"

base_path = "/Users/soravsarkar/Desktop/SuperGas-"
cutouts_path = f"{base_path}/motion_graphics_ad/assets/cutouts"

# Base screenshots
img_dashboard = get_b64(f"{base_path}/02_dashboard.png")
img_dues = get_b64(f"{base_path}/06_due_cylinders.png")
img_invoice = get_b64(f"{base_path}/09_create_invoice.png")
img_inventory = get_b64(f"{base_path}/21_inventory_dashboard.png")
img_reports = get_b64(f"{base_path}/28_reports_hub.png")
img_mobile_orders = get_b64("/Users/soravsarkar/.gemini/antigravity/brain/60889976-4b95-4f27-b09c-3fc08be86f6e/mobile_orders_drawer_closed.png")

# Cutouts
img_kpi_row = get_b64(f"{cutouts_path}/kpi_row.png")
img_quick_actions = get_b64(f"{cutouts_path}/quick_actions.png")
img_cylinder_summary = get_b64(f"{cutouts_path}/cylinder_summary.png")
img_invoice_modal = get_b64(f"{cutouts_path}/create_invoice_modal.png")
img_dues_table = get_b64(f"{cutouts_path}/due_cylinders_table.png")
img_inventory_grid = get_b64(f"{cutouts_path}/inventory_stock_grid.png")
img_reports_cards = get_b64(f"{cutouts_path}/reports_analytics_cards.png")

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>GasFlow • Zelios Agency Style Motion Graphics Ad</title>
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
      background: radial-gradient(circle at 50% 35%, #080f1e 0%, #020306 100%);
    }}

    /* Studio Grid & Ambient Lighting */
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
      filter: blur(160px);
      pointer-events: none;
      opacity: 0.42;
    }}
    #glow-cyan {{
      width: 950px;
      height: 950px;
      background: radial-gradient(circle, #0284c7 0%, rgba(2, 132, 199, 0) 70%);
      top: -160px;
      left: 120px;
    }}
    #glow-indigo {{
      width: 1050px;
      height: 1050px;
      background: radial-gradient(circle, #4f46e5 0%, rgba(79, 70, 229, 0) 70%);
      bottom: -260px;
      right: 120px;
    }}

    /* Zelios-Style Masked Kinetic Typography */
    #copy-deck {{
      position: absolute;
      top: 40px;
      left: 0;
      right: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      z-index: 100;
      pointer-events: none;
    }}
    .badge-wrapper {{
      overflow: hidden;
      margin-bottom: 10px;
    }}
    .apple-badge {{
      font-family: "SF Mono", Menlo, Consolas, monospace;
      font-size: 13px;
      letter-spacing: 2.4px;
      text-transform: uppercase;
      color: #38bdf8;
      background: rgba(56, 189, 248, 0.12);
      border: 1px solid rgba(56, 189, 248, 0.38);
      padding: 6px 22px;
      border-radius: 9999px;
      font-weight: 600;
      box-shadow: 0 0 25px rgba(56, 189, 248, 0.22);
      display: inline-block;
      will-change: transform, opacity;
    }}
    .mask-line {{
      overflow: hidden;
      display: block;
      line-height: 1.1;
    }}
    .line-inner {{
      font-size: 56px;
      font-weight: 800;
      letter-spacing: -2.4px;
      background: linear-gradient(180deg, #FFFFFF 40%, #CBD5E1 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      filter: drop-shadow(0 10px 25px rgba(0, 0, 0, 0.85));
      display: block;
      will-change: transform, opacity;
    }}
    .subline-inner {{
      font-size: 21px;
      font-weight: 400;
      color: #94a3b8;
      letter-spacing: -0.4px;
      margin-top: 8px;
      max-width: 1050px;
      display: block;
      will-change: transform, opacity;
    }}
    .accent-cyan {{
      color: #38bdf8;
      -webkit-text-fill-color: #38bdf8;
    }}
    .accent-green {{
      color: #34d399;
      -webkit-text-fill-color: #34d399;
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

    /* Apple Studio Display Chassis (Positioned at top 260px for clean breathing room) */
    #desktop-rig {{
      position: absolute;
      width: 1240px;
      height: 775px;
      top: 260px;
      border-radius: 26px;
      background: #10131a;
      border: 3.5px solid rgba(255, 255, 255, 0.18);
      box-shadow: 
        0 45px 110px -15px rgba(0, 0, 0, 0.95),
        0 0 60px rgba(6, 182, 212, 0.14),
        inset 0 0 0 1px rgba(255, 255, 255, 0.12);
      overflow: hidden;
      transform-style: preserve-3d;
      will-change: transform, opacity;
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

    /* Floating Cutout Layers with 3D Depth */
    .cutout-card {{
      position: absolute;
      border-radius: 16px;
      overflow: hidden;
      box-shadow: 
        0 30px 70px -10px rgba(0, 0, 0, 0.85),
        0 0 40px rgba(56, 189, 248, 0.22);
      border: 1.5px solid rgba(56, 189, 248, 0.4);
      background: #ffffff;
      z-index: 60;
      display: none;
      opacity: 0;
      transform-style: preserve-3d;
      will-change: transform, opacity;
    }}
    .cutout-img {{
      display: block;
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}

    /* Action Success Badge */
    #action-success {{
      position: absolute;
      top: 275px;
      right: 320px;
      background: rgba(16, 185, 129, 0.95);
      color: #ffffff;
      padding: 10px 24px;
      border-radius: 9999px;
      font-weight: 700;
      font-size: 16px;
      letter-spacing: 0.5px;
      box-shadow: 0 0 35px rgba(16, 185, 129, 0.6);
      z-index: 95;
      display: none;
      opacity: 0;
      will-change: transform, opacity;
    }}

    /* macOS Animated Cursor & Click Ripple */
    #cursor {{
      position: absolute;
      width: 32px;
      height: 32px;
      z-index: 250;
      pointer-events: none;
      display: none;
      will-change: transform;
      filter: drop-shadow(0 6px 14px rgba(0, 0, 0, 0.9));
    }}
    .cursor-ripple {{
      position: absolute;
      top: -12px;
      left: -12px;
      width: 48px;
      height: 48px;
      border-radius: 50%;
      border: 3px solid #38bdf8;
      box-shadow: 0 0 20px #38bdf8;
      opacity: 0;
      pointer-events: none;
      will-change: transform, opacity;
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
      z-index: 70;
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
      z-index: 75;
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

    /* Floating Feature HUD Cards (IoT Scene 5) */
    .hud-card {{
      position: absolute;
      background: rgba(13, 20, 36, 0.88);
      backdrop-filter: blur(24px);
      -webkit-backdrop-filter: blur(24px);
      border: 1.5px solid rgba(56, 189, 248, 0.35);
      box-shadow: 0 25px 60px -10px rgba(0, 0, 0, 0.85), 0 0 35px rgba(56, 189, 248, 0.2);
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

    /* Chaos Hook Alert Container (Scene 1) */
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
      border: 1.5px solid rgba(239, 68, 68, 0.45);
      box-shadow: 0 20px 60px rgba(239, 68, 68, 0.22);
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

    /* Grand Finale Stage Overlay (Scene 9) */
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

  <!-- Animated Vector macOS Cursor -->
  <div id="cursor">
    <svg width="28" height="28" viewBox="0 0 24 24" fill="none">
      <path d="M4 3L11 20L14 13L21 10L4 3Z" fill="#ffffff" stroke="#000000" stroke-width="1.8" stroke-linejoin="round"/>
    </svg>
    <div class="cursor-ripple" id="cursor-ripple"></div>
  </div>

  <!-- Action Success Tag -->
  <div id="action-success">✓ INVOICE DISPATCHED</div>

  <!-- Zelios Masked Kinetic Typography Deck -->
  <div id="copy-deck">
    <div class="badge-wrapper">
      <div class="apple-badge" id="deck-badge">THE MODERN LPG OS</div>
    </div>
    <div class="mask-line">
      <div class="line-inner" id="deck-h1-1">Meet GasFlow.</div>
    </div>
    <div class="mask-line">
      <div class="line-inner" id="deck-h1-2">Under Absolute Control.</div>
    </div>
    <div class="mask-line" style="margin-top: 8px;">
      <div class="subline-inner" id="deck-sub">Complete cloud intelligence for regional cylinder distributors.</div>
    </div>
  </div>

  <!-- Chaos Problem Overlay (0.0s - 4.5s) -->
  <div id="chaos-container">
    <div class="badge-wrapper">
      <div class="apple-badge" style="color: #ef4444; background: rgba(239, 68, 68, 0.15); border-color: rgba(239, 68, 68, 0.4); box-shadow: 0 0 25px rgba(239, 68, 68, 0.2);">
        THE DISTRIBUTION BOTTLENECK
      </div>
    </div>
    <h1 style="font-size: 68px; font-weight: 900; letter-spacing: -2.5px; margin-top: 10px; text-align: center;">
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

  <!-- 3D Hardware Chamber with User's Real App Screens & Cutouts -->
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

    <!-- Modular UI Cutouts (Classic Zelios / After Effects Layering) -->
    <!-- 1. KPI Cards Row (Scene 2) -->
    <div class="cutout-card" id="cutout-kpi" style="width: 1060px; height: 90px; top: 375px; left: 430px;">
      <img class="cutout-img" src="{img_kpi_row}">
    </div>

    <!-- 2. Quick Actions Menu (Scene 2 click reaction) -->
    <div class="cutout-card" id="cutout-actions" style="width: 390px; height: 275px; top: 485px; right: 290px;">
      <img class="cutout-img" src="{img_quick_actions}">
    </div>

    <!-- 3. Cylinder Summary Bars (Scene 2) -->
    <div class="cutout-card" id="cutout-cylinders" style="width: 670px; height: 275px; top: 485px; left: 430px;">
      <img class="cutout-img" src="{img_cylinder_summary}">
    </div>

    <!-- 4. Create Invoice Modal (Scene 7) -->
    <div class="cutout-card" id="cutout-invoice" style="width: 1080px; height: 700px; top: 285px; left: 420px; border-color: rgba(56, 189, 248, 0.6);">
      <img class="cutout-img" src="{img_invoice_modal}">
    </div>

    <!-- 5. Due Cylinders Table (Scene 4) -->
    <div class="cutout-card" id="cutout-dues" style="width: 1080px; height: 680px; top: 295px; left: 420px; border-color: rgba(239, 68, 68, 0.5);">
      <img class="cutout-img" src="{img_dues_table}">
    </div>

    <!-- 6. Inventory Stock Grid (Scene 3) -->
    <div class="cutout-card" id="cutout-inventory" style="width: 1080px; height: 680px; top: 295px; left: 420px; border-color: rgba(56, 189, 248, 0.5);">
      <img class="cutout-img" src="{img_inventory_grid}">
    </div>

    <!-- 7. Reports Analytics Hub (Scene 8) -->
    <div class="cutout-card" id="cutout-reports" style="width: 1080px; height: 680px; top: 295px; left: 420px; border-color: rgba(168, 85, 247, 0.5);">
      <img class="cutout-img" src="{img_reports_cards}">
    </div>

    <!-- iPhone 16 Pro Floating Companion (Scene 6) -->
    <div id="mobile-rig">
      <div class="dynamic-island"><div class="island-cam"></div></div>
      <img class="mobile-screen" id="screen-mobile" src="{img_mobile_orders}">
      <div class="glass-glare"></div>
    </div>

    <!-- Floating HUD Cards for IoT Telemetry (Scene 5) -->
    <div class="hud-card" id="hud-iot-weight" style="top: 340px; right: 140px; width: 480px;">
      <div class="hud-title"><span>⚖️</span> DIGITAL LOADCELL TELEMETRY</div>
      <div class="hud-val" style="color: #38bdf8;">13.22 kg Net</div>
      <div class="hud-desc">Tare: 15.4 kg • Precision 0.05% • Auto-detects theft & leaks in real time.</div>
    </div>

    <div class="hud-card" id="hud-iot-gps" style="top: 520px; right: 140px; width: 480px;">
      <div class="hud-title" style="color: #34d399;"><span>📍</span> GEO-FENCED FLEET SECURITY</div>
      <div class="hud-val" style="color: #34d399; font-size: 32px;">Depot North Zone A</div>
      <div class="hud-desc">Tamper Armored Seal • GPS Locked • Live 60 FPS Telemetry stream.</div>
    </div>
  </div>

  <!-- Finale Stage Overlay (43.5s - 50.0s) -->
  <div id="finale-container">
    <div class="badge-wrapper">
      <div class="apple-badge" style="font-size: 14px; padding: 7px 24px; color: #34d399; background: rgba(52, 211, 153, 0.12); border-color: rgba(52, 211, 153, 0.35); box-shadow: 0 0 25px rgba(52, 211, 153, 0.2);">
        THE MODERN STANDARD FOR GAS DISTRIBUTORS
      </div>
    </div>
    <h1 style="font-size: 78px; font-weight: 900; letter-spacing: -3px; line-height: 1.05; margin-top: 14px; background: linear-gradient(180deg, #FFFFFF 20%, #CBD5E1 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(0 15px 30px rgba(0,0,0,0.9));">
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
  function easeOutBack(t) {{ const c1 = 1.70158; const c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); }}
  function clamp(v, min, max) {{ return Math.max(min, Math.min(max, v)); }}

  const desktop = document.getElementById('desktop-rig');
  const mobile = document.getElementById('mobile-rig');
  const finale = document.getElementById('finale-container');
  const chaos = document.getElementById('chaos-container');
  const copyDeck = document.getElementById('copy-deck');
  const cursor = document.getElementById('cursor');
  const cursorRipple = document.getElementById('cursor-ripple');
  const successBadge = document.getElementById('action-success');

  // Text Elements for Masked Slide-Up
  const deckBadge = document.getElementById('deck-badge');
  const deckH1_1 = document.getElementById('deck-h1-1');
  const deckH1_2 = document.getElementById('deck-h1-2');
  const deckSub = document.getElementById('deck-sub');

  // Screens
  const sDash = document.getElementById('screen-dashboard');
  const sInv = document.getElementById('screen-inventory');
  const sDues = document.getElementById('screen-dues');
  const sInvModal = document.getElementById('screen-invoice');
  const sReports = document.getElementById('screen-reports');

  // Cutouts
  const cKpi = document.getElementById('cutout-kpi');
  const cActions = document.getElementById('cutout-actions');
  const cCylinders = document.getElementById('cutout-cylinders');
  const cInvoice = document.getElementById('cutout-invoice');
  const cDues = document.getElementById('cutout-dues');
  const cInventory = document.getElementById('cutout-inventory');
  const cReports = document.getElementById('cutout-reports');

  // HUD
  const hudWeight = document.getElementById('hud-iot-weight');
  const hudGps = document.getElementById('hud-iot-gps');

  function setScreen(active) {{
    [sDash, sInv, sDues, sInvModal, sReports].forEach(s => {{
      s.style.opacity = (s === active) ? '1' : '0';
    }});
  }}

  // Animate Masked Text (Zelios Signature Motion)
  function animateText(tScene, tDuration, badgeTxt, line1Txt, line2Txt, subTxt) {{
    deckBadge.innerHTML = badgeTxt;
    deckH1_1.innerHTML = line1Txt;
    deckH1_2.innerHTML = line2Txt;
    deckSub.innerHTML = subTxt;

    // Entrance phase (0.0s to 0.6s)
    if (tScene < 0.6) {{
      const p1 = easeOutCubic(clamp(tScene / 0.45, 0, 1));
      const p2 = easeOutCubic(clamp((tScene - 0.1) / 0.45, 0, 1));
      const p3 = easeOutCubic(clamp((tScene - 0.2) / 0.45, 0, 1));
      const bp = easeOutBack(clamp(tScene / 0.4, 0, 1));

      deckBadge.style.transform = `scale(${{bp}})`;
      deckBadge.style.opacity = `${{clamp(tScene / 0.2, 0, 1)}}`;

      deckH1_1.style.transform = `translateY(${{(1 - p1) * 115}}%)`;
      deckH1_2.style.transform = `translateY(${{(1 - p2) * 115}}%)`;
      deckSub.style.transform = `translateY(${{(1 - p3) * 115}}%)`;
    }}
    // Exit phase (last 0.35s)
    else if (tScene > tDuration - 0.35) {{
      const ep = (tScene - (tDuration - 0.35)) / 0.35;
      deckBadge.style.opacity = `${{1 - ep}}`;
      deckH1_1.style.transform = `translateY(${{-ep * 115}}%)`;
      deckH1_2.style.transform = `translateY(${{-ep * 115}}%)`;
      deckSub.style.transform = `translateY(${{-ep * 115}}%)`;
    }}
    // Holding phase
    else {{
      deckBadge.style.transform = 'scale(1)';
      deckBadge.style.opacity = '1';
      deckH1_1.style.transform = 'translateY(0%)';
      deckH1_2.style.transform = 'translateY(0%)';
      deckSub.style.transform = 'translateY(0%)';
    }}
  }}

  window.renderFrame = function(t) {{
    // Declarative visibility controls
    chaos.style.display = (t < 4.5) ? 'flex' : 'none';
    copyDeck.style.display = (t >= 4.5 && t < 43.5) ? 'flex' : 'none';
    hudWeight.style.display = (t >= 20.0 && t < 25.5) ? 'block' : 'none';
    hudGps.style.display = (t >= 20.0 && t < 25.5) ? 'block' : 'none';
    mobile.style.display = ((t >= 25.5 && t < 31.5) || t >= 43.5) ? 'block' : 'none';
    finale.style.display = (t >= 43.5) ? 'flex' : 'none';

    // Cutout visibility
    cKpi.style.display = (t >= 4.5 && t < 9.0) ? 'block' : 'none';
    cActions.style.display = (t >= 4.5 && t < 9.0) ? 'block' : 'none';
    cCylinders.style.display = (t >= 4.5 && t < 9.0) ? 'block' : 'none';
    cInventory.style.display = (t >= 9.0 && t < 14.5) ? 'block' : 'none';
    cDues.style.display = (t >= 14.5 && t < 20.0) ? 'block' : 'none';
    cInvoice.style.display = (t >= 31.5 && t < 37.5) ? 'block' : 'none';
    cReports.style.display = (t >= 37.5 && t < 43.5) ? 'block' : 'none';
    cursor.style.display = ((t >= 6.8 && t < 8.9) || (t >= 34.0 && t < 36.8)) ? 'block' : 'none';
    successBadge.style.display = (t >= 35.6 && t < 37.5) ? 'block' : 'none';

    // -------------------------------------------------------------
    // SCENE 1: The Chaos Hook (0.0s - 4.5s)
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
    // Studio Display emerges + CUTOUTS POP IN + CURSOR CLICKS BUTTON
    else if (t >= 4.5 && t < 9.0) {{
      const lt = t - 4.5;
      const dur = 4.5;
      setScreen(sDash);
      finale.style.opacity = '0';

      animateText(lt, dur,
        'NEXT-GENERATION CLOUD ERP',
        'Meet <span class="accent-cyan">GasFlow</span>.',
        'Complete Command In Real Time.',
        'Live sales velocity, real-time cylinder counts, and instant billing actions.'
      );

      // Desktop camera motion
      const p = easeInOutCubic(clamp(lt / dur, 0, 1));
      const scale = 1.0 + p * 0.03;
      const rx = 8 - p * 4;
      const ry = -12 + p * 8;
      desktop.style.opacity = '0.9';
      desktop.style.transform = `translate3d(0, 0, 0) scale(${{scale}}) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;

      // Staggered Cutouts POPPING IN with 3D elevation
      const kp = easeOutBack(clamp(lt / 0.6, 0, 1));
      cKpi.style.opacity = `${{clamp(lt / 0.3, 0, 1)}}`;
      cKpi.style.transform = `translate3d(0, 0, 60px) scale(${{kp}})`;

      const ap = easeOutBack(clamp((lt - 0.2) / 0.6, 0, 1));
      cActions.style.opacity = `${{clamp((lt - 0.2) / 0.3, 0, 1)}}`;
      cActions.style.transform = `translate3d(0, 0, 80px) scale(${{ap}})`;

      const cp = easeOutBack(clamp((lt - 0.3) / 0.6, 0, 1));
      cCylinders.style.opacity = `${{clamp((lt - 0.3) / 0.3, 0, 1)}}`;
      cCylinders.style.transform = `translate3d(0, 0, 50px) scale(${{cp}})`;

      // Animated macOS Cursor gliding to "+ Create Invoice" button!
      if (lt >= 2.3 && lt < 4.4) {{
        const curT = lt - 2.3;
        const cp_t = easeOutCubic(clamp(curT / 0.8, 0, 1));
        const curX = 960 + cp_t * (1370 - 960);
        const curY = 850 - cp_t * (850 - 520);
        cursor.style.transform = `translate3d(${{curX}}px, ${{curY}}px, 200px)`;

        // Click action at 3.3s
        if (curT >= 1.0 && curT < 1.4) {{
          const clickP = (curT - 1.0) / 0.4;
          cursor.style.transform = `translate3d(${{curX}}px, ${{curY}}px, 200px) scale(${{1 - Math.sin(clickP * Math.PI) * 0.2}})`;
          cursorRipple.style.opacity = `${{1 - clickP}}`;
          cursorRipple.style.transform = `scale(${{1 + clickP * 2.2}})`;
          cActions.style.transform = `translate3d(0, 0, 80px) scale(${{ap * (1 - Math.sin(clickP * Math.PI) * 0.04)}})`;
        }} else {{
          cursorRipple.style.opacity = '0';
        }}
      }}
    }}

    // -------------------------------------------------------------
    // SCENE 3: Multi-Depot Inventory Mastery (9.0s - 14.5s)
    // 21_inventory_dashboard.png + Cutout Inventory Grid
    else if (t >= 9.0 && t < 14.5) {{
      const lt = t - 9.0;
      const dur = 5.5;
      setScreen(sInv);
      finale.style.opacity = '0';

      animateText(lt, dur,
        'MULTI-DEPOT INVENTORY',
        'Total Depot <span class="accent-cyan">Clarity</span>.',
        'Filled, Empty, and In-Transit.',
        'Track 6,113 Filled and 37,800 Empty cylinders across central warehouses and delivery trucks.'
      );

      const p = easeInOutCubic(clamp(lt / dur, 0, 1));
      const rx = 8 + Math.sin(p * Math.PI) * 3;
      const ry = -14 + p * 8;
      desktop.style.opacity = '0.75';
      desktop.style.transform = `translate3d(0, 0, 0) scale(1.0) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;

      // Elevated Cutout Inventory Grid
      const ip = easeOutBack(clamp(lt / 0.7, 0, 1));
      cInventory.style.opacity = `${{clamp(lt / 0.3, 0, 1)}}`;
      cInventory.style.transform = `translate3d(0, 0, 70px) scale(${{ip}}) rotateX(${{rx * 0.8}}deg) rotateY(${{ry * 0.8}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 4: Customer Dues & Deposit Ledger (14.5s - 20.0s)
    // 06_due_cylinders.png + Cutout Dues Table
    else if (t >= 14.5 && t < 20.0) {{
      const lt = t - 14.5;
      const dur = 5.5;
      setScreen(sDues);
      finale.style.opacity = '0';

      animateText(lt, dur,
        'ZERO DEPOSIT LEAKAGE',
        'Customer Dues. <span class="accent-green">Solved</span>.',
        'Zero Lost Security Deposits.',
        'Automated serial number reconciliation, security deposit matching, and overdue cylinder recovery.'
      );

      const p = easeInOutCubic(clamp(lt / dur, 0, 1));
      const rx = 10 - p * 5;
      const ry = 14 - p * 8;
      desktop.style.opacity = '0.75';
      desktop.style.transform = `translate3d(${{(p - 0.5) * -30}}px, 0, 0) scale(1.0) rotateX(${{rx}}deg) rotateY(${{ry}}deg)`;

      const dp = easeOutBack(clamp(lt / 0.7, 0, 1));
      cDues.style.opacity = `${{clamp(lt / 0.3, 0, 1)}}`;
      cDues.style.transform = `translate3d(0, 0, 70px) scale(${{dp}}) rotateX(${{rx * 0.8}}deg) rotateY(${{ry * 0.8}}deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 5: Smart IoT Telemetry & Fleet Security (20.0s - 25.5s)
    // Digital loadcell weight + GPS truck route security cards!
    else if (t >= 20.0 && t < 25.5) {{
      const lt = t - 20.0;
      const dur = 5.5;
      setScreen(sDash);
      finale.style.opacity = '0';

      animateText(lt, dur,
        'IOT TELEMETRY & SECURITY',
        'Connected <span class="accent-cyan">Hardware</span>.',
        'Precision Telemetry & Fleet Lock.',
        'Digital scale integration, tare & net weight verification, and geo-fenced truck routes.'
      );

      desktop.style.opacity = '0.50';
      desktop.style.transform = `translate3d(-240px, 0, -80px) scale(0.86) rotateY(10deg)`;

      const hp1 = easeOutBack(clamp(lt / 0.7, 0, 1));
      hudWeight.style.opacity = `${{clamp(lt / 0.3, 0, 1)}}`;
      hudWeight.style.transform = `translate3d(${{(1 - hp1) * 60}}px, 0, 0) scale(${{hp1}})`;

      const hp2 = easeOutBack(clamp((lt - 0.3) / 0.7, 0, 1));
      hudGps.style.opacity = `${{clamp((lt - 0.3) / 0.3, 0, 1)}}`;
      hudGps.style.transform = `translate3d(${{(1 - hp2) * 60}}px, 0, 0) scale(${{hp2}})`;
    }}

    // -------------------------------------------------------------
    // SCENE 6: Mobile Cloud Mobility — Desktop + iPhone (25.5s - 31.5s)
    // iPhone 16 Pro enters foreground showing mobile_orders_drawer_closed.png
    else if (t >= 25.5 && t < 31.5) {{
      const lt = t - 25.5;
      const dur = 6.0;
      setScreen(sDash);
      finale.style.opacity = '0';

      animateText(lt, dur,
        'SEAMLESS CLOUD MOBILITY',
        'Desktop Power. <span class="accent-cyan">Field Agility</span>.',
        'Instant Cloud Synchronization.',
        'Delivery drivers dispatch orders, record cylinder returns, and collect digital payments in the field.'
      );

      desktop.style.opacity = '0.9';
      desktop.style.transform = `translate3d(-260px, 0, -80px) scale(0.85) rotateY(12deg) rotateX(4deg)`;

      const mp = easeOutBack(clamp(lt / 1.0, 0, 1));
      mobile.style.opacity = `${{clamp(lt / 0.4, 0, 1)}}`;
      const mx = (1 - mp) * 150;
      const my = Math.sin(lt * 1.5) * 8;
      mobile.style.transform = `translate3d(${{mx}}px, ${{my}}px, 80px) scale(${{1.02 * mp}}) rotateY(-14deg) rotateX(6deg)`;
    }}

    // -------------------------------------------------------------
    // SCENE 7: Two-Click Invoicing & GST Automation (31.5s - 37.5s)
    // 09_create_invoice.png modal + Cutout + Interactive Click & Dispatched Tag
    else if (t >= 31.5 && t < 37.5) {{
      const lt = t - 31.5;
      const dur = 6.0;
      setScreen(sInvModal);
      finale.style.opacity = '0';

      animateText(lt, dur,
        'GST & TAX AUTOMATION',
        'Invoicing in <span class="accent-cyan">Two Clicks</span>.',
        'GSTR-1 Ready. Instant Dispatch.',
        'Automated multi-cylinder rate calculations, CGST/SGST tax breakdown, and instant WhatsApp PDF dispatch.'
      );

      const p = easeInOutCubic(clamp(lt / dur, 0, 1));
      desktop.style.opacity = '0.75';
      desktop.style.transform = `translate3d(0, 0, 0) scale(1.0) rotateX(4deg) rotateY(-4deg)`;

      const vp = easeOutBack(clamp(lt / 0.7, 0, 1));
      cInvoice.style.opacity = `${{clamp(lt / 0.3, 0, 1)}}`;
      cInvoice.style.transform = `translate3d(0, 0, 75px) scale(${{vp}})`;

      // Cursor glides to "Payment & Complete" button (at ~X: 1300, Y: 780)
      if (lt >= 2.5 && lt < 5.3) {{
        const curT = lt - 2.5;
        const cp_t = easeOutCubic(clamp(curT / 0.8, 0, 1));
        const curX = 900 + cp_t * (1320 - 900);
        const curY = 650 + cp_t * (780 - 650);
        cursor.style.transform = `translate3d(${{curX}}px, ${{curY}}px, 200px)`;

        // Click at curT = 1.0 (3.5s)
        if (curT >= 1.0 && curT < 1.4) {{
          const clickP = (curT - 1.0) / 0.4;
          cursor.style.transform = `translate3d(${{curX}}px, ${{curY}}px, 200px) scale(${{1 - Math.sin(clickP * Math.PI) * 0.2}})`;
          cursorRipple.style.opacity = `${{1 - clickP}}`;
          cursorRipple.style.transform = `scale(${{1 + clickP * 2.2}})`;
        }} else {{
          cursorRipple.style.opacity = '0';
        }}
      }}

      // Success Badge springs in after click (lt >= 4.1s)
      if (lt >= 4.1) {{
        const sp = easeOutBack(clamp((lt - 4.1) / 0.5, 0, 1));
        successBadge.style.opacity = `${{clamp((lt - 4.1) / 0.2, 0, 1)}}`;
        successBadge.style.transform = `scale(${{sp}})`;
      }} else {{
        successBadge.style.opacity = '0';
      }}
    }}

    // -------------------------------------------------------------
    // SCENE 8: Executive Intelligence & Reports Hub (37.5s - 43.5s)
    // 28_reports_hub.png + Elevated Reports Cutout
    else if (t >= 37.5 && t < 43.5) {{
      const lt = t - 37.5;
      const dur = 6.0;
      setScreen(sReports);
      finale.style.opacity = '0';
      successBadge.style.display = 'none';

      animateText(lt, dur,
        'EXECUTIVE INTELLIGENCE',
        'Clarity at <span class="accent-green">Any Scale</span>.',
        'Audit Trails & Margin Growth.',
        'Actionable sales velocity, ledger audit trails, supplier payables, and automated GSTR-1 exports.'
      );

      const p = easeInOutCubic(clamp(lt / dur, 0, 1));
      desktop.style.opacity = '0.75';
      desktop.style.transform = `translate3d(0, 0, 0) scale(1.0) rotateX(6deg) rotateY(6deg)`;

      const rp = easeOutBack(clamp(lt / 0.7, 0, 1));
      cReports.style.opacity = `${{clamp(lt / 0.3, 0, 1)}}`;
      cReports.style.transform = `translate3d(0, 0, 70px) scale(${{rp}})`;
    }}

    // -------------------------------------------------------------
    // SCENE 9: Apple Grand Finale (43.5s - 50.0s)
    else if (t >= 43.5) {{
      const lt = t - 43.5;
      setScreen(sDash);
      successBadge.style.display = 'none';

      const fp = easeOutBack(clamp(lt / 0.9, 0, 1));
      finale.style.opacity = `${{clamp(lt / 0.4, 0, 1)}}`;
      finale.style.transform = `scale(${{0.94 + fp * 0.06}})`;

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

with open("/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/apple_style/ad_template_motion_master.html", "w") as f:
    f.write(html)

print("Updated Zelios-style master template with cutouts and click animations successfully!")
