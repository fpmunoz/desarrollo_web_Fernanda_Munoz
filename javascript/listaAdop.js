for (let i=1; i <= 5; i++){
    const filaI = document.getElementById(`fila${i}`);

    if (filaI){
        filaI.addEventListener("click", () => {
            window.location.href="filaLista.html"
        })
    }
}
    