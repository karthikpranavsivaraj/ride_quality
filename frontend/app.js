const map = L.map('map').setView([11.0168, 76.9558], 11);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
  maxZoom: 19,
  attribution: '&copy; OpenStreetMap contributors'
}).addTo(map);

const colors = { good: 'green', average: 'orange', poor: 'red' };
let routeLayers = [];

function clearRoutes() {
  routeLayers.forEach(l => map.removeLayer(l));
  routeLayers = [];
}

async function getRoutes() {
  const status = document.getElementById('status');
  status.textContent = 'Loading...';
  clearRoutes();

  const startLat = parseFloat(document.getElementById('start-lat').value);
  const startLon = parseFloat(document.getElementById('start-lon').value);
  const endLat = parseFloat(document.getElementById('end-lat').value);
  const endLon = parseFloat(document.getElementById('end-lon').value);

  try {
    const resp = await fetch('http://localhost:8000/routes', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ start: { lat: startLat, lon: startLon }, end: { lat: endLat, lon: endLon } })
    });
    if (!resp.ok) {
      const t = await resp.text();
      throw new Error(t);
    }
    const data = await resp.json();

    // Fit map to all routes
    let allLatLngs = [];
    (data.routes || []).forEach(r => {
      const latlngs = r.geometry.map(([lon, lat]) => [lat, lon]);
      allLatLngs = allLatLngs.concat(latlngs);
      const cls = r.summary.classification;
      const layer = L.polyline(latlngs, { color: colors[cls] || 'blue', weight: 5 }).addTo(map);
      layer.bindPopup(`Avg score: ${r.summary.average_score} (${cls})`);
      routeLayers.push(layer);
    });
    if (allLatLngs.length) {
      map.fitBounds(allLatLngs);
    }
    status.textContent = 'Done';
  } catch (e) {
    console.error(e);
    status.textContent = 'Error: ' + e;
  }
}

document.getElementById('route-btn').addEventListener('click', getRoutes);