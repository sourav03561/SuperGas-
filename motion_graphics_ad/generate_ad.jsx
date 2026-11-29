(function () {
  var log = new File("/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/generate_log.txt");
  log.open("w");
  log.writeln("=== Starting Full Ad Generation ===");

  try {
    // 1. Reset / New Project
    app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES);
    log.writeln("Created fresh project");

    // 2. Create Master Composition: 1920x1080, 32.0s, 60fps
    var comp = app.project.items.addComp("GasFlow_Ad_Master", 1920, 1080, 1.0, 32.0, 60.0);
    comp.workAreaStart = 0;
    comp.workAreaDuration = 32.0;
    log.writeln("Created comp: " + comp.name + ", duration: " + comp.duration);

    // 3. Add Background Solid
    var bg = comp.layers.addSolid([0.043, 0.059, 0.098], "Dark_Slate_BG", 1920, 1080, 1.0, 32.0);
    bg.startTime = 0;
    bg.inPoint = 0;
    bg.outPoint = 32.0;

    var scenes = [
      {
        file: "01_chaos_hook.jpg",
        start: 0.0,
        end: 3.5,
        scaleStart: 140,
        scaleEnd: 146,
        pos: [960, 540],
        h1: "CHAOS IN YOUR CYLINDER OPERATIONS?",
        h1Pos: [960, 880],
        sub: "Lost Cylinders • Manual Ledger Errors • Stolen Security Deposits",
        subPos: [960, 950]
      },
      {
        file: "02_smart_cylinders_podium.jpg",
        start: 3.5,
        end: 7.0,
        scaleStart: 140,
        scaleEnd: 146,
        pos: [960, 540],
        h1: "INTRODUCING SMART CYLINDER TELEMETRY",
        h1Pos: [960, 880],
        sub: "Live Weight Telemetry • Geo-fenced Security • Real-time Level Sensing",
        subPos: [960, 950]
      },
      {
        file: "03_dashboard_kpis.png",
        start: 7.0,
        end: 10.5,
        scaleStart: 120,
        scaleEnd: 125,
        pos: [960, 580],
        h1: "REAL-TIME OPERATIONS COMMAND CENTER",
        h1Pos: [960, 120],
        sub: "Active Orders • Revenue Velocity • Live Fleet Dispatch Tracking",
        subPos: [960, 180]
      },
      {
        file: "04_stock_bars_and_dues.png",
        start: 10.5,
        end: 14.0,
        scaleStart: 120,
        scaleEnd: 125,
        pos: [960, 580],
        h1: "AUTOMATED CYLINDER RECONCILIATION",
        h1Pos: [960, 120],
        sub: "Track Filled, Empty & Customer-Held Dues With Zero Leakage",
        subPos: [960, 180]
      },
      {
        file: "05_future_orders_cart.png",
        start: 14.0,
        end: 17.5,
        scaleStart: 110,
        scaleEnd: 115,
        pos: [960, 580],
        h1: "PREDICTIVE RECURRING REFILLS",
        h1Pos: [960, 120],
        sub: "Automated Re-order Schedules Before Customers Ever Run Empty",
        subPos: [960, 180]
      },
      {
        file: "06_orders_one_click_convert.png",
        start: 17.5,
        end: 21.0,
        scaleStart: 110,
        scaleEnd: 115,
        pos: [960, 580],
        h1: "ONE-CLICK DISPATCH FULFILLMENT",
        h1Pos: [960, 120],
        sub: "Convert Booked Orders Directly Into Tax Invoices in Under 2 Seconds",
        subPos: [960, 180]
      },
      {
        file: "07_gst_excel_export.png",
        start: 21.0,
        end: 24.5,
        scaleStart: 115,
        scaleEnd: 120,
        pos: [960, 580],
        h1: "AUDIT-READY GST & TAX ACCOUNTING",
        h1Pos: [960, 120],
        sub: "Automated Ledger Balancing & Instant One-Click Excel / Tally Export",
        subPos: [960, 180]
      },
      {
        file: "08_analytics_and_donuts.png",
        start: 24.5,
        end: 28.0,
        scaleStart: 110,
        scaleEnd: 115,
        pos: [960, 580],
        h1: "DEEP FLEET & REVENUE ANALYTICS",
        h1Pos: [960, 120],
        sub: "Commercial vs Domestic Profit Margins & Proactive Retention Alerts",
        subPos: [960, 180]
      },
      {
        file: "09_cta_finale.jpg",
        start: 28.0,
        end: 32.0,
        scaleStart: 140,
        scaleEnd: 146,
        pos: [960, 540],
        h1: "SUPERGAS GASFLOW",
        h1Pos: [960, 480],
        sub: "Scale Your Cylinder Distribution Today • www.supergas.com",
        subPos: [960, 570]
      }
    ];

    var assetsDir = "/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/assets/";

    for (var i = 0; i < scenes.length; i++) {
      var sc = scenes[i];
      var f = new File(assetsDir + sc.file);
      if (!f.exists) {
        log.writeln("Asset missing: " + sc.file);
        continue;
      }

      var item = app.project.importFile(f);
      var dur = sc.end - sc.start;
      var lyr = comp.layers.add(item, dur);
      lyr.startTime = sc.start;
      lyr.inPoint = sc.start;
      lyr.outPoint = sc.end;

      lyr.transform.position.setValue(sc.pos);
      
      // Zoom animation
      lyr.transform.scale.setValueAtTime(sc.start, [sc.scaleStart, sc.scaleStart]);
      lyr.transform.scale.setValueAtTime(sc.end, [sc.scaleEnd, sc.scaleEnd]);

      // Smooth opacity crossfades
      lyr.transform.opacity.setValueAtTime(sc.start, 0);
      lyr.transform.opacity.setValueAtTime(sc.start + 0.3, 100);
      lyr.transform.opacity.setValueAtTime(sc.end - 0.3, 100);
      lyr.transform.opacity.setValueAtTime(sc.end, 0);

      // Kinetic Typography Overlays
      if (sc.h1) {
        var t1 = comp.layers.addText(sc.h1);
        t1.startTime = sc.start;
        t1.inPoint = sc.start;
        t1.outPoint = sc.end;
        t1.transform.position.setValue(sc.h1Pos);
        t1.transform.opacity.setValueAtTime(sc.start, 0);
        t1.transform.opacity.setValueAtTime(sc.start + 0.35, 100);
        t1.transform.opacity.setValueAtTime(sc.end - 0.25, 100);
        t1.transform.opacity.setValueAtTime(sc.end, 0);
      }

      if (sc.sub) {
        var t2 = comp.layers.addText(sc.sub);
        t2.startTime = sc.start;
        t2.inPoint = sc.start;
        t2.outPoint = sc.end;
        t2.transform.position.setValue(sc.subPos);
        t2.transform.opacity.setValueAtTime(sc.start, 0);
        t2.transform.opacity.setValueAtTime(sc.start + 0.45, 100);
        t2.transform.opacity.setValueAtTime(sc.end - 0.25, 100);
        t2.transform.opacity.setValueAtTime(sc.end, 0);
      }

      log.writeln("Added Scene " + (i + 1) + ": " + sc.file + " (" + sc.start + "s - " + sc.end + "s)");
    }

    // 4. Save Project File
    var saveProj = new File("/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/gasflow_ad.ecproj");
    app.project.save(saveProj);
    log.writeln("Saved project to gasflow_ad.ecproj");

    // 5. Add to Render Queue & Export
    var rq = app.project.renderQueue.items.add(comp);
    var om = rq.outputModule(1);
    var outFile = new File("/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/GasFlow_SaaS_Ad_Final.mp4");
    om.file = outFile;

    log.writeln("Triggering Render Queue...");
    app.project.renderQueue.render();
    log.writeln("=== Render Queue Render Call Complete! ===");

  } catch (err) {
    log.writeln("FATAL ERROR: " + err.toString());
  }

  log.close();
})();
