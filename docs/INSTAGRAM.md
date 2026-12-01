# Instagram + AutoPushFeed
## Reaproveitamento
Identifique o projeto AutoPushFeed/Auto_post/ARAYFLOW existente pelo código e documentação; nome e caminho podem ter mudado. Referência histórica: L:\Sistemas\GitHub_llongaray\Auto_post, com .venv, sync_day.py, r2_upload.py e publish_post.py. Não copie .env, credenciais, planilhas privadas ou imagens para Git. Valide se a API Meta orgânica existente funciona com a conta oficial, permissões e token atual; não confunda Meta Ads com publicação orgânica. Use documentação atual. Não presuma sucesso real de publicação a partir de testes de upload.

## Pipeline
1. Planejar às 15h oito sugestões para o dia seguinte; horários candidatos em config/editorial.yaml, editáveis.
2. Apurar fontes, datas dos eventos e das matérias, título, legenda, CTA discreto, hashtags e formato. Não publicar informação não confirmada.
3. Apresentar ideias numeradas no CLI/local. Aprovar/rejeitar/editar individualmente.
4. Produzir artes aprovadas com identidade local; carrossel padrão: capa, explicação, desenvolvimento, CTA final, paginação 01/04–04/04. Feed 1080x1350; revisar formatos exigidos pela API. Registrar SHA-256 de cada arte, sequência, licença, versão e referências. Gerar PNGs distintos, sem logo deformado. Se ferramenta de imagem não disponível no App Server, pedir alternativa e autorização antes de cobrança.
5. Aprovar versão exata de artes, legenda, conta e horário. Alterações invalidam aprovação. Manter versões rejeitadas localmente.
6. Sincronizar calendário/Drive se integração existir. Referência histórica: planilha editorial, uma pasta por post em "02 - Artes Geradas", colunas Tipo, Qtd. imagens, link da pasta, status de revisão; preservação de dados anteriores. Não executar sincronização destrutiva.
7. Reutilizar AutoPushFeed para mídia e publicação: sync_day.py --date DATA em dry-run antes de --apply; r2_upload.py --post ID --upload exige autorização de upload e confirmação ENVIAR R2 conforme implementação local; manifesto de URLs; verificar schema e comandos reais antes de rodar. Não remover confirmação existente; propor autorização versionada via gateway somente se integração suportar. publish_post.py conforme --help e código real; não inventar flags. URL de mídia acessível à Meta, mínimo de exposição e limpeza autorizada.
8. Agendar localmente, armazenar timestamps UTC e fuso America/Sao_Paulo. Publicar no horário por API oficial, sem inferência para conteúdo já aprovado. Registrar container/media ID e resposta sanitizada. Se PC desligado/suspenso ou janela perdida, manter pendência e solicitar reagendamento. Falha ambígua exige consultar status antes de tentar de novo. Sem publicidade paga.
9. Consultar métricas permitidas (alcance, impressões, interações quando disponíveis); relatório determinístico. Não inventar métricas.

## Regras da branch
Não instalar nem usar WhatsApp. Aprovação e status por CLI/local. Se houver rotina editorial externa ativa, evitar duplicação e solicitar decisão antes de desativá-la. O worker deve compartilhar o runtime existente ou usar fila isolada sem concorrência, sem VPS obrigatória.

## Testes
Simular pauta, fonte vencida, aprovação/rejeição, logo ausente, arte alterada, legenda alterada, conta incorreta, timezone, fila persistente, PC offline, prazo perdido, aprovação revogada, limite de Codex baixo, upload falho, publicação incerta, mídia duplicada. Zero publicações reais durante instalação. Teste real somente com conta e conteúdo explicitamente autorizados.
