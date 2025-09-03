for (let i=1; i <= 5; i++){
    const filaI = document.getElementById(`fila${i}`);

    if (filaI){
        filaI.addEventListener("click", () => {
            if (i===2){
                window.location.href="filaLista.html"
            } else {
                window.location.href="error.html"
            }
        })
    }
}
    