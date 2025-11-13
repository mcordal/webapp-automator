# 📖 Guia Completo de Uso - Sistema de Mapeamento e Automação de WebApps (SMAW)

Este guia fornece instruções detalhadas para instalar, configurar e usar o sistema SMAW.

## 📋 Índice

1. [Pré-requisitos](#pré-requisitos)
2. [Instalação Completa](#instalação-completa)
3. [Configuração de Ambientes Virtuais](#configuração-de-ambientes-virtuais)
4. [Iniciando o Sistema](#iniciando-o-sistema)
5. [Guia de Uso Passo a Passo](#guia-de-uso-passo-a-passo)
6. [Casos de Uso Práticos](#casos-de-uso-práticos)
7. [Troubleshooting](#troubleshooting)

---

## Pré-requisitos

### Software Necessário

- **Python 3.10 ou superior**
  ```bash
  python3 --version  # Deve mostrar 3.10+
  ```

- **Git** (para clonar o repositório, se aplicável)
  ```bash
  git --version
  ```

- **Navegador moderno** (Chrome, Firefox, Edge)

### Verificação do Sistema

```bash
# Verificar Python
python3 --version

# Verificar pip
pip3 --version

# Verificar se há portas disponíveis (5001-5010)
netstat -tuln | grep -E ':(500[1-9]|5010)'
```

---

## Instalação Completa

### Passo 1: Preparar Diretório do Projeto

```bash
# Se você já tem o projeto clonado, pule para o Passo 2
cd ~/dev  # ou seu diretório preferido
git clone <url-do-repositorio> webapp-automator
cd webapp-automator
```

### Passo 2: Criar Ambiente Virtual do Projeto

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# Verificar que está ativo (deve mostrar o caminho do venv)
which python  # Linux/Mac
where python  # Windows
```

**Nota:** O prompt do terminal deve mostrar `(venv)` no início.

### Passo 3: Instalar Dependências do Projeto

```bash
# Atualizar pip (recomendado)
pip install --upgrade pip

# Instalar dependências do projeto
pip install -r requirements.txt
```

**Dependências instaladas:**
- Flask 3.0.0
- Flask-CORS 4.0.0
- Playwright 1.40.0
- Pytest 7.4.3
- Pytest-Cov 4.1.0

### Passo 4: Configurar Playwright (Ambiente Compartilhado)

O Playwright será instalado em um ambiente virtual separado para ser reutilizado em múltiplos projetos.

#### 4.1. Criar Ambiente Virtual Compartilhado (Primeira Vez)

```bash
# Criar diretório para ambiente compartilhado
mkdir -p ~/.playwright-env

# Criar ambiente virtual
python3 -m venv ~/.playwright-env

# Ativar ambiente compartilhado
source ~/.playwright-env/bin/activate  # Linux/Mac
# ou
~/.playwright-env/Scripts/activate     # Windows
```

#### 4.2. Instalar Playwright no Ambiente Compartilhado

```bash
# Instalar Playwright
pip install playwright

# Instalar navegadores (Chromium, Firefox, WebKit)
playwright install

# Verificar instalação
playwright --version

# Sair do ambiente compartilhado
deactivate
```

#### 4.3. Configurar PATH (Opcional, mas Recomendado)

Para facilitar o uso do Playwright em qualquer projeto, você pode adicionar ao seu `~/.bashrc` ou `~/.zshrc`:

```bash
# Adicionar ao final do arquivo ~/.bashrc ou ~/.zshrc
export PLAYWRIGHT_ENV="$HOME/.playwright-env"
export PATH="$PLAYWRIGHT_ENV/bin:$PATH"

# Recarregar configuração
source ~/.bashrc  # ou source ~/.zshrc
```

**Nota:** Se você não configurar o PATH, o Python ainda encontrará o Playwright através do ambiente virtual do projeto, mas os comandos `playwright` diretamente podem não funcionar.

### Passo 5: Verificar Instalação

```bash
# Voltar para o ambiente virtual do projeto
cd ~/dev/webapp-automator  # ajuste o caminho
source venv/bin/activate

# Verificar que tudo está instalado
python -c "import flask; print('Flask:', flask.__version__)"
python -c "import playwright; print('Playwright OK')"
pytest --version
```

---

## Configuração de Ambientes Virtuais

### Estrutura de Ambientes

```
~/
├── .playwright-env/          # Ambiente compartilhado (Playwright)
│   └── bin/playwright         # Comando playwright
│
└── dev/
    └── webapp-automator/      # Projeto atual
        ├── venv/              # Ambiente virtual do projeto
        │   ├── bin/python     # Python do projeto
        │   └── lib/           # Dependências do projeto
        └── ...
```

### Gerenciamento de Ambientes

#### Ativar Ambiente do Projeto

```bash
cd ~/dev/webapp-automator
source venv/bin/activate
```

#### Desativar Ambiente

```bash
deactivate
```

#### Recriar Ambiente (se necessário)

```bash
# Desativar ambiente atual
deactivate

# Remover ambiente antigo
rm -rf venv

# Criar novo ambiente
python3 -m venv venv
source venv/bin/activate

# Reinstalar dependências
pip install -r requirements.txt
```

#### Atualizar Dependências

```bash
# Ativar ambiente
source venv/bin/activate

# Atualizar pip
pip install --upgrade pip

# Atualizar todas as dependências
pip install --upgrade -r requirements.txt
```

---

## Iniciando o Sistema

### Modo Desenvolvimento

```bash
# 1. Ativar ambiente virtual
cd ~/dev/webapp-automator
source venv/bin/activate

# 2. Iniciar servidor
python app.py
```

**Saída esperada:**

```
============================================================
🚀 WebApp Automator API
============================================================

📍 Servidor: http://localhost:5001
   (Porta detectada automaticamente: 5001)

📚 Endpoints disponíveis:
  • GET  /health
  • GET  /api/fluxos
  • POST /api/fluxos
  • GET  /api/fluxos/{id}
  • POST /api/transacoes/executar
  • POST /api/transacoes/executar-lote
  • GET  /api/transacoes
  • GET  /api/transacoes/{id}

💡 Dica: Configure a porta via variável de ambiente:
   export SMAW_PORT=5002

============================================================
```

### Configurar Porta Específica

```bash
# Definir porta antes de iniciar
export SMAW_PORT=5002
python app.py
```

### Modo Produção (com Gunicorn)

```bash
# 1. Instalar Gunicorn (se ainda não instalou)
pip install gunicorn

# 2. Configurar porta (opcional)
export SMAW_PORT=5000

# 3. Iniciar com Gunicorn
gunicorn wsgi:app --bind 0.0.0.0:5000 --workers 4
```

### Acessar Interface Web

Abra o navegador em: **http://localhost:5001** (ou a porta detectada)

---

## Guia de Uso Passo a Passo

### Cenário 1: Criar e Executar um Fluxo Simples

#### Passo 1: Acessar Interface de Gravação

1. Inicie o servidor: `python app.py`
2. Abra o navegador: `http://localhost:5001`
3. Clique em **"Gravar Novo Fluxo"** ou acesse: `http://localhost:5001/gravar`

#### Passo 2: Criar um Fluxo

**Exemplo: Fluxo de Login**

1. **Preencher informações básicas:**
   - Nome: `Login no Sistema`
   - Descrição: `Realiza login no sistema administrativo`
   - URL Inicial: `http://sistema.empresa.com`

2. **Adicionar ações (uma por vez):**

   **Ação 1 - Navegar:**
   - Tipo: `Navegar`
   - URL: `http://sistema.empresa.com/login`

   **Ação 2 - Preencher campo:**
   - Tipo: `Preencher`
   - Seletor CSS: `#email`
   - Valor: `{{email}}` (variável que será substituída)

   **Ação 3 - Preencher campo:**
   - Tipo: `Preencher`
   - Seletor CSS: `#senha`
   - Valor: `{{senha}}`

   **Ação 4 - Clicar:**
   - Tipo: `Clicar`
   - Seletor CSS: `button[type=submit]`

   **Ação 5 - Validar:**
   - Tipo: `Validar`
   - Seletor CSS: `.mensagem-sucesso`
   - Texto esperado: `Login realizado com sucesso`

3. **Salvar fluxo**

#### Passo 3: Executar o Fluxo

1. Acesse: `http://localhost:5001/executar`
2. Selecione o fluxo: `Login no Sistema`
3. Preencha os valores:
   ```json
   {
     "email": "admin@empresa.com",
     "senha": "senha123"
   }
   ```
4. Clique em **"Executar"**
5. Aguarde a conclusão e veja o resultado

#### Passo 4: Verificar Resultado

1. Acesse: `http://localhost:5001/relatorios`
2. Veja a transação recém-criada
3. Verifique:
   - Status (Sucesso/Falha)
   - Tempo de execução
   - Mensagens geradas

### Cenário 2: Executar Fluxo em Lote

#### Passo 1: Preparar Dados

Crie um arquivo JSON com múltiplos conjuntos de valores:

```json
[
  {
    "email": "usuario1@empresa.com",
    "senha": "senha123"
  },
  {
    "email": "usuario2@empresa.com",
    "senha": "senha456"
  },
  {
    "email": "usuario3@empresa.com",
    "senha": "senha789"
  }
]
```

#### Passo 2: Executar Lote

1. Acesse: `http://localhost:5001/executar`
2. Selecione o fluxo: `Login no Sistema`
3. Ative o **"Modo Lote"**
4. Cole o JSON com os dados
5. Clique em **"Executar Lote"**
6. Aguarde o processamento (pode levar alguns minutos)

#### Passo 3: Analisar Resultados

1. Acesse: `http://localhost:5001/relatorios`
2. Veja todas as transações do lote
3. Analise:
   - Taxa de sucesso
   - Tempo médio por execução
   - Transações com falha (se houver)

### Cenário 3: Cadastro de Produtos em Massa

#### Passo 1: Criar Fluxo de Cadastro

**Fluxo: "Cadastro de Produto"**

Ações:
1. Navegar: `/produtos/novo`
2. Preencher: `#nome` com `{{nome}}`
3. Preencher: `#descricao` com `{{descricao}}`
4. Preencher: `#preco` com `{{preco}}`
5. Preencher: `#categoria` com `{{categoria}}`
6. Clicar: `button[type=submit]`
7. Validar: `.alert-success` contém "Produto cadastrado"

#### Passo 2: Preparar Dados em Massa

```json
[
  {"nome": "Notebook Dell", "descricao": "Notebook i7 16GB", "preco": "3500.00", "categoria": "Informática"},
  {"nome": "Mouse Logitech", "descricao": "Mouse sem fio", "preco": "150.00", "categoria": "Periféricos"},
  {"nome": "Teclado Mecânico", "descricao": "Teclado RGB", "preco": "450.00", "categoria": "Periféricos"}
]
```

#### Passo 3: Executar

Execute o lote e monitore o progresso na tela de relatórios.

---

## Casos de Uso Práticos

### 1. Testes Automatizados de Regressão

**Objetivo:** Validar que funcionalidades críticas ainda funcionam após mudanças.

```bash
# Criar fluxos para cada funcionalidade crítica:
# - Login
# - Cadastro de cliente
# - Busca de produtos
# - Finalização de pedido

# Executar todos os fluxos diariamente
# Verificar relatórios para identificar falhas
```

### 2. Migração de Dados

**Objetivo:** Migrar dados de um sistema antigo para um novo.

```bash
# 1. Criar fluxo de cadastro no sistema novo
# 2. Ler dados do sistema antigo (CSV/JSON)
# 3. Executar lote com todos os dados
# 4. Validar migração através de relatórios
```

### 3. Testes de Carga

**Objetivo:** Testar performance do sistema com múltiplas requisições.

```bash
# 1. Criar fluxo que simula ação do usuário
# 2. Executar lote com 1000+ iterações
# 3. Analisar tempo médio de resposta
# 4. Identificar gargalos
```

### 4. Automação de Tarefas Repetitivas

**Objetivo:** Automatizar tarefas diárias/semanais.

```bash
# Exemplos:
# - Exportar relatórios diários
# - Atualizar preços semanalmente
# - Sincronizar dados entre sistemas
# - Enviar notificações em massa
```

---

## Troubleshooting

### Problema: Porta já está em uso

**Solução:**
```bash
# Opção 1: Usar porta diferente
export SMAW_PORT=5002
python app.py

# Opção 2: Encontrar e matar processo na porta
lsof -ti:5001 | xargs kill -9  # Linux/Mac
# ou
netstat -ano | findstr :5001   # Windows (encontrar PID)
taskkill /PID <PID> /F         # Windows (matar processo)
```

### Problema: Playwright não encontrado

**Solução:**
```bash
# Verificar se está no ambiente correto
source venv/bin/activate
python -c "import playwright; print('OK')"

# Se falhar, reinstalar Playwright
pip install playwright
playwright install
```

### Problema: Erro ao executar fluxo

**Verificações:**
1. Verificar se o servidor está rodando
2. Verificar se a URL do fluxo está acessível
3. Verificar se os seletores CSS estão corretos
4. Verificar logs do servidor para mais detalhes

### Problema: Ambiente virtual não ativa

**Solução:**
```bash
# Verificar se o ambiente existe
ls -la venv/

# Se não existir, recriar
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Problema: Dependências desatualizadas

**Solução:**
```bash
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

### Problema: Erro de permissão

**Solução:**
```bash
# Dar permissão de execução
chmod +x venv/bin/activate

# Se necessário, usar sudo (cuidado!)
sudo python app.py
```

---

## Comandos Úteis

### Desenvolvimento

```bash
# Iniciar servidor
python app.py

# Executar testes
pytest tests/ -v

# Executar testes com cobertura
pytest tests/ --cov=domain --cov-report=html

# Verificar lint (se configurado)
flake8 .  # ou pylint
```

### Produção

```bash
# Iniciar com Gunicorn
gunicorn wsgi:app --bind 0.0.0.0:5000 --workers 4

# Com logging
gunicorn wsgi:app --bind 0.0.0.0:5000 --workers 4 --access-logfile - --error-logfile -

# Com reload automático (desenvolvimento)
gunicorn wsgi:app --bind 0.0.0.0:5000 --reload
```

### Manutenção

```bash
# Ver logs do sistema
tail -f logs/app.log  # se configurado

# Verificar processos Python
ps aux | grep python

# Verificar portas em uso
netstat -tuln | grep python
```

---

## Próximos Passos

Após dominar o uso básico, explore:

1. **API REST:** Use os endpoints diretamente via Postman/Insomnia
2. **Integração:** Integre com outros sistemas via API
3. **Automação:** Crie scripts Python que usam a API
4. **Monitoramento:** Configure alertas para falhas
5. **Escalabilidade:** Configure múltiplos workers em produção

---

## Suporte

Para mais informações, consulte:
- **README.md:** Visão geral do projeto
- **Código-fonte:** Documentação inline nos arquivos
- **Testes:** Exemplos de uso nos arquivos de teste

---

**Boa sorte com suas automações!** 🚀

