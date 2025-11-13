class ApiClient {
    constructor(baseUrl = '') {
        this.baseUrl = baseUrl;
    }
    
    async listarFluxos() {
        return this._request('/api/fluxos', 'GET');
    }
    
    async obterFluxo(identificador) {
        return this._request(`/api/fluxos/${identificador}`, 'GET');
    }
    
    async gravarFluxo(dados) {
        return this._request('/api/fluxos', 'POST', dados);
    }
    
    async executarFluxo(dados) {
        return this._request('/api/transacoes/executar', 'POST', dados);
    }
    
    async executarLote(dados) {
        return this._request('/api/transacoes/executar-lote', 'POST', dados);
    }
    
    async listarTransacoes() {
        return this._request('/api/transacoes', 'GET');
    }
    
    async obterTransacao(id) {
        return this._request(`/api/transacoes/${id}`, 'GET');
    }
    
    async _request(endpoint, method, body = null) {
        const options = {
            method,
            headers: {
                'Content-Type': 'application/json'
            }
        };
        
        if (body) {
            options.body = JSON.stringify(body);
        }
        
        const response = await fetch(`${this.baseUrl}${endpoint}`, options);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.mensagem || 'Erro na requisição');
        }
        
        return data;
    }
}

const api = new ApiClient();

