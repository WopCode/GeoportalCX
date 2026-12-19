/* Mapa de Bolivia (Leaflet): un marcador por lugar, con las imagenes de ese lugar. */
(function () {
    const el = document.getElementById('mapid');
    if (!el) return;

    const lugares = JSON.parse(el.dataset.lugares || '[]');
    const map = L.map(el).setView([-16.13, -64.534], 6);

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 15,
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
    }).addTo(map);

    const icon = L.icon({
        iconUrl: el.dataset.icon,
        iconSize: [60, 60],
        iconAnchor: [30, 60],
        popupAnchor: [0, -55]
    });

    function crearPopup(lugar) {
        const caja = document.createElement('div');
        const titulo = document.createElement('strong');
        titulo.textContent = lugar.etiqueta;
        caja.appendChild(titulo);

        if (!lugar.imagenes.length) {
            const vacio = document.createElement('p');
            vacio.className = 'mb-0 text-muted';
            vacio.textContent = 'Aún no hay imágenes en este lugar.';
            caja.appendChild(vacio);
            return caja;
        }
        lugar.imagenes.forEach(function (img) {
            const enlace = document.createElement('a');
            enlace.href = img.url;
            enlace.title = img.titulo;
            const miniatura = document.createElement('img');
            miniatura.src = img.src;
            miniatura.alt = img.titulo;
            miniatura.style.cssText = 'width:90px;height:70px;object-fit:cover;margin:4px 4px 0 0;border-radius:4px';
            enlace.appendChild(miniatura);
            caja.appendChild(enlace);
        });
        return caja;
    }

    const marcadores = {};
    lugares.forEach(function (lugar) {
        marcadores[lugar.id] = L.marker([lugar.lat, lugar.lng], { icon: icon, title: lugar.etiqueta })
            .addTo(map)
            .bindPopup(crearPopup(lugar));
    });

    const selector = document.getElementById('select-location');
    if (selector) {
        selector.addEventListener('change', function (e) {
            const lugar = lugares.find(function (l) { return String(l.id) === e.target.value; });
            if (!lugar) return;
            map.flyTo([lugar.lat, lugar.lng], 11);
            marcadores[lugar.id].openPopup();
        });
    }

    // Doble clic: marcador temporal (no se guarda)
    map.doubleClickZoom.disable();
    map.on('dblclick', function (e) {
        L.marker(e.latlng, { icon: icon }).addTo(map);
    });
})();
