# EffectCraft Motion Graphics Project Setup Guide
**Project:** GasFlow LPG Distribution ERP — SaaS Launch Commercial (Zelios / LangEase Style)  
**Tool:** EffectCraft 0.25.1 (`/Applications/EffectCraft.app`)  
**Duration:** 32.0 Seconds | **Framerate:** 60.0 fps | **Resolution:** 1920 × 1080 (16:9 FHD)  
**Style:** High-energy music-driven SaaS commercial with 3D floating UI, kinetic text, and cursor clicks (No Voiceover).

---

## 1. Project Directory & Assets

All 9 scene assets are staged and ready in:  
📁 `motion_graphics_ad/assets/`

| Filename | Scene | Asset Role |
| :--- | :--- | :--- |
| `01_chaos_hook.jpg` | **Scene 1 (0:00–0:06)** | 3D dark warehouse with red alert lighting & floating error paperwork. |
| `02_smart_cylinders_podium.jpg` | **Scene 2 (0:06–0:08)** | Minimalist 3D metallic LPG cylinders on reflective podium with cyan gauges. |
| `03_dashboard_kpis.png` | **Scene 3 (0:08–0:13)** | Live GasFlow Dashboard with 6 KPI counters and summary tables. |
| `04_stock_bars_and_dues.png` | **Scene 3 (0:10–0:13)** | Grouped Filled vs. Empty stock bars & horizontal cylinder dues. |
| `05_future_orders_cart.png` | **Scene 4 (0:13–0:18)** | Future Orders & Pre-Sales Cart dialog with date scheduling. |
| `06_orders_one_click_convert.png` | **Scene 4 (0:18–0:22)** | Orders management table highlighting the "⚡ Convert to Sale" button. |
| `07_gst_excel_export.png` | **Scene 5 (0:22–0:26)** | Monthly GST Bills hub with Outward & Inward Excel download cards. |
| `08_analytics_and_donuts.png` | **Scene 6 (0:26–0:29)** | Sales vs. Purchases line trend & Collections Donut chart. |
| `09_cta_finale.jpg` | **Scene 7 (0:29–0:32)** | Futuristic SaaS finale banner with glassmorphic tablet & gold coins. |

---

## 2. Setting Up the Composition in EffectCraft

1. Launch **EffectCraft** from your Applications folder (`/Applications/EffectCraft.app`).
2. Go to **Composition ▸ New Composition** (or `Cmd + N`):
   - **Composition Name:** `GasFlow_Launch_Ad_Main`
   - **Preset / Size:** `1920 x 1080`
   - **Pixel Aspect Ratio:** `Square Pixels (1.0)`
   - **Frame Rate:** `60 fps`
   - **Duration:** `32.00` seconds (1920 frames)
   - **Background Color:** `#0B0F19` (Deep Slate Navy)
3. Drag the folder `motion_graphics_ad/assets/` into EffectCraft's **Project Panel**.

---

## 3. The 3D Environment (Camera & Lighting)

To give the UI screens the signature Zelios 3D floating depth:

1. **Create a Camera Layer**:
   - Go to **Layer ▸ New ▸ Camera...**
   - **Type:** One-Node Camera
   - **Preset:** 50mm
2. **Create a Point Light**:
   - Go to **Layer ▸ New ▸ Light...**
   - **Light Type:** Point
   - **Color:** `#E0F2FE` (Soft cool white/cyan)
   - **Intensity:** `120%`
   - **Position:** `[960, 300, -800]`
3. **Global Background Solid**:
   - Go to **Layer ▸ New ▸ Solid...** (`Cmd + Y`), color `#0B0F19`, rename to `BG_Dark`.

---

## 4. Scene-by-Scene Layer Setup & Keyframing

### Scene 1: The Hook — "Still Tracking on Paper?" (0:00 – 0:06)
* **Layer 1: Background Footage (`01_chaos_hook.jpg`)**:
  - Scale: `100%` at `0:00` ➔ `115%` at `0:06` (Linear zoom).
  - Effect ▸ Blur & Sharpen ▸ **Fast Blur**: `Blurriness: 12`.
  - Opacity: `70%`.
* **Layer 2: Kinetic Typography Text Layers** (Font: *Inter Black* or *Plus Jakarta Sans Bold*, Color: `#FFFFFF`):
  - **Text 1 (0:00 – 0:02)**: `"STILL TRACKING"`
  - **Text 2 (0:02 – 0:04)**: `"GAS CYLINDERS"`
  - **Text 3 (0:04 – 0:06)**: `"ON PAPER?"` *(Color: `#EF4444` Red)*
  - *Animation*: Scale `85%` ➔ `100%` with spring ease (`Speed: 80%`, `Influence: 60%`).
* **Audio Cue**: Ticking clock / snare buildup.

---

### Scene 2: The Reveal — "Meet GasFlow" (0:06 – 0:08)
* **Layer 1: 3D Cylinders Reveal (`02_smart_cylinders_podium.jpg`)**:
  - In-Point: `0:06`
  - Scale: `120%` ➔ `100%` with heavy ease-out on the bass drop (`0:06:15`).
* **Layer 2: Bold Title Card**:
  - `"MEET GASFLOW"` (Size: `96pt`, Color: `#38BDF8` Cyan).
  - Subtitle: `"The Intelligent LPG Distribution ERP"` (Size: `36pt`, Color: `#94A3B8`).
* **Audio Cue**: Heavy bass drop kick drum + cyber whoosh.

---

### Scene 3: Real-Time Dual Inventory (0:08 – 0:13)
* **Layer 1: Dashboard UI Card (`03_dashboard_kpis.png`)**:
  - Enable **3D Layer** switch `[3D]` on the layer.
  - **Y-Rotation:** `-10°`, **X-Rotation:** `6°`.
  - Effect ▸ Perspective ▸ **Drop Shadow**: `Opacity: 45%`, `Distance: 40`, `Softness: 60`.
  - Position: Glide from `[1200, 580, 0]` to `[960, 540, 0]` between `0:08` and `0:11`.
* **Layer 2: Stock Bars Overlay (`04_stock_bars_and_dues.png`)**:
  - In-point: `0:11`.
  - Crop tightly around the *Filled vs. Empty Stock* grouped bars.
  - Scale: Pop from `0%` ➔ `100%` with bounce overshoot (`0:11:00` to `0:11:20`).
* **Layer 3: Kinetic Text**:
  - `"ZERO CYLINDER LEAKAGE"` (Accent Color: `#22C55E` Lime).
  - Subtitle: `"Filled vs. Empty Stock in Real Time"`.

---

### Scene 4: Future Orders Pre-Sales Cart (0:13 – 0:22)
* **Layer 1: Order Modal (`05_future_orders_cart.png`)**:
  - 3D Layer: `ON`.
  - Center position: `[960, 540, 0]`.
  - Scale: `90%` ➔ `100%`.
* **Layer 2: Animated Cursor (Vector Arrow PNG)**:
  - Animate cursor moving from bottom right to the **"Select Customer"** field (`0:14`), then to **"Schedule Date"** (`0:15`), then down to the **"⚡ Convert to Sale"** button on `06_orders_one_click_convert.png` (`0:18`).
  - *Click Effect*: Keyframe cursor scale `100%` ➔ `80%` ➔ `100%` on click frame.
* **Layer 3: Expanding Ripple Shape**:
  - A circular shape layer with `Stroke: 4px Cyan`, `Fill: None`, expanding radius `0` ➔ `120px`, opacity `100%` ➔ `0%` right on the click!
* **Layer 4: Kinetic Text**:
  - `"FUTURE ORDERS CART"` (Color: `#38BDF8`).
  - `"⚡ 1-Click Convert to Live Sale"`.

---

### Scene 5: Instant Billing & GST Excel (0:22 – 0:26)
* **Layer 1: Inward & Outward GST Reports (`07_gst_excel_export.png`)**:
  - 3D Layer: `ON`, **Y-Rotation:** `12°`.
  - Zoom into the green **"Sales GST (Outward Supply)"** and **"Purchased GST (Inward Supply)"** buttons.
* **Layer 2: Kinetic Text**:
  - `"1-CLICK GST FILING"`
  - `"GSTR-1 & GSTR-2 Excel Ready for Your CA"`.

---

### Scene 6: Modern Business Intelligence (0:26 – 0:29)
* **Layer 1: Analytics Hub (`08_analytics_and_donuts.png`)**:
  - Fast horizontal pan across the *Sales vs. Purchases* linear graph and the *Collections by Payment* donut chart.
* **Layer 2: Kinetic Text**:
  - `"ACTIONABLE ANALYTICS"`
  - `"Track Every Rupee, Every Day"`.

---

### Scene 7: Grand Finale & Call to Action (0:29 – 0:32)
* **Layer 1: SaaS Climax Banner (`09_cta_finale.jpg`)**:
  - Center scale: `100%` with gentle breathing drift.
* **Layer 2: Logo & CTA Title Cards**:
  - Center: `"GASFLOW"` (Bold uppercase, `#FFFFFF`).
  - Tagline: `"Run Your Gas Agency on Autopilot."`
  - Button Solid: Rounded rectangle `#2563eb` with text: `👉 BOOK A FREE DEMO TODAY`.
* **Audio Cue**: Final drum hit and decaying bass reverb.

---

## 5. Exporting the Commercial from EffectCraft

1. Select your composition `GasFlow_Launch_Ad_Main`.
2. Go to **Composition ▸ Add to Render Queue** (`Cmd + Shift + /`).
3. Click on **Output Module**:
   - **Format:** `H.264 (MP4)` or `QuickTime (ProRes 422)`
   - **Quality:** `High Quality`
   - **Frame Rate:** `60 fps`
4. Set your output filename (e.g. `GasFlow_SaaS_Ad_Final.mp4`) and click **Render**.
