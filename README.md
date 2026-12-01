# Darius Agent — WhatsApp + regras de negócio

Branch: `01-whatsapp`.

WhatsApp comercial e administrativo; não implementar Instagram, AutoPushFeed, Gmail ou anúncios.

Base de configuração, skills, documentação e componentes offline de referência. Não é um runtime de produção completo: o Codex deve integrar os projetos reais instalados no Windows. Canais desabilitados por padrão. Nenhum segredo, dado de cliente ou arquivo operacional deve ser versionado.

## Início
1. Clone esta branch em uma pasta exclusiva.
2. Execute `powershell -NoProfile -File scripts/preflight.ps1`.
3. Execute `python -m unittest discover -s tests -v`.
4. Abra Codex na raiz e peça para executar PROMPT-CODEX.md.

Leia INSTALL.md e docs/WHATSAPP.md.
