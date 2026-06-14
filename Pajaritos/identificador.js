const select = document.getElementById('bird-select');
const container = document.getElementById('svg-container');
const info = document.getElementById('info');

function loadBird(filename) {
    fetch(filename)
        .then(response => response.text())
        .then(svgText => {
            container.innerHTML = svgText;
            const svg = container.querySelector('svg');
            // Adjust SVG for better viewing
            svg.style.width = '100%';
            svg.style.height = 'auto';

            const paths = svg.querySelectorAll('path');
            paths.forEach(path => {
                path.addEventListener('click', (e) => {
                    const id = path.id || 'Sin ID';
                    let color = path.style.fill;
                    if (!color && path.getAttribute('fill')) color = path.getAttribute('fill');
                    
                    info.innerHTML = `Seleccionado -> <strong>ID:</strong> ${id} | <strong>Color:</strong> ${color}`;
                    
                    // Highlight clicked path temporarily
                    const oldFill = path.style.fill;
                    path.style.fill = 'lime';
                    setTimeout(() => { path.style.fill = oldFill; }, 1000);
                    
                    e.stopPropagation();
                });
            });
        })
        .catch(err => {
            info.innerHTML = `Error cargando ${filename}`;
            console.error(err);
        });
}

select.addEventListener('change', (e) => {
    loadBird(e.target.value);
});

// Load default
loadBird(select.value);
