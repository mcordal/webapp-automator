document.addEventListener('DOMContentLoaded', inicializarRelatorios);

function inicializarRelatorios() {
    mostrarTab('fluxos');
    carregarFluxos();
    carregarTransacoes();
}

function mostrarTab(tab) {
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
    
    const btnAtivo = Array.from(document.querySelectorAll('.tab-btn')).find(
        btn => btn.textContent.toLowerCase().includes(tab)
    );
    if (btnAtivo) {
        btnAtivo.classList.add('active');
    }
    
    document.getElementById(`tab-${tab}`).classList.add('active');
}

async function carregarFluxos() {
    const container = document.getElementById('lista-fluxos-completa');
    
    try {
        const resultado = await api.listarFluxos();
        renderizarFluxosCompletos(container, resultado.fluxos);
    } catch (erro) {
        container.innerHTML = `<div class="alert alert-danger">Erro ao carregar fluxos</div>`;
    }
}

function renderizarFluxosCompletos(container, fluxos) {
    if (fluxos.length === 0) {
        container.innerHTML = '<p>Nenhum fluxo cadastrado.</p>';
        return;
    }
    
    container.innerHTML = fluxos.map(fluxo => `
        <div class="card">
            <h4>${fluxo.nome}</h4>
            <p>${fluxo.descricao}</p>
            <p><small>ID: ${fluxo.identificador} | ${fluxo.quantidade_acoes} ações</small></p>
            <a href="/executar?fluxo=${fluxo.identificador}" class="btn btn-primary">
                Executar
            </a>
        </div>
    `).join('');
}

async function carregarTransacoes() {
    const container = document.getElementById('lista-transacoes');
    
    try {
        const resultado = await api.listarTransacoes();
        renderizarTransacoes(container, resultado.transacoes);
    } catch (erro) {
        container.innerHTML = `<div class="alert alert-danger">Erro ao carregar transações</div>`;
    }
}

function renderizarTransacoes(container, transacoes) {
    if (transacoes.length === 0) {
        container.innerHTML = '<p>Nenhuma transação registrada.</p>';
        return;
    }
    
    container.innerHTML = transacoes.map(transacao => `
        <div class="card">
            <h4>Transação ${transacao.identificador}</h4>
            <p><strong>Fluxo:</strong> ${transacao.fluxo_identificador}</p>
            <p><strong>Status:</strong> ${transacao.status}</p>
            <p><strong>Sucesso:</strong> ${transacao.sucesso ? 'Sim' : 'Não'}</p>
            ${transacao.timestamp_inicio ? `<p><small>Início: ${transacao.timestamp_inicio}</small></p>` : ''}
        </div>
    `).join('');
}

