# Instalação Windows — WhatsApp + Instagram + AutoPushFeed + regras de negócio

Escopo: Combinar os módulos 01 e 02, com WhatsApp administrativo para aprovação editorial e atendimento comercial. Não implementar Gmail ou anúncios.

1. Pré-requisitos: Git, PowerShell, Python 3.10+, Codex CLI autenticado. Node apenas se necessário para integrações existentes. WSL não obrigatório.
2. Clone em E:\ARAY-Tools\Darius-03-darius-completo. Use diretório separado dos projetos operacionais.
3. Rode scripts/preflight.ps1 (somente leitura) e python -m unittest discover -s tests -v. Os testes são de referência offline, não certificam produção.
4. Abra Codex na raiz e forneça PROMPT-CODEX.md. Audite E:\ARAY-Tools\SalesAgent, relatório existente e projetos do escopo. Não copie dados ou segredos ao clone.
5. Instale skills no diretório global efetivo documentado pela versão do Codex; preserve skills e diretrizes antigas, backups e marcadores idempotentes. Skills dependem de configuração local; ao instalar, registre caminho absoluto deste clone, sem copiar segredos.
6. Reutilize worker, SQLite e tarefa do Windows já existentes, ou implemente migração controlada, uma fila por consumidor, rollback. Dados em diretório local externo ao Git. Comece em dry_run; mantenha produção desligada.
7. Audite APIs/MCPs, teste contratos reais, implemente adaptadores e gateway, validação ponta a ponta e relatório INSTALLATION-REPORT-DARIUS.md local. Só ative produção com aprovação explícita após testes.
