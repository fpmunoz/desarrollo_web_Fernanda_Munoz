let botonInicio = document.getElementById("volverHome");
let botonLista = document.getElementById("volverLista");

botonInicio.addEventListener("click", () => {
    window.location.href = "portadaT1.html"
});

botonLista.addEventListener("click", () => {
    window.location.href = "listaAdop.html"
})

for (let i=1; i <= 5; i++){
    const picI = document.getElementById(`pic${i}`);
    let dialogI = document.getElementById(`popPic${i}`);
    let botonI = document.getElementById(`cerrar${i}`);

    if (picI){
        picI.addEventListener("click", () => {
            dialogI.showModal();
        })
        botonI.addEventListener("click", () => {
            dialogI.close();
        })
    }
}