(function () {
  var comp = null;
  for (var j = 1; j <= app.project.numItems; j++) {
    var it = app.project.item(j);
    if (it instanceof CompItem) {
      comp = it;
      break;
    }
  }
  if (!comp) {
    alert("No comp found");
    return;
  }

  comp.workAreaStart = 0;
  comp.workAreaDuration = comp.duration;

  var rq = app.project.renderQueue.items.add(comp);
  var om = rq.outputModule(1);
  om.file = new File("/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/GasFlow_SaaS_Ad_Final.mp4");
  
  app.project.renderQueue.render();
})();
