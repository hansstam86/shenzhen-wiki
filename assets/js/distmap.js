(function () {
  var el = document.getElementById('distmap');
  if (!el || typeof L === 'undefined') return;
  var lat = parseFloat(el.dataset.lat), lon = parseFloat(el.dataset.lon);
  var isDistrict = el.dataset.level === 'district';
  var focus = isDistrict ? el.dataset.slug : el.dataset.parent;
  var map = L.map(el, { scrollWheelZoom: false }).setView([lat, lon], parseInt(el.dataset.zoom, 10) || 11);
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map);
  if (focus && el.dataset.geo) {
    fetch(el.dataset.geo).then(function (r) { return r.json(); }).then(function (g) {
      var layer = L.geoJSON(g, {
        filter: function (f) { return f.properties.slug === focus; },
        style: { color: '#c1272d', weight: 2, fillOpacity: 0.08 }
      }).addTo(map);
      if (isDistrict) map.fitBounds(layer.getBounds(), { padding: [8, 8] });
    }).catch(function () {});
  }
  L.marker([lat, lon]).addTo(map).bindPopup(el.dataset.name);
})();
