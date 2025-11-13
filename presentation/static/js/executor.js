let fluxoSelecionado = null;
let variaveis = [];

document.addEventListener('DOMContentLoaded', inicializarExecutor);

async function inicializarExecutor() {
    await carregarFluxos();
    verificarFluxoNaUrl();
}

async function carregarFluxos() {
    const select = document.getElementById('seletor-fluxo');
    
    try {
        const resultado = await api.listarFluxos();
        
        select.innerHTML = '<option value="">Selecione um fluxo...</option>';
        
        resultado.fluxos.forEach(fluxo => {
            const option = document.createElement('option');
            option.value = fluxo.identificador;
            option.textContent = `${fluxo.nome} (${fluxo.quantidade_acoes} ações)`;
            select.appendChild(option);
        });
        
        select.addEventListener('change', aoSelecionarFluxo);
    } catch (erro) {
        mostrarResultado('Erro ao carregar fluxos', 'danger');
    }
}

function verificarFluxoNaUrl() {
    const params = new URLSearchParams(window.location.search);
    const fluxoId = params.get('fluxo');
    
    if (fluxoId) {
        document.getElementById('seletor-fluxo').value = fluxoId;
        aoSelecionarFluxo();
    }
}

async function aoSelecionarFluxo() {
    const select = document.getElementById('seletor-fluxo');
    const identificador = select.value;
    
    if (!identificador) {
        document.getElementById('detalhes-fluxo').style.display = 'none';
        return;
    }
    
    try {
        fluxoSelecionado = await api.obterFluxo(identificador);
        exibirDetalhesFluxo();
        criarCamposValores();
    } catch (erro) {
        mostrarResultado('Erro ao carregar detalhes do fluxo', 'danger');
    }
}

function exibirDetalhesFluxo() {
    const container = document.getElementById('info-fluxo');
    
    container.innerHTML = `
        <p><strong>Nome:</strong> ${fluxoSelecionado.nome}</p>
        <p><strong>Descrição:</strong> ${fluxoSelecionado.descricao}</p>
        <p><strong>URL Inicial:</strong> ${fluxoSelecionado.url_inicial}</p>
        <p><strong>Ações:</strong> ${fluxoSelecionado.acoes.length}</p>
    `;
    
    document.getElementById('detalhes-fluxo').style.display = 'block';
}

function criarCamposValores() {
    variaveis = extrairVariaveis();
    const container = document.getElementById('campos-valores');
    
    if (variaveis.length === 0) {
        container.innerHTML = '<p>Este fluxo não requer valores de entrada.</p>';
        return;
    }
    
    container.innerHTML = variaveis.map(variavel => `
        <div class="campo-valor">
            <label>${variavel}</label>
            <input type="text" id="valor-${variavel}" placeholder="Digite o valor para ${variavel}">
        </div>
    `).join('');
}

function extrairVariaveis() {
    const variaveisSet = new Set();
    
    fluxoSelecionado.acoes.forEach(acao => {
        if (acao.metadados && acao.metadados.variavel) {
            variaveisSet.add(acao.metadados.variavel);
        }
    });
    
    return Array.from(variaveisSet);
}

function coletarValores() {
    const valores = {};
    
    variaveis.forEach(variavel => {
        const input = document.getElementById(`valor-${variavel}`);
        valores[variavel] = input ? input.value : '';
    });
    
    return valores;
}

async function executarFluxo() {
    if (!fluxoSelecionado) {
        mostrarResultado('Selecione um fluxo primeiro', 'danger');
        return;
    }
    
    const valores = coletarValores();
    const headless = document.getElementById('headless').checked;
    
    mostrarResultado('Executando fluxo...', 'info');
    
    try {
        const resultado = await api.executarFluxo({
            fluxo_id: fluxoSelecionado.identificador,
            valores,
            headless
        });
        
        const mensagem = resultado.sucesso
            ? `Fluxo executado com sucesso! Transação ID: ${resultado.transacao_id}`
            : `Fluxo executado com falha. Status: ${resultado.status}`;
        
        mostrarResultado(mensagem, resultado.sucesso ? 'success' : 'danger');
    } catch (erro) {
        mostrarResultado(`Erro: ${erro.message}`, 'danger');
    }
}

function mostrarModoLote() {
    document.getElementById('modo-lote').style.display = 'block';
    adicionarLinhaLote();
}

function adicionarLinhaLote() {
    const container = document.getElementById('lote-valores');
    const linhaNum = container.children.length + 1;
    
    const linha = document.createElement('div');
    linha.className = 'linha-lote';
    linha.innerHTML = `
        <h4>Linha ${linhaNum}</h4>
        ${variaveis.map(variavel => `
            <div class="campo-valor">
                <label>${variavel}</label>
                <input type="text" class="lote-${variavel}" placeholder="Valor para ${variavel}">
            </div>
        `).join('')}
        <button type="button" class="btn btn-danger" onclick="removerLinhaLote(this)">
            Remover
        </button>
    `;
    
    container.appendChild(linha);
}

function removerLinhaLote(btn) {
    btn.parentElement.remove();
}

async function executarLote() {
    if (!fluxoSelecionado) {
        mostrarResultado('Selecione um fluxo primeiro', 'danger');
        return;
    }
    
    const linhas = document.querySelectorAll('.linha-lote');
    
    if (linhas.length === 0) {
        mostrarResultado('Adicione pelo menos uma linha de valores', 'danger');
        return;
    }
    
    const loteValores = Array.from(linhas).map(linha => {
        const valores = {};
        variaveis.forEach(variavel => {
            const input = linha.querySelector(`.lote-${variavel}`);
            valores[variavel] = input ? input.value : '';
        });
        return valores;
    });
    
    const headless = document.getElementById('headless').checked;
    
    mostrarResultado('Executando lote...', 'info');
    
    try {
        const resultado = await api.executarLote({
            fluxo_id: fluxoSelecionado.identificador,
            lote_valores: loteValores,
            headless
        });
        
        const mensagem = `Lote executado! Total: ${resultado.total}, ` +
            `Sucesso: ${resultado.sucesso}, Erro: ${resultado.erro}`;
        
        mostrarResultado(mensagem, resultado.erro === 0 ? 'success' : 'warning');
    } catch (erro) {
        mostrarResultado(`Erro: ${erro.message}`, 'danger');
    }
}

function mostrarResultado(mensagem, tipo) {
    const container = document.getElementById('resultado');
    container.innerHTML = `<div class="alert alert-${tipo}">${mensagem}</div>`;
}

