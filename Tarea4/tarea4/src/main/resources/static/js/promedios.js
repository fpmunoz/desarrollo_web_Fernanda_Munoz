function abrirModal(id) {
    const modalContainer = document.getElementById('modal-container');
    const avisoIdSpan = document.getElementById('modal-aviso-id');
    const hiddenIdInput = document.getElementById('aviso-id-actual');
    
    avisoIdSpan.textContent = id; 
    hiddenIdInput.value = id; 

    modalContainer.style.display = 'flex';

    document.getElementById('modal-input-nota').value = "";
}

function cerrarModal() {
    document.getElementById('modal-container').style.display = 'none';
}


function agregarNotaModal() {
    const id = document.getElementById('aviso-id-actual').value;
    if (!id) return;

    const input = document.getElementById('modal-input-nota');
    const nota = parseFloat(input.value);
    
    if (isNaN(nota) || nota < 1 || nota > 7) {
        alert("La nota debe ser un número entre 1 y 7.");
        return;
    }

    fetch(`/avisosAdop/${id}/notas`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ nota: nota })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Error al enviar la nota.");
        }
        return response.json();
    })
    .then(data => {
        const promedioSpan = document.getElementById(`promedio-${id}`); 
        if (promedioSpan) {
            if (data.promedio === 0) {
                 promedioSpan.textContent = "-";
            } else {
                 promedioSpan.textContent = data.promedio.toFixed(1); 
            }
        }

        cerrarModal(); 
        input.value = "";
        alert("Gracias por Evaluar");
    })
    .catch(error => {
        console.error("Error al enviar la nota:", error);
        alert("Hubo un problema al enviar la nota.");
    });
}