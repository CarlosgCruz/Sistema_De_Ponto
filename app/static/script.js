async function registrarPonto() {
    const codigo = document.getElementById('codigoInput').value;
    const msgDiv = document.getElementById('mensagem');

    if (!codigo) {
        exibirMensagem("Por favor, digite o código!", "error");
        return;
    }

    try {
        const response = await fetch('http://127.0.0.1:8000/bater-ponto-inteligente/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ codigo_acesso: codigo, tipo_ponto: "AUTOMATICO" })
        });

        const data = await response.json();

        if (response.ok) {
            exibirMensagem(`✅ ${data.funcionario}: ${data.tipo} às ${data.horario}`, "success");
            document.getElementById('codigoInput').value = ''; // Limpa o campo
        } else {
            exibirMensagem(`❌ Erro: ${data.detail}`, "error");
        }
    } catch (error) {
        exibirMensagem("⚠️ Erro ao conectar com o servidor.", "error");
    }
}

function exibirMensagem(texto, classe) {
    const msgDiv = document.getElementById('mensagem');
    msgDiv.innerText = texto;
    msgDiv.className = classe;
    
    // Esconde a mensagem após 5 segundos
    setTimeout(() => { msgDiv.className = 'hidden'; }, 5000);
}