document.addEventListener("DOMContentLoaded", () => {
    const volverLista = document.getElementById("volverLista");
    const volverHome = document.getElementById("volverHome");

    const miniaturas = document.querySelectorAll('.foto-miniatura');
    const botonesCerrar = document.querySelectorAll('.cerrar-popup');

    if (volverLista) {
        volverLista.addEventListener('click', () => {
            window.location.href = "/listaAdop";
        });
    }

    if (volverHome) {
        volverHome.addEventListener('click', () => {
            window.location.href = "/";
        });
    }

    miniaturas.forEach(miniatura => {
        miniatura.addEventListener('click', () => {
            const index = miniatura.getAttribute('data-foto-index');
            const popup = document.getElementById(`popPic${parseInt(index) + 1}`);
            if (popup) {
                popup.showModal();
            }
        });
    });

    botonesCerrar.forEach(boton => {
        boton.addEventListener('click', () => {
            const popupId = boton.getAttribute('data-popup');
            const popup = document.getElementById(popupId);
            if (popup) {
                popup.close();
            }
        });
    });
});


//----------------------------------------------------
document.addEventListener("DOMContentLoaded", () => {
    const avisoId = document.getElementById("avisoId").value;
    const nombreInput = document.getElementById("nombre");
    const commentInput = document.getElementById("comment");
    const botonComentar = document.getElementById("comentar");
    const listaComentarios = document.getElementById("listaComentarios");

    cargarComentarios();

    botonComentar.addEventListener("click", async () => {
        const nombre = nombreInput.value.trim();
        const texto = commentInput.value.trim();

        if (!nombre || !texto) {
        alert("Por favor completa ambos campos.");
        return;
        }

        try {
            const resp = await fetch("/api/comentarios", {method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ nombre, texto, aviso_id: avisoId }),
            });
            if (!resp.ok) {
                throw new Error("Error al agregar comentario");
            }
            const nuevoComentario = await resp.json();
            agregarComentarioHTML(nuevoComentario);

            nombreInput.value = "";
            commentInput.value = "";
        } catch (error) {
            console.error(error);
            alert("Ocurrió un error al enviar el comentario.");
        }
    });

    async function cargarComentarios() {
        try {
        const resp = await fetch(`/api/comentarios/${avisoId}`);
        const comentarios = await resp.json();
        listaComentarios.innerHTML = "";

        if (comentarios.length === 0) {
            listaComentarios.innerHTML = "<p>No hay comentarios aún.</p>";
            return;
        }

        comentarios.forEach(c => agregarComentarioHTML(c));
        } catch (err) {
        listaComentarios.innerHTML = "<p>Error al cargar comentarios.</p>";
        }
    }

    function agregarComentarioHTML(c) {
        const div = document.createElement("div");
        div.classList.add("comentario");
        div.innerHTML = `
        <p><strong>${c.nombre}</strong> <small>${c.fecha}</small></p>
        <p>${c.texto}</p>
        <hr>
        `;
        listaComentarios.prepend(div);
    }
});


