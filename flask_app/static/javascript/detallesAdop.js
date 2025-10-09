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