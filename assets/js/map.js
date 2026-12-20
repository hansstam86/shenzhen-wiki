(function () {
  var data = window.PLACES || [];
  var COLORS = {market:'#e10b2d',tower:'#7a0016',mall:'#e68a00',street:'#0b7285',park:'#37b24d',landmark:'#d9480f',museum:'#862e9c',metro:'#1c4fd8',hotel:'#6f42c1',hostel:'#9b59b6',food:'#2f9e44',lost:'#555',village:'#b5179e',other:'#888'};
  var map = L.map('bigmap', {scrollWheelZoom: true}).setView([22.5465, 114.0835], 16);
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map);
  var group = L.layerGroup().addTo(map);
  var types = {};
  data.forEach(function (p) { if (p.lat) types[p.type] = (types[p.type] || 0) + 1; });
  var active = null;
  var hash = location.hash.match(/type=([a-z,]+)/);
  if (hash) active = hash[1].split(',');
  function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function draw() {
    group.clearLayers();
    var pts = [];
    data.forEach(function (p) {
      if (!p.lat) return;
      if (active && active.indexOf(p.type) < 0) return;
      var c = COLORS[p.type] || COLORS.other;
      var icon = L.divIcon({className: '', html: '<div class="dot ' + (p.coords === 'approx' ? 'approx' : '') + '" style="background:' + c + '"></div>', iconSize: [16, 16], iconAnchor: [8, 8]});
      var m = L.marker([p.lat, p.lon], {icon: icon, title: p.name_en});
      m.bindPopup((p.thumb ? '<a href="' + p.url + '"><img class="pop" loading="lazy" alt="" src="' + p.thumb + '"></a><br>' : '') + '<b><a href="' + p.url + '">' + esc(p.name_en) + '</a></b><br>' + esc(p.name_zh) + '<br><small>' + esc(p.type) + ' · ' + esc(p.status) + (p.coords === 'approx' ? ' · approximate position' : '') + '</small>');
      m.addTo(group);
      pts.push([p.lat, p.lon]);
    });
    if (pts.length > 1) map.fitBounds(pts, {padding: [20, 20], maxZoom: 17});
  }
  var chips = document.getElementById('chips');
  function renderChips() {
    chips.innerHTML = '';
    var all = document.createElement('button');
    all.className = 'chip' + (!active ? ' on' : ''); all.textContent = 'all (' + data.filter(function(p){return p.lat;}).length + ')';
    all.onclick = function () { active = null; history.replaceState(null, '', '#'); renderChips(); draw(); };
    chips.appendChild(all);
    Object.keys(types).sort().forEach(function (t) {
      var b = document.createElement('button');
      b.className = 'chip' + (active && active.indexOf(t) >= 0 ? ' on' : '');
      b.textContent = t + ' (' + types[t] + ')';
      b.onclick = function () {
        if (!active) active = [t]; else if (active.indexOf(t) >= 0) { active = active.filter(function (x) { return x !== t; }); if (!active.length) active = null; } else active.push(t);
        history.replaceState(null, '', active ? '#type=' + active.join(',') : '#');
        renderChips(); draw();
      };
      chips.appendChild(b);
    });
  }
  // 2016 blocks layer (bunnie's market map matched to buildings; guesses)
  var blocks = window.BLOCKS || [];
  var BC = {high:'#2f9e44', medium:'#e68a00', low:'#e03131'};
  var bgroup = L.layerGroup();
  blocks.forEach(function (b) {
    var icon = L.divIcon({className: '', html: '<div class="blk" style="background:' + BC[b.conf] + (b.area ? ';border-style:dashed' : '') + '">' + esc(b.code) + '</div>', iconSize: [30, 20], iconAnchor: [15, 10]});
    var m = L.marker([b.lat, b.lon], {icon: icon, title: 'bunnie ' + b.code});
    m.bindPopup('<b>bunnie 2016 block ' + esc(b.code) + '</b> <small>(' + esc(b.conf) + ' confidence, best guess' + (b.area ? ', position read off his map' : '') + ')</small><br>2016: ' + esc(b.what) + '<br>Today: ' + (b.url ? '<a href="' + b.url + '">' + esc(b.now) + '</a>' : esc(b.now)) + (b.zh ? ' ' + esc(b.zh) : '') + '<br><small><a href="' + (window.BLOCKS_URL || '') + '">block table</a></small>');
    m.addTo(bgroup);
  });
  var bl = document.getElementById('blocks-toggle');
  if (bl) {
    if (/blocks=1/.test(location.hash)) { bl.checked = true; bgroup.addTo(map); }
    bl.onchange = function () { if (bl.checked) bgroup.addTo(map); else map.removeLayer(bgroup); };
  }
  renderChips(); draw();
})();
