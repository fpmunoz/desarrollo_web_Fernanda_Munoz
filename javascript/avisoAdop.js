//Validaciones
const validarAviso = () =>{
    //SELECT
    const validarSelect = (seleccion) => {
        if(!seleccion) return false;
        return true;
    }

    //DONDE
    const validarSector = (sector) => {
        let lengthValid = sector.trim().length <= 100;
        return lengthValid;
    }

    //CONTACTO
    const validarName = (names) => {
        if (!names) return false;
        let lengthValid = names.trim().length >= 3 && names.trim().length <= 200;
        return lengthValid;
    }
    const validarMail = (mail) => {
        if (!mail) return false;
        let lengthValid = mail.trim().length <= 200;
        let fMail = /^[\w.]+@[a-zA-Z_]+?\.[a-zA-Z]{2,3}$/;
        let formatValid = fMail.test(mail);
        return lengthValid && formatValid;
    }
    const validarCelular = (celu) => {
        if (!celu) return false;
        let lengthValid = celu.length >= 8;
        let fCelular = /^\+\d{3}\.\d{8}$/;
        let formatValid = fCelular.test(celu);
        return lengthValid && formatValid;
    };

    //MASCOTA
    const validarCantidad = (cantidad) => {
        if (!cantidad) return false;
        let num = Number(cantidad);
        if (!Number.isInteger(num));
        if (num<1) return false;
        return true;
    }
    const validarEdad = (edad) => {
        if (!edad) return false;
        let num = Number(edad);
        if (!Number.isInteger(num));
        if (num<1) return false;
        return true;
    }
    


    //DONDE
    let regionSelect = document.getElementById("region");
    let comunaSelect = document.getElementById("comuna");
    let sectorInput = document.getElementById("sector");

    //CONTACTO
    let nameInput = document.getElementById("names");
    let emailInput = document.getElementById("email");
    let celuInput = document.getElementById("cell");

    //MASCOTA
    let tipoSelect = document.getElementById("tipo");
    let cantidadInput = document.getElementById("cantidad");
    let edadInput = document.getElementById("edad");
    let medidaSelect = document.getElementById("medida");
    let fechaInput = document.getElementById("entrega");
    let fotosInput = document.getElementById("foto");


    let isValid = false;
    let msg = ""

    //DONDE
    if (!validarSelect(regionSelect.value)){
        msg += "Seleccionar una Región\n";
        regionSelect.style.borderColor = "red";
        regionSelect.style.background = "#FFDDDB";
    } else{
        regionSelect.style.borderColor = "";
        regionSelect.style.background = "";
    }
    if (!validarSelect(comunaSelect.value)){
        msg += "Seleccionar una Comuna\n";
        comunaSelect.style.borderColor = "red";
        comunaSelect.style.background = "#FFDDDB";
    } else{
        comunaSelect.style.borderColor = "";
        comunaSelect.style.background = "";
    }
    if (!validarSector(sectorInput.value)){
        msg += "Mucho texto en Sector, máximo 100 caracteres\n";
        sectorInput.style.borderColor = "red";
        sectorInput.style.background = "#FFDDDB";
    } else{
        sectorInput.style.borderColor = "";
        sectorInput.style.background = "";
    }


    //CONTACTO
    if (!validarName(nameInput.value)){
        msg += "Nombre Incorrecto\n";
        nameInput.style.borderColor = "red";
        nameInput.style.background = "#FFDDDB";
    } else{
        nameInput.style.borderColor = "";
        nameInput.style.background = "";
    }
    if (!validarMail(emailInput.value)){
        msg += "Correo Electrónico Incorrecto\n";
        emailInput.style.borderColor = "red";
        emailInput.style.background = "#FFDDDB";
    } else{
        emailInput.style.borderColor = "";
        emailInput.style.background = "";
    }
    if (!validarCelular(celuInput.value)){
        msg += "Número de Celular Incorrecto\n";
        celuInput.style.borderColor = "red";
        celuInput.style.background = "#FFDDDB";
    } else{
        celuInput.style.borderColor = "";
        celuInput.style.background = "";
    }


    //MASCOTA
    if (!validarSelect(tipoSelect.value)){
        msg += "Seleccione Tipo de Animal\n";
        tipoSelect.style.borderColor = "red";
        tipoSelect.style.background = "#FFDDDB";
    } else{
        tipoSelect.style.borderColor = "";
        tipoSelect.style.background = "";
    }
    if (!validarCantidad(cantidadInput.value)){
        msg += "Cantidad Erronea\n";
        cantidadInput.style.borderColor = "red";
        cantidadInput.style.background = "#FFDDDB";
    } else{
        cantidadInput.style.borderColor = "";
        cantidadInput.style.background = "";
    }
    if (!validarEdad(edadInput.value)){
        msg += "Edad Erronea\n";
        edadInput.style.borderColor = "red";
        edadInput.style.background = "#FFDDDB";
    } else{
        edadInput.style.borderColor = "";
        edadInput.style.background = "";
    }
    if (!validarSelect(medidaSelect.value)){
        msg += "Seleccione Unidad de Medida\n";
        medidaSelect.style.borderColor = "red";
        medidaSelect.style.background = "#FFDDDB";
    } else{
        medidaSelect.style.borderColor = "";
        medidaSelect.style.background = "";
    }
    if (fotosInput) {
        let files = fotosInput.files;
        if (files.length < 1 || files.length > 5) {
            msg += "Debes subir entre 1 y 5 archivos\n";
            fotosInput.style.borderColor = "red";
            fotosInput.style.background = "#FFDDDB";
        } else {
            fotosInput.style.borderColor = "";
            fotosInput.style.background = "";
        }
    }
    

    if (msg === ""){
        isValid = true;
    } else {
        isValid = false;
        alert(msg);
    }
    
    let errorId = document.getElementById("errorr");
    errorId.hidden = isValid;

    return isValid;
};


const checkboxes = document.querySelectorAll('.checkbox input[type="checkbox"]');
const maxChecks = 5;
checkboxes.forEach(checkbox => {
    checkbox.addEventListener('change', () => {
        const checked = document.querySelectorAll('.checkbox input[type="checkbox"]:checked');
        if (checked.length > maxChecks) {
            checkbox.checked = false;
            alert("Solo puedes seleccionar hasta " + maxChecks + " opciones");
            return;
        }
        let textInputs = [];
        if (checkbox.value !== "otro") {
            const input = checkbox.parentElement.nextElementSibling;
            if (input && input.type === "text") {
                textInputs.push(input);
            }
        } 
        else {
            let next = checkbox.parentElement.nextElementSibling;
            while (next && next.type === "text") {
                textInputs.push(next);
                next = next.nextElementSibling;
            }
        }
        textInputs.forEach(input => {
            if (checkbox.checked) {
                input.style.display = "inline-block";
                input.setAttribute('minlength', '4');
                input.setAttribute('maxlength', '50');
                input.setAttribute('pattern', '.{4,50}');
                input.setAttribute('title', 'Debe tener entre 4 y 50 caracteres');
            } else {
                input.style.display = "none";
                input.value = "";
            }
        });
    });
});


let formulario = document.getElementById("formulario");
let botonEnvio = document.getElementById("envio");
let dialogOpen = document.getElementById("popupAviso");
let botonCancelar = document.getElementById("cancelar");
let botonConfirmar = document.getElementById("confirmar");
let dialogEnd = document.getElementById("formEnviado");
let botonVolverA = document.getElementById("volverA");

formulario.addEventListener("submit", (e) => {
    e.preventDefault();
});

botonEnvio.addEventListener("click", () => {
    if (validarAviso()){
        dialogOpen.showModal();
    }
});

botonCancelar.addEventListener("click",  () => {
    dialogOpen.close();
});

botonConfirmar.addEventListener("click", () => {
    dialogOpen.close();
    dialogEnd.showModal();
});

botonVolverA.addEventListener("click", () => {
    window.location.href = "portadaT1.html";
});



document.addEventListener("DOMContentLoaded", () => {
    let fechaInput = document.getElementById("entrega");

    const ahora = new Date();
    ahora.setHours(ahora.getHours() + 3);

    const anno = ahora.getFullYear();
    const mes = String(ahora.getMonth() + 1).padStart(2, '0');
    const dia = String(ahora.getDate()).padStart(2, '0');
    const hora = String(ahora.getHours()).padStart(2, '0');
    const minutos = String(ahora.getMinutes()).padStart(2, '0');

    fechaInput.value = `${anno}-${mes}-${dia}T${hora}:${minutos}`;
    fechaInput.value = fechaMinima;
    fechaInput.min = fechaMinima;
    fechaInput.addEventListener("input", () => {
        if (fechaInput.value < fechaMinima) {
            fechaInput.value = fechaMinima;
        }
    });
    fechaInput.addEventListener("change", () => {
        if (fechaInput.value < fechaMinima) {
            fechaInput.value = fechaMinima;
        }
    });
});