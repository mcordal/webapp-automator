let acoes = [];

document.getElementById('form-fluxo').addEventListener('submit', salvarFluxo);

function adicionarAcao() {
    const ordem = acoes.length + 1;
    
    const acao = {
        ordem,
        tipo: 'navegacao',
        acao: 'navegar_url',
        seletor: '',
        descricao: `Ação ${ordem}`,
        metadados: {}
    };
    
    acoes.push(acao);
    renderizarAcoes();
}

function renderizarAcoes() {
    const container = document.getElementById('lista-acoes');
    
    if (acoes.length === 0) {
        container.innerHTML = '<p>Nenhuma ação adicionada ainda.</p>';
        return;
    }
    
    container.innerHTML = acoes.map((acao, index) => `
        <div class="acao-item">
            <div>
                <strong>${acao.ordem}.</strong> ${acao.descricao}
                <br><small>Tipo: ${acao.tipo} | Ação: ${acao.acao}</small>
            </div>
            <button type="button" class="btn btn-danger" onclick="removerAcao(${index})">
                Remover
            </button>
        </div>
    `).join('');
}

function removerAcao(index) {
    acoes.splice(index, 1);
    acoes.forEach((acao, i) => acao.ordem = i + 1);
    renderizarAcoes();
}

async function salvarFluxo(event) {
    event.preventDefault();
    
    const nome = document.getElementById('nome').value.trim();
    const descricao = document.getElementById('descricao').value.trim();
    const url_inicial = document.getElementById('url_inicial').value.trim();
    
    if (!nome || !url_inicial) {
        mostrarResultado('Preencha todos os campos obrigatórios', 'danger');
        return;
    }
    
    if (acoes.length === 0) {
        mostrarResultado('Adicione pelo menos uma ação', 'danger');
        return;
    }
    
    const dados = {
        nome,
        descricao: descricao || nome,
        url_inicial,
        acoes: acoes
    };
    
    try {
        const resultado = await api.gravarFluxo(dados);
        
        mostrarResultado(
            `Fluxo "${resultado.nome}" salvo com sucesso! ` +
            `<a href="/executar?fluxo=${resultado.identificador}">Executar agora</a>`,
            'success'
        );
        
        document.getElementById('form-fluxo').reset();
        acoes = [];
        renderizarAcoes();
    } catch (erro) {
        mostrarResultado(`Erro: ${erro.message}`, 'danger');
    }
}

function mostrarResultado(mensagem, tipo) {
    const container = document.getElementById('resultado');
    container.innerHTML = `<div class="alert alert-${tipo}">${mensagem}</div>`;
}

