# Darius Agent — Aray Soluções

Escolha a branch conforme o módulo que deseja instalar no Windows com Codex CLI.

| Branch | Escopo |
|---|---|
| [01-whatsapp](../../tree/01-whatsapp) | WhatsApp comercial e administrativo + regras de negócio |
| [02-instagram-autopushfeed](../../tree/02-instagram-autopushfeed) | Instagram, editorial, artes, AutoPushFeed + regras de negócio |
| [03-darius-completo](../../tree/03-darius-completo) | Ambos os módulos e aprovação editorial pelo WhatsApp |

A main é somente o índice. Cada branch inclui AGENTS.md, INSTALL.md, PROMPT-CODEX.md, skills, políticas YAML, documentação e código de referência offline com testes. São bases de integração, não runtimes de produção prontos; o Codex deve auditar e integrar os projetos reais locais. Canais reais desabilitados por padrão; não publicar credenciais, dados de clientes, sessões ou arte privada neste repositório público.

## Windows
```powershell
Set-Location E:\Downloads
git clone --branch 03-darius-completo --single-branch https://github.com/llongaray/Darius-agent.git Darius-agent
Set-Location .\Darius-agent
codex
```
No Codex: leia e execute PROMPT-CODEX.md, respeitando o escopo da branch.
