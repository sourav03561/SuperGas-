import base64
import os

assets_dir = "/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/assets"

def get_b64(filename):
    path = os.path.join(assets_dir, filename)
    ext = filename.split(".")[-1].lower()
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else "image/png"
    with open(path, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:{mime};base64,{b64}"

img_01 = get_b64("01_chaos_hook.jpg")
img_02 = get_b64("02_smart_cylinders_podium.jpg")
img_03 = get_b64("03_dashboard_kpis.png")
img_04 = get_b64("04_stock_bars_and_dues.png")
img_05 = get_b64("05_future_orders_cart.png")
img_06 = get_b64("06_orders_one_click_convert.png")
img_07 = get_b64("07_gst_excel_export.png")
img_08 = get_b64("08_analytics_and_donuts.png")
img_09 = get_b64("09_cta_finale.jpg")

html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>GasFlow Motion Graphics Commercial</title>
  <style>
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "Segoe UI", Roboto, sans-serif;
      -webkit-font-smoothing: antialiased;
    }}
    body, html {{
      width: 1920px;
      height: 1080px;
      overflow: hidden;
      background-color: #060913;
      color: #ffffff;
    }}
    #viewport {{
      position: relative;
      width: 1920px;
      height: 1080px;
      overflow: hidden;
      background: #060913;
    }}

    /* Ambient Gradients & Grid */
    .bg-grid {{
      position: absolute;
      inset: 0;
      background-size: 60px 60px;
      background-image: 
        linear-gradient(to right, rgba(255, 255, 255, 0.04) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(255, 255, 255, 0.04) 1px, transparent 1px);
      pointer-events: none;
    }}
    .glow-orb {{
      position: absolute;
      border-radius: 50%;
      filter: blur(120px);
      pointer-events: none;
      opacity: 0.5;
    }}
    .orb-cyan {{
      width: 800px;
      height: 800px;
      background: radial-gradient(circle, #06b6d4 0%, rgba(6, 182, 212, 0) 70%);
      top: -200px;
      left: 100px;
    }}
    .orb-purple {{
      width: 900px;
      height: 900px;
      background: radial-gradient(circle, #6366f1 0%, rgba(99, 102, 241, 0) 70%);
      bottom: -300px;
      right: 100px;
    }}
    .orb-amber {{
      width: 700px;
      height: 700px;
      background: radial-gradient(circle, #f59e0b 0%, rgba(245, 158, 11, 0) 70%);
      top: 200px;
      right: -200px;
      opacity: 0.35;
    }}

    /* 3D Stage */
    .stage-3d {{
      position: absolute;
      inset: 0;
      perspective: 1400px;
      transform-style: preserve-3d;
    }}

    /* Scenes */
    .scene {{
      position: absolute;
      inset: 0;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      opacity: 0;
      pointer-events: none;
      transform-style: preserve-3d;
    }}

    /* Glass Cards */
    .glass-card {{
      background: rgba(15, 23, 42, 0.84);
      backdrop-filter: blur(28px);
      border: 1px solid rgba(255, 255, 255, 0.15);
      border-radius: 20px;
      box-shadow: 0 30px 60px -15px rgba(0, 0, 0, 0.8), 0 0 45px rgba(6, 182, 212, 0.18);
    }}
    .glass-card-amber {{
      box-shadow: 0 30px 60px -15px rgba(0, 0, 0, 0.8), 0 0 45px rgba(245, 158, 11, 0.2);
    }}
    .glass-card-emerald {{
      box-shadow: 0 30px 60px -15px rgba(0, 0, 0, 0.8), 0 0 45px rgba(16, 185, 129, 0.2);
    }}

    /* Window Chrome */
    .window-chrome {{
      display: flex;
      align-items: center;
      padding: 14px 20px;
      background: rgba(15, 23, 42, 0.95);
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
      gap: 8px;
    }}
    .traffic-dot {{
      width: 12px;
      height: 12px;
      border-radius: 50%;
    }}
    .dot-red {{ background: #ef4444; }}
    .dot-yellow {{ background: #eab308; }}
    .dot-green {{ background: #22c55e; }}
    .window-url {{
      margin-left: 20px;
      background: rgba(255, 255, 255, 0.06);
      padding: 4px 16px;
      border-radius: 8px;
      font-size: 13px;
      color: #94a3b8;
      letter-spacing: 0.5px;
    }}

    /* Badges & Pills */
    .badge {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 16px;
      border-radius: 9999px;
      font-size: 14px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 1px;
    }}
    .badge-cyan {{
      background: rgba(6, 182, 212, 0.18);
      color: #22d3ee;
      border: 1px solid rgba(34, 211, 238, 0.4);
    }}
    .badge-emerald {{
      background: rgba(16, 185, 129, 0.18);
      color: #34d399;
      border: 1px solid rgba(52, 211, 153, 0.4);
    }}
    .badge-amber {{
      background: rgba(245, 158, 11, 0.18);
      color: #fbbf24;
      border: 1px solid rgba(251, 191, 36, 0.4);
    }}
    .badge-red {{
      background: rgba(239, 68, 68, 0.2);
      color: #f87171;
      border: 1px solid rgba(248, 113, 113, 0.5);
    }}

    /* Kinetic Typography */
    .kinetic-title {{
      font-size: 68px;
      font-weight: 900;
      letter-spacing: -1.5px;
      line-height: 1.1;
      text-align: center;
      text-shadow: 0 4px 30px rgba(0, 0, 0, 0.7);
    }}
    .kinetic-sub {{
      font-size: 26px;
      color: #cbd5e1;
      font-weight: 500;
      letter-spacing: -0.3px;
      margin-top: 14px;
      text-align: center;
      max-width: 900px;
    }}

    /* Cursor & Ripple */
    #cursor-container {{
      position: absolute;
      top: 0;
      left: 0;
      pointer-events: none;
      z-index: 9999;
      transform: translate3d(960px, 540px, 0);
    }}
    .vector-cursor {{
      width: 32px;
      height: 32px;
      filter: drop-shadow(0 6px 14px rgba(0, 0, 0, 0.8));
    }}
    .cursor-ripple {{
      position: absolute;
      top: 2px;
      left: 2px;
      width: 28px;
      height: 28px;
      border-radius: 50%;
      border: 3px solid #22d3ee;
      transform: scale(0);
      opacity: 0;
    }}

    /* Sparkle Star */
    .sparkle-icon {{
      position: absolute;
      filter: drop-shadow(0 0 25px #06b6d4);
      pointer-events: none;
    }}
  </style>
</head>
<body>
<div id="viewport">
  <div class="bg-grid"></div>
  <div class="glow-orb orb-cyan" id="orb1"></div>
  <div class="glow-orb orb-purple" id="orb2"></div>
  <div class="glow-orb orb-amber" id="orb3"></div>

  <div class="stage-3d" id="stage">
    
    <!-- SCENE 1: THE CHAOS HOOK (0.0s - 3.8s) -->
    <div class="scene" id="scene1">
      <div style="position: absolute; top: 90px; display: flex; flex-direction: column; align-items: center;">
        <div class="badge badge-red" id="s1-badge">⚠️ Operational Breakdown</div>
        <h1 class="kinetic-title" id="s1-title" style="margin-top: 14px;">
          MANAGING CYLINDERS<br><span style="color: #ef4444;">ON PAPER REGISTERS?</span>
        </h1>
        <p class="kinetic-sub" id="s1-sub">
          Manual errors, untracked inventory, and stolen customer security deposits
        </p>
      </div>

      <!-- 3D Chaotic Showcase -->
      <div style="position: absolute; top: 380px; width: 1440px; height: 580px; display: flex; justify-content: center; align-items: center; gap: 40px; transform-style: preserve-3d;">
        <!-- Left: Warehouse Chaos Photo Visual -->
        <div class="glass-card" id="s1-photo" style="width: 620px; height: 480px; overflow: hidden; transform: rotateY(12deg); border-color: rgba(239, 68, 68, 0.4);">
          <div class="window-chrome">
            <div class="traffic-dot dot-red"></div>
            <div class="traffic-dot dot-yellow"></div>
            <div class="traffic-dot dot-green"></div>
            <div class="window-url">depot-cctv://warehouse-chaos.local</div>
          </div>
          <img src="{img_01}" style="width: 100%; height: calc(100% - 45px); object-fit: cover; display: block;">
        </div>

        <!-- Right: 2 Warning Data Cards -->
        <div style="display: flex; flex-direction: column; gap: 20px; width: 560px; transform-style: preserve-3d;">
          <div class="glass-card" id="s1-card1" style="padding: 28px; transform: translateZ(40px); border-color: rgba(239, 68, 68, 0.35);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <span style="font-size: 15px; color: #94a3b8; font-weight: 600;">Depot North #04</span>
              <span class="badge badge-red" style="font-size: 11px;">CRITICAL LEAKAGE</span>
            </div>
            <div style="margin-top: 18px; font-size: 52px; font-weight: 900; color: #f87171;">-48 Cylinders</div>
            <div style="font-size: 16px; font-weight: 600; color: #f1f5f9; margin-top: 6px;">Commercial 19kg Lost in Transit</div>
            <div style="margin-top: 14px; padding: 12px; background: rgba(239, 68, 68, 0.12); border-radius: 10px; font-size: 14px; color: #fca5a5;">
              ⚠️ Cylinders unreturned past 45-day threshold.
            </div>
          </div>

          <div class="glass-card" id="s1-card2" style="padding: 28px; transform: translateZ(60px); border-color: rgba(245, 158, 11, 0.35);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <span style="font-size: 15px; color: #94a3b8; font-weight: 600;">Security Deposit Discrepancy</span>
              <span class="badge badge-amber" style="font-size: 11px;">PAPER ERROR</span>
            </div>
            <div style="margin-top: 18px; font-size: 52px; font-weight: 900; color: #fbbf24;">₹78,400</div>
            <div style="font-size: 16px; font-weight: 600; color: #f1f5f9; margin-top: 6px;">Unmatched Customer Deposit Slip</div>
          </div>
        </div>
      </div>
    </div>


    <!-- SCENE 2: SOLUTION & TELEMETRY (3.8s - 7.5s) -->
    <div class="scene" id="scene2">
      <div style="position: absolute; top: 100px; display: flex; flex-direction: column; align-items: center;">
        <div class="badge badge-cyan" id="s2-badge">✨ Next-Generation Cylinder ERP</div>
        <h1 class="kinetic-title" id="s2-title" style="margin-top: 14px;">
          MEET <span style="background: linear-gradient(135deg, #22d3ee, #3b82f6); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">GASFLOW</span>
        </h1>
        <p class="kinetic-sub" id="s2-sub">
          Smart IoT telemetry & cloud intelligence for modern gas distributors
        </p>
      </div>

      <!-- 3D Hardware Telemetry Showcase -->
      <div style="position: absolute; top: 380px; width: 1360px; height: 560px; display: flex; align-items: center; justify-content: center; gap: 50px; transform-style: preserve-3d;">
        <!-- Left Hardware Visual Mockup with Podium Image -->
        <div class="glass-card" id="s2-podium" style="width: 620px; height: 500px; overflow: hidden; position: relative; border-color: rgba(34, 211, 238, 0.35);">
          <div class="window-chrome">
            <div class="traffic-dot dot-red"></div>
            <div class="traffic-dot dot-yellow"></div>
            <div class="traffic-dot dot-green"></div>
            <div class="window-url">telemetry.supergas.com/cylinder-iot</div>
          </div>
          <img src="{img_02}" style="width: 100%; height: calc(100% - 45px); object-fit: cover; display: block;">
          <div style="position: absolute; bottom: 20px; left: 20px; right: 20px; background: rgba(15, 23, 42, 0.9); backdrop-filter: blur(16px); padding: 16px 20px; border-radius: 14px; border: 1px solid rgba(34, 211, 238, 0.3); display: flex; justify-content: space-between; align-items: center;">
            <div style="display: flex; align-items: center; gap: 12px;">
              <div style="width: 12px; height: 12px; border-radius: 50%; background: #22c55e; box-shadow: 0 0 12px #22c55e;"></div>
              <span style="font-weight: 700; font-size: 15px;">Smart Cylinder Scale #SG-401</span>
            </div>
            <span class="badge badge-emerald" style="font-size: 11px;">ONLINE • 60 FPS TELEMETRY</span>
          </div>
        </div>

        <!-- Right Floating Sensor Telemetry Stats -->
        <div style="display: flex; flex-direction: column; gap: 24px; width: 520px; transform-style: preserve-3d;">
          <div class="glass-card" id="s2-chip1" style="padding: 26px; transform: translateZ(40px); border-color: rgba(34, 211, 238, 0.3);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <span style="font-size: 14px; color: #94a3b8; font-weight: 600;">ACTIVE TARE & NET WEIGHT</span>
              <span class="badge badge-cyan" style="font-size: 11px;">DIGITAL LOADCELL</span>
            </div>
            <div style="margin-top: 14px; font-size: 46px; font-weight: 900; color: #22d3ee;" id="s2-weight">14.20 kg</div>
            <div style="font-size: 15px; color: #94a3b8; margin-top: 4px;">Precision 0.05% • Auto-detects theft or leaks in real-time</div>
          </div>

          <div class="glass-card" id="s2-chip2" style="padding: 26px; transform: translateZ(60px); border-color: rgba(16, 185, 129, 0.3);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <span style="font-size: 14px; color: #94a3b8; font-weight: 600;">GEO-FENCED FLEET SECURITY</span>
              <span class="badge badge-emerald" style="font-size: 11px;">GPS LOCKED</span>
            </div>
            <div style="margin-top: 14px; font-size: 34px; font-weight: 800; color: #34d399;">Depot North Zone A</div>
            <div style="font-size: 15px; color: #94a3b8; margin-top: 4px;">Tamper Alert: Armored sensor seal intact • Battery 99%</div>
          </div>
        </div>
      </div>
    </div>


    <!-- SCENE 3: LIVE COMMAND CENTER & CLICK INTERACTION (7.5s - 11.5s) -->
    <div class="scene" id="scene3">
      <div style="position: absolute; top: 80px; display: flex; flex-direction: column; align-items: center;">
        <div class="badge badge-cyan" id="s3-badge">⚡ Real-Time Operations</div>
        <h1 class="kinetic-title" id="s3-title" style="margin-top: 14px;">
          COMMAND YOUR ENTIRE FLEET
        </h1>
        <p class="kinetic-sub" id="s3-sub">
          Live stock balance, revenue velocity, and zero-leakage reconciliation
        </p>
      </div>

      <!-- Main 3D Floating Dashboard Container -->
      <div class="glass-card" id="s3-dashboard" style="position: absolute; top: 350px; width: 1480px; height: 640px; transform: rotateX(8deg) rotateY(-5deg); border-color: rgba(34, 211, 238, 0.35); overflow: hidden;">
        <div class="window-chrome">
          <div class="traffic-dot dot-red"></div>
          <div class="traffic-dot dot-yellow"></div>
          <div class="traffic-dot dot-green"></div>
          <div class="window-url">app.supergas.com/dashboard/live</div>
          <div style="margin-left: auto; display: flex; gap: 12px;">
            <button id="s3-reconcile-btn" style="background: linear-gradient(135deg, #06b6d4, #2563eb); border: none; padding: 10px 24px; border-radius: 10px; color: white; font-weight: 700; font-size: 14px; cursor: pointer; box-shadow: 0 4px 15px rgba(6, 182, 212, 0.4);">
              ⚡ 1-Click Reconcile
            </button>
          </div>
        </div>

        <div style="display: flex; height: calc(100% - 46px);">
          <!-- Left Main UI Screenshot View -->
          <div style="flex: 2; padding: 16px; border-right: 1px solid rgba(255, 255, 255, 0.08); background: #0b1120;">
            <img src="{img_03}" style="width: 100%; height: 100%; object-fit: contain; border-radius: 12px; display: block;">
          </div>

          <!-- Right Floating Live Tally Cards -->
          <div style="flex: 1; padding: 24px; display: flex; flex-direction: column; gap: 18px;">
            <div class="glass-card" style="padding: 22px; border-color: rgba(34, 211, 238, 0.25);">
              <div style="font-size: 13px; color: #94a3b8; font-weight: 600;">TODAY'S NET REVENUE</div>
              <div style="font-size: 42px; font-weight: 900; color: #38bdf8; margin-top: 6px;" id="s3-rev-counter">₹0</div>
              <div style="font-size: 13px; color: #22c55e; font-weight: 600; margin-top: 4px;">↑ +28.4% vs last week</div>
            </div>

            <div class="glass-card" style="padding: 22px; border-color: rgba(16, 185, 129, 0.25);">
              <div style="font-size: 13px; color: #94a3b8; font-weight: 600;">TOTAL CYLINDERS IN CIRCUIT</div>
              <div style="font-size: 42px; font-weight: 900; color: #34d399; margin-top: 6px;" id="s3-cyl-counter">0</div>
              <div style="font-size: 13px; color: #94a3b8; margin-top: 4px;">1,120 Filled • 300 In-Transit</div>
            </div>

            <div class="glass-card" style="padding: 22px; border-color: rgba(245, 158, 11, 0.25);">
              <div style="font-size: 13px; color: #94a3b8; font-weight: 600;">ACTIVE FLEET VEHICLES</div>
              <div style="font-size: 42px; font-weight: 900; color: #fbbf24; margin-top: 6px;">18 / 18</div>
              <div style="font-size: 13px; color: #22d3ee; font-weight: 600; margin-top: 4px;">100% On-Time Delivery Route</div>
            </div>
          </div>
        </div>

        <!-- Toast Notification popping in -->
        <div id="s3-toast" style="position: absolute; top: 60px; right: 40px; background: rgba(16, 185, 129, 0.95); backdrop-filter: blur(20px); color: white; padding: 16px 24px; border-radius: 14px; box-shadow: 0 20px 40px rgba(0, 0, 0, 0.6); display: flex; align-items: center; gap: 14px; opacity: 0; transform: translateY(-20px);">
          <div style="font-size: 24px;">✓</div>
          <div>
            <div style="font-weight: 800; font-size: 15px;">All 1,420 Cylinders Reconciled!</div>
            <div style="font-size: 13px; opacity: 0.9;">Zero inventory leakage recorded across all depots</div>
          </div>
        </div>
      </div>
    </div>


    <!-- SCENE 4: AUTOMATED DUES & PREDICTIVE REFILL (11.5s - 15.5s) -->
    <div class="scene" id="scene4">
      <div style="position: absolute; top: 90px; display: flex; flex-direction: column; align-items: center;">
        <div class="badge badge-amber" id="s4-badge">📈 Predictive Logistics</div>
        <h1 class="kinetic-title" id="s4-title" style="margin-top: 14px;">
          PREDICTIVE RECURRING REFILLS
        </h1>
        <p class="kinetic-sub" id="s4-sub">
          Automatic re-order scheduling before your high-volume clients ever run empty
        </p>
      </div>

      <div style="position: absolute; top: 370px; width: 1440px; height: 600px; display: flex; justify-content: center; align-items: center; gap: 40px; transform-style: preserve-3d;">
        <!-- Left: Inventory Bar Chart Card -->
        <div class="glass-card" id="s4-card1" style="width: 720px; height: 520px; overflow: hidden; transform: rotateY(8deg); border-color: rgba(245, 158, 11, 0.3); background: #0b1120;">
          <div class="window-chrome">
            <div class="traffic-dot dot-red"></div>
            <div class="traffic-dot dot-yellow"></div>
            <div class="traffic-dot dot-green"></div>
            <div class="window-url">app.supergas.com/inventory/stock-dues</div>
          </div>
          <img src="{img_04}" style="width: 100%; height: calc(100% - 45px); object-fit: contain; display: block;">
        </div>

        <!-- Right: Smart Scheduled Order Card with Cart Mockup -->
        <div class="glass-card" id="s4-card2" style="width: 620px; height: 520px; padding: 30px; transform: translateZ(50px); border-color: rgba(6, 182, 212, 0.35); display: flex; flex-direction: column; justify-content: space-between;">
          <div style="display: flex; gap: 20px;">
            <div style="flex: 1;">
              <div class="badge badge-cyan" style="font-size: 11px;">HOTEL / B2B PROFILE</div>
              <div style="margin-top: 14px; font-size: 30px; font-weight: 800; color: #ffffff;">Taj Palace Grand</div>
              <div style="font-size: 15px; color: #94a3b8; margin-top: 2px;">19kg Commercial • 4.2 Cyl/Day</div>
            </div>
            <!-- Mini Cart Screenshot Thumbnail -->
            <div style="width: 130px; height: 130px; border-radius: 12px; overflow: hidden; border: 1px solid rgba(255,255,255,0.15); background: #0b1120;">
              <img src="{img_05}" style="width: 100%; height: 100%; object-fit: cover; display: block;">
            </div>
          </div>

          <!-- Consumption Progress -->
          <div style="background: rgba(255, 255, 255, 0.05); padding: 18px; border-radius: 14px;">
            <div style="display: flex; justify-content: space-between; font-size: 14px; font-weight: 600; margin-bottom: 10px;">
              <span>Predicted Empty Time</span>
              <span style="color: #f59e0b;" id="s4-empty-text">In 18 Hours</span>
            </div>
            <div style="width: 100%; height: 10px; background: rgba(255, 255, 255, 0.1); border-radius: 5px; overflow: hidden;">
              <div id="s4-prog-bar" style="width: 0%; height: 100%; background: linear-gradient(90deg, #f59e0b, #ef4444); border-radius: 5px;"></div>
            </div>
          </div>

          <!-- Auto-Refill Switch Activated -->
          <div style="display: flex; justify-content: space-between; align-items: center; padding: 18px; background: rgba(16, 185, 129, 0.12); border: 1px solid rgba(16, 185, 129, 0.3); border-radius: 14px;">
            <div>
              <div style="font-weight: 700; font-size: 16px; color: #34d399;">Auto-Refill Dispatch Triggered</div>
              <div style="font-size: 13px; color: #94a3b8; margin-top: 2px;">24 Cylinders queued for tomorrow 08:30 AM</div>
            </div>
            <div style="width: 50px; height: 28px; background: #10b981; border-radius: 14px; position: relative;">
              <div style="width: 24px; height: 24px; background: white; border-radius: 50%; position: absolute; right: 2px; top: 2px;"></div>
            </div>
          </div>
        </div>
      </div>
    </div>


    <!-- SCENE 5: 1-CLICK ORDER CONVERT & DISPATCH (15.5s - 19.5s) -->
    <div class="scene" id="scene5">
      <div style="position: absolute; top: 80px; display: flex; flex-direction: column; align-items: center;">
        <div class="badge badge-emerald" id="s5-badge">🚀 Instant Fulfillment</div>
        <h1 class="kinetic-title" id="s5-title" style="margin-top: 14px;">
          ONE-CLICK FULFILLMENT ENGINE
        </h1>
        <p class="kinetic-sub" id="s5-sub">
          Convert booked orders to invoiced deliveries in under 2 seconds
        </p>
      </div>

      <!-- 3D Fulfillment Stage -->
      <div style="position: absolute; top: 360px; width: 1400px; height: 620px; display: flex; justify-content: center; align-items: center; gap: 50px; transform-style: preserve-3d;">
        <!-- Left: Phone Order Mockup with Image -->
        <div class="glass-card" id="s5-phone" style="width: 480px; height: 560px; overflow: hidden; border-color: rgba(6, 182, 212, 0.35); background: #0b1120;">
          <div class="window-chrome">
            <div class="traffic-dot dot-red"></div>
            <div class="traffic-dot dot-yellow"></div>
            <div class="traffic-dot dot-green"></div>
            <div class="window-url">orders.supergas.com</div>
          </div>
          <img src="{img_06}" style="width: 100%; height: calc(100% - 45px); object-fit: contain; display: block;">
        </div>

        <!-- Right: Dispatch Action Terminal -->
        <div class="glass-card" id="s5-terminal" style="width: 680px; height: 540px; padding: 36px; border-color: rgba(16, 185, 129, 0.35); display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <span class="badge badge-cyan">ORDER #SG-8942</span>
              <span id="s5-status-pill" class="badge badge-amber">PENDING CONVERSION</span>
            </div>
            <div style="margin-top: 24px; font-size: 38px; font-weight: 800; color: #ffffff;">The Oberoi Grand Hotel</div>
            <div style="font-size: 16px; color: #94a3b8; margin-top: 6px;">Delivery: 20x Commercial 19kg (₹52,800.00)</div>
          </div>

          <div style="background: rgba(255, 255, 255, 0.04); padding: 20px; border-radius: 14px; display: flex; justify-content: space-between; align-items: center;">
            <div>
              <div style="font-size: 13px; color: #94a3b8;">Allocated Vehicle</div>
              <div style="font-size: 18px; font-weight: 700; color: #ffffff; margin-top: 4px;">Truck #WB-02-AK-9921</div>
            </div>
            <div style="text-align: right;">
              <div style="font-size: 13px; color: #94a3b8;">Driver / Pilot</div>
              <div style="font-size: 18px; font-weight: 700; color: #ffffff; margin-top: 4px;">Rajesh Sharma (Verified)</div>
            </div>
          </div>

          <!-- Clickable Dispatch Button -->
          <button id="s5-convert-btn" style="background: linear-gradient(135deg, #10b981, #059669); border: none; padding: 20px; border-radius: 16px; color: white; font-weight: 900; font-size: 20px; cursor: pointer; box-shadow: 0 10px 25px rgba(16, 185, 129, 0.4); display: flex; justify-content: center; align-items: center; gap: 12px;">
            <span>⚡ Convert to Tax Invoice & Dispatch</span>
          </button>
        </div>
      </div>
    </div>


    <!-- SCENE 6: AUDIT-READY GST & ACCOUNTING (19.5s - 23.5s) -->
    <div class="scene" id="scene6">
      <div style="position: absolute; top: 90px; display: flex; flex-direction: column; align-items: center;">
        <div class="badge badge-cyan" id="s6-badge">📑 Compliance & Finance</div>
        <h1 class="kinetic-title" id="s6-title" style="margin-top: 14px;">
          AUDIT-READY GST & TAX LEDGERS
        </h1>
        <p class="kinetic-sub" id="s6-sub">
          Instant multi-rate tax computation and one-click Excel / Tally exports
        </p>
      </div>

      <div style="position: absolute; top: 370px; width: 1440px; height: 600px; display: flex; justify-content: center; align-items: center; gap: 50px; transform-style: preserve-3d;">
        <!-- Left: GST Dashboard Visual with Image -->
        <div class="glass-card" id="s6-card1" style="width: 760px; height: 520px; overflow: hidden; transform: rotateY(-6deg); border-color: rgba(6, 182, 212, 0.35); background: #0b1120;">
          <div class="window-chrome">
            <div class="traffic-dot dot-red"></div>
            <div class="traffic-dot dot-yellow"></div>
            <div class="traffic-dot dot-green"></div>
            <div class="window-url">app.supergas.com/reports/gst-hub</div>
          </div>
          <img src="{img_07}" style="width: 100%; height: calc(100% - 45px); object-fit: contain; display: block;">
        </div>

        <!-- Right: Tax Breakdown & Excel Download Card -->
        <div class="glass-card" id="s6-card2" style="width: 540px; height: 520px; padding: 32px; transform: translateZ(50px); border-color: rgba(16, 185, 129, 0.35); display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <div class="badge badge-emerald">100% GSTR-1 COMPLIANT</div>
            <div style="margin-top: 20px; font-size: 32px; font-weight: 800; color: #ffffff;">Tax Breakdown Summary</div>
            <div style="font-size: 14px; color: #94a3b8; margin-top: 4px;">Automated CGST + SGST Ledger Balancing</div>
          </div>

          <div style="display: flex; flex-direction: column; gap: 12px;">
            <div style="display: flex; justify-content: space-between; padding: 12px 16px; background: rgba(255, 255, 255, 0.04); border-radius: 10px; font-size: 15px;">
              <span style="color: #94a3b8;">Taxable Gas Value (5%)</span>
              <span style="font-weight: 700; color: #ffffff;">₹1,42,800.00</span>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 12px 16px; background: rgba(255, 255, 255, 0.04); border-radius: 10px; font-size: 15px;">
              <span style="color: #94a3b8;">CGST (2.5%)</span>
              <span style="font-weight: 700; color: #22d3ee;">₹3,570.00</span>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 12px 16px; background: rgba(255, 255, 255, 0.04); border-radius: 10px; font-size: 15px;">
              <span style="color: #94a3b8;">SGST (2.5%)</span>
              <span style="font-weight: 700; color: #22d3ee;">₹3,570.00</span>
            </div>
            <div style="display: flex; justify-content: space-between; padding: 14px 16px; background: rgba(16, 185, 129, 0.15); border: 1px solid rgba(16, 185, 129, 0.3); border-radius: 10px; font-size: 17px; font-weight: 800;">
              <span>Total Audit Balance</span>
              <span style="color: #34d399;">₹1,49,940.00</span>
            </div>
          </div>

          <button id="s6-export-btn" style="background: linear-gradient(135deg, #059669, #0284c7); border: none; padding: 16px; border-radius: 12px; color: white; font-weight: 800; font-size: 17px; cursor: pointer; display: flex; justify-content: center; align-items: center; gap: 10px; box-shadow: 0 8px 20px rgba(5, 150, 105, 0.3);">
            <span>📊 Download GST Report (.xlsx)</span>
          </button>
        </div>
      </div>
    </div>


    <!-- SCENE 7: EXECUTIVE ANALYTICS (23.5s - 27.5s) -->
    <div class="scene" id="scene7">
      <div style="position: absolute; top: 90px; display: flex; flex-direction: column; align-items: center;">
        <div class="badge badge-purple" style="background: rgba(168, 85, 247, 0.2); color: #c084fc; border: 1px solid rgba(192, 132, 252, 0.4);" id="s7-badge">📊 Deep Business Intelligence</div>
        <h1 class="kinetic-title" id="s7-title" style="margin-top: 14px;">
          PROFIT MARGINS & RETENTION
        </h1>
        <p class="kinetic-sub" id="s7-sub">
          Segment breakdown, churn alerts, and delivery route optimization
        </p>
      </div>

      <div style="position: absolute; top: 370px; width: 1440px; height: 600px; display: flex; justify-content: center; align-items: center; gap: 50px; transform-style: preserve-3d;">
        <!-- Left: Donut Analytics Chart Visual with Image -->
        <div class="glass-card" id="s7-card1" style="width: 560px; height: 540px; overflow: hidden; border-color: rgba(168, 85, 247, 0.35); background: #0b1120;">
          <div class="window-chrome">
            <div class="traffic-dot dot-red"></div>
            <div class="traffic-dot dot-yellow"></div>
            <div class="traffic-dot dot-green"></div>
            <div class="window-url">analytics.supergas.com</div>
          </div>
          <img src="{img_08}" style="width: 100%; height: calc(100% - 45px); object-fit: contain; display: block;">
        </div>

        <!-- Right: 3 Metric Cards Stacking -->
        <div style="display: flex; flex-direction: column; gap: 20px; width: 620px; transform-style: preserve-3d;">
          <div class="glass-card" id="s7-stat1" style="padding: 24px; border-color: rgba(34, 211, 238, 0.3); transform: translateZ(30px);">
            <div style="display: flex; justify-content: space-between;">
              <span style="font-size: 14px; color: #94a3b8; font-weight: 600;">COMMERCIAL B2B SHARE</span>
              <span style="color: #22d3ee; font-weight: 700;">68.4% Volume</span>
            </div>
            <div style="margin-top: 10px; font-size: 38px; font-weight: 900; color: #ffffff;">₹18.4 Lakhs/Mo</div>
            <div style="margin-top: 12px; width: 100%; height: 8px; background: rgba(255,255,255,0.1); border-radius: 4px; overflow: hidden;">
              <div style="width: 68.4%; height: 100%; background: #06b6d4;"></div>
            </div>
          </div>

          <div class="glass-card" id="s7-stat2" style="padding: 24px; border-color: rgba(16, 185, 129, 0.3); transform: translateZ(50px);">
            <div style="display: flex; justify-content: space-between;">
              <span style="font-size: 14px; color: #94a3b8; font-weight: 600;">EMPTY CYLINDER TURNAROUND</span>
              <span style="color: #34d399; font-weight: 700;">-64% Faster</span>
            </div>
            <div style="margin-top: 10px; font-size: 38px; font-weight: 900; color: #34d399;">2.4 Days Avg</div>
            <div style="font-size: 14px; color: #94a3b8; margin-top: 4px;">Down from 6.8 days with manual paper logs</div>
          </div>

          <div class="glass-card" id="s7-stat3" style="padding: 24px; border-color: rgba(245, 158, 11, 0.3); transform: translateZ(70px);">
            <div style="display: flex; justify-content: space-between;">
              <span style="font-size: 14px; color: #94a3b8; font-weight: 600;">LOST DEPOSITS RECOVERED</span>
              <span class="badge badge-amber" style="font-size: 10px;">ZERO LOSS</span>
            </div>
            <div style="margin-top: 10px; font-size: 38px; font-weight: 900; color: #fbbf24;">₹0 Unreconciled</div>
            <div style="font-size: 14px; color: #94a3b8; margin-top: 4px;">100% deposit matching with digital ledger</div>
          </div>
        </div>
      </div>
    </div>


    <!-- SCENE 8: GRAND FINALE CTA (27.5s - 32.0s) -->
    <div class="scene" id="scene8" style="position: relative;">
      <!-- Background Finale Artwork with Subtle Vignette -->
      <div style="position: absolute; inset: 0; opacity: 0.22; pointer-events: none; overflow: hidden;">
        <img src="{img_09}" style="width: 100%; height: 100%; object-fit: cover;">
      </div>

      <div style="display: flex; flex-direction: column; align-items: center; text-align: center; position: relative; z-index: 2;">
        <div class="badge badge-cyan" id="s8-badge" style="padding: 8px 24px; font-size: 16px;">
          🚀 Scale Your Gas Network
        </div>
        
        <h1 class="kinetic-title" id="s8-title" style="font-size: 84px; margin-top: 24px; line-height: 1.05;">
          ZERO LOST CYLINDERS.<br>
          <span style="background: linear-gradient(135deg, #06b6d4, #10b981); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
            100% OPERATIONAL CLARITY.
          </span>
        </h1>

        <p class="kinetic-sub" id="s8-sub" style="font-size: 30px; margin-top: 24px; max-width: 1000px;">
          SuperGas GasFlow transforms regional gas distributorships into automated, high-margin, scalable enterprises.
        </p>

        <!-- Final Glowing Action Box -->
        <div style="margin-top: 48px; display: flex; flex-direction: column; align-items: center; gap: 20px;">
          <div style="display: flex; gap: 24px;">
            <div style="background: linear-gradient(135deg, #06b6d4, #2563eb); padding: 22px 54px; border-radius: 9999px; font-weight: 900; font-size: 24px; color: white; box-shadow: 0 12px 35px rgba(6, 182, 212, 0.5); display: flex; align-items: center; gap: 14px;">
              <span>Book A 15-Min Live Demo</span>
              <span>→</span>
            </div>
          </div>

          <div style="font-size: 22px; color: #94a3b8; font-weight: 600; letter-spacing: 0.5px;">
            Visit <span style="color: #22d3ee; font-weight: 800;">www.supergas.com</span> • Cloud & Mobile Ready
          </div>
        </div>
      </div>
    </div>

  </div> <!-- /stage-3d -->

  <!-- Animated Virtual Cursor -->
  <div id="cursor-container">
    <svg class="vector-cursor" viewBox="0 0 24 24" fill="none">
      <path d="M5.65376 12.3673H5.46026L5.31717 12.4976L0.500002 16.8829L0.500002 1.19841L11.7841 12.3673H5.65376Z" fill="#06B6D4" stroke="#FFFFFF" stroke-width="1.5"/>
    </svg>
    <div class="cursor-ripple" id="cursor-ripple"></div>
  </div>

  <!-- Sparkle Accent Star -->
  <svg class="sparkle-icon" id="sparkle" width="48" height="48" viewBox="0 0 24 24" fill="none">
    <path d="M12 0L14.5 9.5L24 12L14.5 14.5L12 24L9.5 14.5L0 12L9.5 9.5L12 0Z" fill="#22D3EE"/>
  </svg>
</div>

<script>
  function easeOutCubic(t) {{ return 1 - Math.pow(1 - t, 3); }}
  function easeInOutCubic(t) {{ return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }}
  function easeOutBack(t) {{ const c1 = 1.70158; const c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); }}
  function clamp(v, min, max) {{ return Math.max(min, Math.min(max, v)); }}

  const stage = document.getElementById('stage');
  const cursor = document.getElementById('cursor-container');
  const ripple = document.getElementById('cursor-ripple');
  const sparkle = document.getElementById('sparkle');
  const orb1 = document.getElementById('orb1');
  const orb2 = document.getElementById('orb2');

  const scenes = [
    {{ id: 'scene1', start: 0.0, end: 3.8 }},
    {{ id: 'scene2', start: 3.8, end: 7.5 }},
    {{ id: 'scene3', start: 7.5, end: 11.5 }},
    {{ id: 'scene4', start: 11.5, end: 15.5 }},
    {{ id: 'scene5', start: 15.5, end: 19.5 }},
    {{ id: 'scene6', start: 19.5, end: 23.5 }},
    {{ id: 'scene7', start: 23.5, end: 27.5 }},
    {{ id: 'scene8', start: 27.5, end: 32.0 }},
  ];

  window.renderFrame = function(t) {{
    const ox1 = 100 + Math.sin(t * 0.8) * 120;
    const oy1 = -200 + Math.cos(t * 0.7) * 80;
    orb1.style.transform = `translate3d(${{ox1}}px, ${{oy1}}px, 0)`;

    const ox2 = 100 + Math.cos(t * 0.6) * 100;
    const oy2 = -300 + Math.sin(t * 0.5) * 80;
    orb2.style.transform = `translate3d(${{ox2}}px, ${{oy2}}px, 0)`;

    scenes.forEach((sc) => {{
      const el = document.getElementById(sc.id);
      if (t < sc.start - 0.2 || t > sc.end + 0.2) {{
        el.style.opacity = '0';
        el.style.display = 'none';
        return;
      }}
      el.style.display = 'flex';

      let op = 1;
      let progress = (t - sc.start) / (sc.end - sc.start);
      if (t < sc.start + 0.3) {{
        op = easeOutCubic((t - sc.start) / 0.3);
      }} else if (t > sc.end - 0.3) {{
        op = easeOutCubic((sc.end - t) / 0.3);
      }}
      el.style.opacity = clamp(op, 0, 1);

      const stageZoom = 1 + progress * 0.04;
      el.style.transform = `scale(${{stageZoom}})`;
    }});

    // Scene 1: Chaos Hook (0.0s - 3.8s)
    if (t >= 0.0 && t <= 3.8) {{
      const photo = document.getElementById('s1-photo');
      const c1 = document.getElementById('s1-card1');
      const c2 = document.getElementById('s1-card2');

      const ep = easeOutBack(clamp(t / 0.7, 0, 1));
      photo.style.transform = `translate3d(${{(1 - ep) * -80}}px, 0, 0) rotateY(12deg)`;

      const e1 = easeOutBack(clamp((t - 0.2) / 0.6, 0, 1));
      c1.style.transform = `translate3d(0, ${{(1 - e1) * 60}}px, 40px)`;

      const e2 = easeOutBack(clamp((t - 0.4) / 0.6, 0, 1));
      c2.style.transform = `translate3d(0, ${{(1 - e2) * 60}}px, 60px)`;

      cursor.style.opacity = '0';
      sparkle.style.opacity = '0';
    }}

    // Scene 2: Telemetry Reveal (3.8s - 7.5s)
    if (t >= 3.8 && t <= 7.5) {{
      const lt = t - 3.8;
      const podium = document.getElementById('s2-podium');
      const chip1 = document.getElementById('s2-chip1');
      const chip2 = document.getElementById('s2-chip2');

      const ep = easeOutBack(clamp(lt / 0.7, 0, 1));
      podium.style.transform = `translate3d(${{(1 - ep) * -100}}px, 0, 0)`;

      const ec1 = easeOutBack(clamp((lt - 0.3) / 0.6, 0, 1));
      chip1.style.transform = `translate3d(0, ${{(1 - ec1) * 60}}px, 40px)`;

      const ec2 = easeOutBack(clamp((lt - 0.5) / 0.6, 0, 1));
      chip2.style.transform = `translate3d(0, ${{(1 - ec2) * 60}}px, 60px)`;

      const weightEl = document.getElementById('s2-weight');
      const currentWeight = (14.20 - (1 - clamp(lt / 1.5, 0, 1)) * 3.4).toFixed(2);
      weightEl.innerText = `${{currentWeight}} kg`;

      sparkle.style.opacity = '1';
      sparkle.style.left = '420px';
      sparkle.style.top = '360px';
      sparkle.style.transform = `rotate(${{t * 90}}deg) scale(${{1 + Math.sin(t * 6) * 0.2}})`;

      cursor.style.opacity = '0';
    }}

    // Scene 3: Command Center (7.5s - 11.5s)
    if (t >= 7.5 && t <= 11.5) {{
      const lt = t - 7.5;
      const dash = document.getElementById('s3-dashboard');

      const ed = easeOutCubic(clamp(lt / 0.8, 0, 1));
      dash.style.transform = `translate3d(0, ${{(1 - ed) * 80}}px, 0) rotateX(8deg) rotateY(-5deg)`;

      const countProgress = easeOutCubic(clamp(lt / 1.8, 0, 1));
      const curRev = Math.round(countProgress * 248500).toLocaleString('en-IN');
      document.getElementById('s3-rev-counter').innerText = `₹${{curRev}}`;

      const curCyl = Math.round(countProgress * 1420).toLocaleString('en-IN');
      document.getElementById('s3-cyl-counter').innerText = `${{curCyl}}`;

      cursor.style.opacity = '1';
      const btn = document.getElementById('s3-reconcile-btn');
      const toast = document.getElementById('s3-toast');

      if (lt < 1.4) {{
        const cp = easeInOutCubic(clamp(lt / 1.4, 0, 1));
        const cx = 1100 + cp * 490;
        const cy = 700 - cp * 290;
        cursor.style.transform = `translate3d(${{cx}}px, ${{cy}}px, 0)`;
        btn.style.transform = 'scale(1)';
        ripple.style.opacity = '0';
      }} else if (lt >= 1.4 && lt < 2.0) {{
        cursor.style.transform = `translate3d(1590px, 410px, 0) scale(0.9)`;
        btn.style.transform = 'scale(0.95)';
        
        const rp = (lt - 1.4) / 0.5;
        ripple.style.opacity = `${{1 - rp}}`;
        ripple.style.transform = `scale(${{rp * 3}})`;

        const tp = easeOutBack(clamp((lt - 1.6) / 0.4, 0, 1));
        toast.style.opacity = `${{tp}}`;
        toast.style.transform = `translateY(${{(1 - tp) * -30}}px)`;
      }} else {{
        cursor.style.transform = `translate3d(1590px, 410px, 0) scale(1)`;
        btn.style.transform = 'scale(1)';
        ripple.style.opacity = '0';
        toast.style.opacity = '1';
        toast.style.transform = 'translateY(0)';
      }}
    }}

    // Scene 4: Predictive Refills (11.5s - 15.5s)
    if (t >= 11.5 && t <= 15.5) {{
      const lt = t - 11.5;
      const c1 = document.getElementById('s4-card1');
      const c2 = document.getElementById('s4-card2');
      const bar = document.getElementById('s4-prog-bar');

      const e1 = easeOutBack(clamp(lt / 0.7, 0, 1));
      c1.style.transform = `translate3d(${{(1 - e1) * -80}}px, 0, 0) rotateY(8deg)`;

      const e2 = easeOutBack(clamp((lt - 0.2) / 0.7, 0, 1));
      c2.style.transform = `translate3d(0, ${{(1 - e2) * 80}}px, 50px)`;

      const bp = easeInOutCubic(clamp(lt / 2.0, 0, 1));
      bar.style.width = `${{bp * 85}}%`;

      cursor.style.opacity = '0';
    }}

    // Scene 5: 1-Click Order Fulfillment (15.5s - 19.5s)
    if (t >= 15.5 && t <= 19.5) {{
      const lt = t - 15.5;
      const phone = document.getElementById('s5-phone');
      const term = document.getElementById('s5-terminal');
      const btn = document.getElementById('s5-convert-btn');
      const statusPill = document.getElementById('s5-status-pill');

      const ep = easeOutBack(clamp(lt / 0.7, 0, 1));
      phone.style.transform = `translate3d(${{(1 - ep) * -100}}px, 0, 0)`;

      const et = easeOutBack(clamp((lt - 0.2) / 0.7, 0, 1));
      term.style.transform = `translate3d(0, ${{(1 - et) * 80}}px, 0)`;

      cursor.style.opacity = '1';
      if (lt < 1.4) {{
        const cp = easeInOutCubic(clamp(lt / 1.4, 0, 1));
        const cx = 800 + cp * 370;
        const cy = 720 + cp * 120;
        cursor.style.transform = `translate3d(${{cx}}px, ${{cy}}px, 0)`;
        btn.style.transform = 'scale(1)';
        ripple.style.opacity = '0';
      }} else if (lt >= 1.4 && lt < 2.0) {{
        cursor.style.transform = `translate3d(1170px, 840px, 0) scale(0.9)`;
        btn.style.transform = 'scale(0.96)';

        const rp = (lt - 1.4) / 0.5;
        ripple.style.opacity = `${{1 - rp}}`;
        ripple.style.transform = `scale(${{rp * 3}})`;

        statusPill.className = 'badge badge-emerald';
        statusPill.innerText = 'DISPATCHED ✓';
        statusPill.style.transform = 'scale(1.15)';
      }} else {{
        cursor.style.transform = `translate3d(1170px, 840px, 0) scale(1)`;
        btn.style.transform = 'scale(1)';
        statusPill.style.transform = 'scale(1)';
        ripple.style.opacity = '0';
      }}
    }}

    // Scene 6: Audit-Ready GST (19.5s - 23.5s)
    if (t >= 19.5 && t <= 23.5) {{
      const lt = t - 19.5;
      const c1 = document.getElementById('s6-card1');
      const c2 = document.getElementById('s6-card2');
      const btn = document.getElementById('s6-export-btn');

      const e1 = easeOutBack(clamp(lt / 0.7, 0, 1));
      c1.style.transform = `translate3d(${{(1 - e1) * -80}}px, 0, 0) rotateY(-6deg)`;

      const e2 = easeOutBack(clamp((lt - 0.2) / 0.7, 0, 1));
      c2.style.transform = `translate3d(0, ${{(1 - e2) * 80}}px, 50px)`;

      cursor.style.opacity = '1';
      if (lt < 1.5) {{
        const cp = easeInOutCubic(clamp(lt / 1.5, 0, 1));
        const cx = 950 + cp * 300;
        const cy = 600 + cp * 230;
        cursor.style.transform = `translate3d(${{cx}}px, ${{cy}}px, 0)`;
        btn.style.transform = 'scale(1)';
      }} else if (lt >= 1.5 && lt < 2.1) {{
        cursor.style.transform = `translate3d(1250px, 830px, 0) scale(0.9)`;
        btn.style.transform = 'scale(0.96)';
        btn.innerText = '✓ Downloaded GasFlow_GST.xlsx';
      }} else {{
        cursor.style.transform = `translate3d(1250px, 830px, 0) scale(1)`;
        btn.style.transform = 'scale(1)';
      }}
    }}

    // Scene 7: Analytics (23.5s - 27.5s)
    if (t >= 23.5 && t <= 27.5) {{
      const lt = t - 23.5;
      const c1 = document.getElementById('s7-card1');
      const s1 = document.getElementById('s7-stat1');
      const s2 = document.getElementById('s7-stat2');
      const s3 = document.getElementById('s7-stat3');

      const e1 = easeOutBack(clamp(lt / 0.7, 0, 1));
      c1.style.transform = `translate3d(${{(1 - e1) * -80}}px, 0, 0)`;

      const es1 = easeOutBack(clamp((lt - 0.2) / 0.6, 0, 1));
      s1.style.transform = `translate3d(0, ${{(1 - es1) * 60}}px, 30px)`;

      const es2 = easeOutBack(clamp((lt - 0.4) / 0.6, 0, 1));
      s2.style.transform = `translate3d(0, ${{(1 - es2) * 60}}px, 50px)`;

      const es3 = easeOutBack(clamp((lt - 0.6) / 0.6, 0, 1));
      s3.style.transform = `translate3d(0, ${{(1 - es3) * 60}}px, 70px)`;

      cursor.style.opacity = '0';
    }}

    // Scene 8: Grand Finale CTA (27.5s - 32.0s)
    if (t >= 27.5 && t <= 32.0) {{
      const lt = t - 27.5;
      const title = document.getElementById('s8-title');

      const et = easeOutBack(clamp(lt / 0.8, 0, 1));
      title.style.transform = `scale(${{0.9 + et * 0.1}})`;

      sparkle.style.opacity = '1';
      sparkle.style.left = '960px';
      sparkle.style.top = '220px';
      sparkle.style.transform = `rotate(${{t * 120}}deg) scale(${{1.2 + Math.sin(t * 8) * 0.3}})`;

      cursor.style.opacity = '0';
    }}
  }};

  window.renderFrame(0);
</script>
</body>
</html>
'''

output_path = "/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/engine/ad_template.html"
with open(output_path, "w") as f:
    f.write(html_content)

print(f"Generated {output_path} successfully with all Base64 images embedded! Size: {len(html_content)} bytes")
