(function () {
  var el = document.getElementById('distindex');
  if (!el || typeof L === 'undefined') return;
  var map = L.map(el, { scrollWheelZoom: false, zoomSnap: 0.25 }).setView([22.68, 114.1], 9);
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map);
  var byslug = {};
  (window.DISTRICTS || []).forEach(function (d) { byslug[d.slug] = d; });
  var colors = ['#c1272d', '#e68a00', '#2f9e44', '#1971c2', '#9c36b5', '#0c8599', '#e8590c', '#5c940d', '#d6336c', '#495057', '#868e96'];
  var i = 0;
  fetch(el.dataset.geo).then(function (r) { return r.json(); }).then(function (g) {
    var all = L.geoJSON(g, {
      style: function () { var c = colors[i++ % colors.length]; return { color: c, weight: 2, fillColor: c, fillOpacity: 0.18 }; },
      onEachFeature: function (f, layer) {
        var d = byslug[f.properties.slug];
        if (d) {
          layer.bindTooltip(d.title + ' ' + d.zh, { sticky: true });
          layer.on('click', function () { window.location = d.url; });
        } else {
          layer.bindTooltip(f.properties.slug);
        }
      }
    }).addTo(map);
    var main = L.featureGroup();
    all.eachLayer(function (l) { if (l.feature.properties.slug !== 'shenshan') main.addLayer(l); });
    map.fitBounds(main.getBounds(), { padding: [4, 4] });
  });
  (window.DISTRICTS || []).forEach(function (d) {
    L.circleMarker([d.lat, d.lon], { radius: 5, color: '#222', weight: 1, fillColor: '#fff', fillOpacity: 1 })
      .addTo(map).bindTooltip(d.title + ' ' + d.zh).on('click', function () { window.location = d.url; });
  });
})();
