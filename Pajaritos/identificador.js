const select = document.getElementById('bird-select');
const container = document.getElementById('svg-container');
const info = document.getElementById('info');

function loadBird(filename) {
    fetch(filename)
        .then(response => response.text())
        .then(svgText => {
            const parser = new DOMParser();
            const doc = parser.parseFromString(svgText, "image/svg+xml");
            const svg = doc.documentElement;
            container.replaceChildren(svg);
            
            // Adjust SVG for better viewing
            svg.style.width = '100%';
            svg.style.height = 'auto';

            const paths = svg.querySelectorAll('path');
            paths.forEach(path => {
                path.addEventListener('click', (e) => {
                    const id = path.id || 'Sin ID';
                    let color = path.style.fill;
                    if (!color && path.getAttribute('fill')) color = path.getAttribute('fill');
                    
                    info.textContent = `Seleccionado -> ID: ${id} | Color: ${color}`;
                    
                    // Highlight clicked path temporarily
                    const oldFill = path.style.fill;
                    path.style.fill = 'lime';
                    setTimeout(() => { path.style.fill = oldFill; }, 1000);
                    
                    e.stopPropagation();
                });
            });
        })
        .catch(err => {
            info.textContent = `Error cargando ${filename}`;
            console.error(err);
        });
}

select.addEventListener('change', (e) => {
    loadBird(e.target.value);
});

// Load default
loadBird(select.value);
