document.addEventListener('DOMContentLoaded', inicializar);

async function inicializar() {
    await carregarFluxosRecentes();
}

async function carregarFluxosRecentes() {
    const container = document.getElementById('lista-fluxos');
    
    mostrarLoading(container);
    
    try {
        const resultado = await api.listarFluxos();
        renderizarFluxos(container, resultado.fluxos);
    } catch (erro) {
        mostrarErro(container, 'Erro ao carregar fluxos');
    }
}

function renderizarFluxos(container, fluxos) {
    if (fluxos.length === 0) {
        container.innerHTML = '<p>Nenhum fluxo cadastrado ainda.</p>';
        return;
    }
    
    container.innerHTML = fluxos.map(fluxo => `
        <div class="card">
            <h4>${fluxo.nome}</h4>
            <p>${fluxo.descricao}</p>
            <p><small>${fluxo.quantidade_acoes} ações</small></p>
            <a href="/executar?fluxo=${fluxo.identificador}" class="btn btn-primary">
                Executar
            </a>
        </div>
    `).join('');
}

function mostrarLoading(container) {
    container.innerHTML = '<div class="loading"><div class="spinner"></div></div>';
}

function mostrarErro(container, mensagem) {
    container.innerHTML = `<div class="alert alert-danger">${mensagem}</div>`;
}

