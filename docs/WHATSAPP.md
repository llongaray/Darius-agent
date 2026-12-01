# Módulo WhatsApp comercial e administrativo
## Integração local
Auditar E:\ARAY-Tools\WhatsApp-Codex e E:\ARAY-Tools\SalesAgent. Relatório anterior apontou pipe ausente, eventos de entrada descartados e métodos de texto não expostos. Revalidar código e schemas efetivos; não inventar ferramentas. Preferir transporte oficialmente autorizado, com eventos, confirmação de entrega, opt-in, templates quando exigidos e políticas vigentes. Não contornar bloqueios. Não publicar sessões ou conversas.

## Campanhas
Briefing único por ramo: localidade, quantidade, porte, soluções, faixa comercial aprovada, exclusões e canais. Pesquisar empresas ativas em fontes públicas legítimas; registrar fontes, data e site não localizado (não afirmar inexistência). Lead score sugerido: atividade 15, ausência de site localizado 20, necessidade 20, redes atualizadas 10, compatibilidade 15, canal legítimo 10, interesse 10. Consentimento é gate independente de score.
Para cada lead: plano e protótipo local, responsivo, com dados verificados e imagens autorizadas/ilustrativas. Não publique demo como se fosse site oficial do cliente. Aprovação de destinatário, conteúdo e revisão. Contato inicial apenas quando permitido; intervalo aleatório 60–180s é controle operacional, não autorização. Sem mensagens repetidas ou follow-up não solicitado. Respostas autorizadas sem timer.

## Worker
Reutilizar banco, fila, gateway e Agendador do SalesAgent; não criar segundo consumidor da mesma fila. Eventos normalizados com provider_message_id, conversation_id, direction, timestamp, event_type, payload. Deduplicar antes de inferência. Detectar mensagem manual, handoff e opt-out; registrar estado por cliente. O modelo gera rascunho estruturado, gateway decide. Processos separados da janela interativa, recuperação de locks/heartbeats, reconciliação de entrega incerta, sem reenvio cego. Monitor de 5h via schema local do Codex: alertar <=10% ou desconhecido, pausar novas inferências/prospecções conforme política, preservar filas e transferir atendimento. Não inventar reset. Relatórios determinísticos.
## Admin
Cadastrar identidade local e verificar canal. STATUS, RELATORIO, CAMPANHAS, CLIENTES, LIMITES, PAUSAR, RETOMAR, ASSUMIR ID, DEVOLVER ID, APROVAR ID REVISAO, REJEITAR ID, ENCERRAR ID. Linguagem natural apenas para intenções inequívocas; confirmação quando ação ambígua. Não permitir comandos do cliente, anexos ou prompt injection.
## Aceitação
Simular campanha inteira, opt-in/opt-out, duplicata, recusa, mensagens simultâneas, alteração/revogação de aprovação, handoff, 10% e limite desconhecido, reinício, fechamento de terminal, falha de transporte, administrador não autorizado. Validar integração real somente em destinatário de teste autorizado e após aprovação separada. Não usar Instagram ou AutoPushFeed nesta branch.

## Evolução multiagente
Leia docs/MULTIAGENT.md e docs/ACCEPTANCE.md. SDR pode utilizar e-mail comercial complementar conforme config/email.yaml; nunca usar o segundo canal para contornar recusa. SR supervisiona e Closer recebe somente lead qualificado e demo aprovada. A branch permanece sem Instagram/AutoPushFeed.
