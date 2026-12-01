# Instalação Windows — Darius multiagente
Pré-requisitos Git, PowerShell, Python 3.10+, Codex CLI autenticado. Node se necessário. Sem WSL obrigatório.
1. Clone em pasta exclusiva em E:\Downloads ou E:\ARAY-Tools. Não sobrescreva SalesAgent.
2. Rode scripts/preflight.ps1, python -m unittest discover -s tests -v e python -m runtime.pipeline --demo.
3. Leia PROMPT-CODEX.md; audite E:\ARAY-Tools\SalesAgent e E:\ARAY-Tools\WhatsApp-Codex, o relatório instalado e o MCP comercial de e-mail. Use a conta empresarial configurada localmente, nunca contas pessoais. Não copiar credenciais nem dados ao clone.
4. Instale as skills globais conforme documentação da versão real do Codex, preservando as existentes e registrando caminhos dos contratos. A configuração agents.yaml é do Darius, não é configuração nativa do Codex. Não habilite seis processos permanentes por padrão. Valide App Server e sessões por papel, preferindo concorrência limitada.
5. Integre os contratos ao runtime existente. O runtime/pipeline.py é referência offline; não substituir banco operacional. Migrações com backup, rollback e um único consumidor por fila. Preserve agendador, heartbeat, monitor de limites e gateway.
6. Implemente e teste adaptadores reais isolados, sem efeitos externos. Prove o funcionamento ponta a ponta de docs/ACCEPTANCE.md. Somente após autorização separada, faça teste com destinatário controlado e autorizado. Produção exige autorização específica. Relatório INSTALLATION-REPORT-DARIUS.md local.
