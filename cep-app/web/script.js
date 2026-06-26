// Função para buscar CEP na API do ViaCEP
async function buscarCEP(cep) {
    // Remove qualquer caractere que não seja número
    cep = cep.replace(/\D/g, '');
    
    // Valida se o CEP tem 8 dígitos
    if (cep.length !== 8) {
        throw new Error('CEP inválido. Digite exatamente 8 números.');
    }
    
    try {
        const response = await fetch(`https://viacep.com.br/ws/${cep}/json/`);
        if (!response.ok) {
            throw new Error('Erro na requisição à API');
        }
        const data = await response.json();
        
        // Verifica se a API retornou um erro (CEP não encontrado)
        if (data.erro) {
            throw new Error('CEP não encontrado');
        }
        
        return data;
    } catch (error) {
        throw error;
    }
}

// Função para exibir o resultado na página
function exibirResultado(dados) {
    const resultadoDiv = document.getElementById('resultado');
    resultadoDiv.innerHTML = ''; // Limpa resultados anteriores
    resultadoDiv.className = 'resultado success';
    
    const campos = [
        { label: 'CEP', value: dados.cep },
        { label: 'Logradouro', value: dados.logradouro },
        { label: 'Complemento', value: dados.complemento },
        { label: 'Bairro', value: dados.bairro },
        { label: 'Localidade', value: dados.localidade },
        { label: 'UF', value: dados.uf },
        { label: 'IBGE', value: dados.ibge },
        { label: 'GIA', value: dados.gia },
        { label: 'DDD', value: dados.ddd },
        { label: 'SIAFI', value: dados.siafi }
    ];
    
    campos.forEach(campo => {
        if (campo.value && campo.value !== '') {
            const div = document.createElement('div');
            const label = document.createElement('label');
            label.textContent = campo.label + ':';
            const span = document.createElement('span');
            span.textContent = campo.value;
            div.appendChild(label);
            div.appendChild(span);
            resultadoDiv.appendChild(div);
        }
    });
}

// Função para exibir mensagem de erro
function exibirErro(mensagem) {
    const resultadoDiv = document.getElementById('resultado');
    resultadoDiv.innerHTML = `<p class="error">${mensagem}</p>`;
    resultadoDiv.className = 'resultado error';
}

// Função para exibir estado de carregamento
function exibirLoading() {
    const resultadoDiv = document.getElementById('resultado');
    resultadoDiv.innerHTML = '<p class="loading">Buscando...</p>';
    resultadoDiv.className = 'resultado loading';
}

// Event listener para o botão de buscar
document.getElementById('buscarBtn').addEventListener('click', async () => {
    const cepInput = document.getElementById('cepInput');
    const cep = cepInput.value.trim();
    
    if (!cep) {
        exibirErro('Por favor, digite um CEP');
        return;
    }
    
    exibirLoading();
    
    try {
        const dados = await buscarCEP(cep);
        exibirResultado(dados);
    } catch (error) {
        exibirErro(error.message);
    }
});

// Também permite buscar ao pressionar Enter no input
document.getElementById('cepInput').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        document.getElementById('buscarBtn').click();
    }
});