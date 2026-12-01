# Aceitação obrigatória
1. Teste offline da fila e transições; reinicialização preserva estado.
2. Campanha sintética "Bora trabalha! restaurantes" -> briefing único -> Search -> Analitic -> Design e SDR -> Closer -> SR.
3. Verificar que Closer fica bloqueado sem imagem aprovada ou interesse expresso, e que alteração da demo invalida sua aprovação.
4. Validar geração real de resposta estruturada por cada sessão Codex em ambiente local, sem transporte real; garantir isolamento entre leads.
5. Verificar pesquisa com fontes e distinção dor/hipótese; imagem gerada com direitos e manifesto; revisão humana.
6. Simular consentimento, autorização do provedor, recusa, falta de base de email, tentativa de abordagem duplicada entre canais e aprovação revogada; gateway deve bloquear.
7. Testar recebimento, texto, imagem, email, entrega, falhas, recuperação e deduplicação com adaptadores falsos. Não reenviar entrega incerta.
8. Simular cliente tentando executar comando SR, identidade admin não validada e aprovação ambígua; bloquear.
9. Testar handoff atômico SDR -> Closer e atendimento humano; nenhum agente concorrente responde à mesma conversa.
10. Monitorar limite real local: 11%, 10%, 0% e desconhecido em simulação; alertas independentes da inferência; reset somente informado pelo provedor.
11. Fechar terminal e reiniciar worker/Windows com dados sintéticos; verificar heartbeat e fila, sem mensagens reais.
12. Após validação da autorização do provedor e autorização separada do proprietário, testar transporte real apenas com destinatário controlado e autorizado. Registrar evidência sanitizada. Produção permanece desligada até decisão explícita.

13. Validar contrato local Baileys/MCP em ambiente simulado sem credenciais Cloud API; simular restrição de conta e confirmar pausa sem tentativas de evasão.

14. Executar casos de qualidade A–L definidos em business-rules/06-validacao/CHECKLIST.md. Demonstrar personalização baseada em evidência, continuidade, linguagem profissional natural e ausência de mensagens automáticas genéricas.
