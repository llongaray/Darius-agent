# Darius Agent — WhatsApp comercial multiagente

Branch 01. Seis funções: Search, Analitic, Design, SDR, Closer e SR. WhatsApp comercial e administrativo via MCP local Baileys (não oficial); e-mail comercial complementar para SDR, conforme autorização. Instagram e AutoPushFeed fora do escopo.

Base de integração para o runtime existente no Windows, com orquestrador SQLite de referência executável offline, contratos e testes. Não é integração real de transporte ou modelo. Produção desligada por padrão.

## Começar
- Leia AGENTS.md, INSTALL.md, PROMPT-CODEX.md e docs/MULTIAGENT.md.
- Execute scripts/preflight.ps1 (somente leitura).
- Execute python -m unittest discover -s tests -v.
- Execute python -m runtime.pipeline --demo para simular o fluxo com SQLite temporário.
- Abra Codex na raiz e peça para implementar PROMPT-CODEX.md.

Nunca publique credenciais, dados pessoais, histórico de clientes ou imagens privadas no Git público.

Cloud API não é dependência técnica. A integração real depende de autorização do provedor e validação local; não contornar restrições.

## Biblioteca comercial
Veja [business-rules/README.md](business-rules/README.md): voz, personalização, regras de negócio, atendimento SDR/Closer, supervisão SR e testes de qualidade.
