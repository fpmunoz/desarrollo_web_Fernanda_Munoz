document.addEventListener("DOMContentLoaded", () => {
    const tabla = document.querySelector('.tabla tbody');
    
    tabla.addEventListener('click', (event) => {
        const fila = event.target.closest('tr');
        if (fila && fila.classList.contains('fila-clickeable')) {
            const avisoId = fila.getAttribute('data-aviso-id');
            window.location.href = `/detalleAdop/${avisoId}`;
        }
    });
});
    