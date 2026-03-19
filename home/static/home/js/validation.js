function validarFormulario() {
    var titulo = document.getElementById('id_titulo') || document.getElementById('titulo');
    var ano = document.getElementById('id_ano') || document.getElementById('ano');
    var paginas = document.getElementById('id_paginas') || document.getElementById('paginas');
    if (titulo && titulo.value.trim() === '') {
        alert('O campo título é obrigatório!');
        titulo.focus();
        return false;
    }
    if (ano) {
        var a = parseInt(ano.value, 10);
        if (isNaN(a)) {
            alert('O campo ano deve ser um número!');
            ano.focus();
            return false;
        }
    }
    if (paginas) {
        var p = parseInt(paginas.value, 10);
        if (isNaN(p) || p <= 0) {
            alert('Número de páginas deve ser maior que 0!');
            paginas.focus();
            return false;
        }
    }
    return true;
}
