"""Entry point: Roda o servidor Flask."""

import os
from presentation.app import criar_app
from presentation.config import AppConfig

if __name__ == '__main__':
    config = AppConfig.desenvolvimento()
    app = criar_app(config)
    
    print("=" * 60)
    print("🚀 WebApp Automator API")
    print("=" * 60)
    print(f"\n📍 Servidor: http://{config.host}:{config.port}")
    
    porta_env = os.getenv('SMAW_PORT')
    if porta_env:
        print(f"   (Porta configurada via SMAW_PORT: {porta_env})")
    else:
        print(f"   (Porta detectada automaticamente: {config.port})")
    
    print("\n📚 Endpoints disponíveis:")
    print("  • GET  /health")
    print("  • GET  /api/fluxos")
    print("  • POST /api/fluxos")
    print("  • GET  /api/fluxos/{id}")
    print("  • POST /api/transacoes/executar")
    print("  • POST /api/transacoes/executar-lote")
    print("  • GET  /api/transacoes")
    print("  • GET  /api/transacoes/{id}")
    print("\n💡 Dica: Configure a porta via variável de ambiente:")
    print("   export SMAW_PORT=5002")
    print("\n" + "=" * 60 + "\n")
    
    app.run(
        host=config.host,
        port=config.port,
        debug=config.debug
    )

