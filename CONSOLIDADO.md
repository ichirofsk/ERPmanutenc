# Decisões do ERP para o workflow interno

Gerado a partir do registro nº 496 (2026-12-23 20:21 UTC). Refeito sozinho a cada voto; não edite à mão.

Este arquivo é a entrada do workflow interno. Ele traz cada decisão, a justificativa e a instrução. O workflow monta o plano de implementação, altera os documentos e o código e faz o deploy.

## Situação

**Ainda não comece.** 1 de 202 decisões já vale. 201 esperam: estão na parte 2 e não podem ser executadas.

- **Horas do plano:** de 896 para 757 se tudo for aprovado.
- **Manter:** 147
- **Simplificar:** 29
- **Cortar:** 19
- **Adiar:** 3
- **Nova regra:** 4

## Regras para o workflow

1. **Só vale o que está na parte 1.** Uma decisão vale quando Ichiro decidiu e Wagner aprovou a mesma versão. Nos textos, isso aparece como "fechada".
2. **Espere todas as decisões fecharem.** Os textos falam em "pausa da implementação" (DEC-08, DEC-09 e DEC-10). Ela termina quando a parte 2 estiver vazia e o plano estiver pronto.
3. **O plano é do workflow.** Onde um texto fala em "plano de implementação" ou "plano da DEC-10", é o plano que o workflow interno monta a partir deste arquivo: passos em ordem, dependências, horas e como conferir cada passo.
4. **Trabalhe a partir da branch `dev` do ERP.** Leia a ficha atual da tarefa em `docs/specs/09-task-breakdown/draft_task_backlog.md`. Se ela divergir do que a decisão descreve, pare e pergunte.
5. **Documentos antes do código.** Altere os rascunhos (`draft_*`) na ordem das etapas, de 01 a 09, pela reabertura do próprio workflow. Gere de novo os `output_*` e `handoff_*` pelos scripts; não os edite à mão. Faça isso uma vez só, com todas as mudanças.
6. **O corte prevalece.** Se uma instrução cita como dependência uma tarefa cortada e já aprovada, retire a dependência. Não reutilize o ID de uma tarefa cortada.
7. **Aceite antes de mexer em proteção de dados.** Quando a decisão pede aceite de quem responde pelos dados ou pela arquitetura, não execute sem ele por escrito. Sem o aceite, vale o plano original.
8. **Cite o ID da decisão em cada commit.**
9. **Deploy só pelo Claude, no workflow interno,** com as aprovações que o PRD já exige para implantar e para liberar o uso. Este arquivo não é autorização de deploy.
10. **Se a instrução mandar parar, ou faltar informação, pare e pergunte.** Não complete por conta própria e não vote por ninguém.

## Pendências antes de executar

- **Revisão:** 201 decisões ainda não valem.
- **Aceite por escrito:** DEC-01, DEC-03, DEC-07, TASK-172, TASK-38, TASK-49, TASK-89, TASK-90, TASK-91, TASK-92, TASK-93, TASK-189, TASK-101, TASK-199, TASK-200, TASK-115, TASK-210, TASK-235, TASK-133, TASK-139, TASK-218, TASK-221, TASK-226, TASK-160, TASK-227, TASK-228.
- **Pacote interno da DEC-01:** a lista de avisos que saem e das exceções não está neste repositório, porque ele é público. Ela precisa ir junto com este arquivo.
- **Citam tarefa cortada:** TASK-50 (cita TASK-155); TASK-99 (cita TASK-112); TASK-159 (cita TASK-155). Aplique a regra 6.

## Parte 1: Decisões que valem (1)

Já têm as duas aprovações. Execute quando a parte 2 estiver vazia (regra 2).

### Resumo

| Decisão | O que fazer | Horas | Depende de |
|---|---|---|---|
| DEC-01 | **Manter.** Manter o nível de segurança atual e cortar só o que está repetido | - | - |

### Decisões gerais

#### DEC-01: Manter o nível de segurança atual e cortar só o que está repetido

**Manter**, versão 2.

- **Justificativa:** Decido manter o nível de segurança atual. Mudar agora obrigaria a refazer documentos que já foram revisados. Além disso, a maior parte desse trabalho protege de verdade os dados dos clientes. O que dá para tirar são avisos automáticos repetidos, e isso economiza cerca de 23 horas.
- **O que se perde:** a economia maior que viria de baixar o nível, de até 207 horas.
- **Rever se:** o esforço inviabilizar o prazo, ou se entrarem mais usuários ou dados mais sensíveis.
- **Próximo passo:** fechar a lista do que sai com quem responde pela arquitetura e pelos dados.
- **Instruções:** Se fechada: mantenha o projeto no N3 e não reabra a etapa 01 para mudar o nível. O pacote de exceções fica fora deste repositório e só vale com o aceite registrado de quem responde pela arquitetura e pelos dados. Tarefas que tinham condição DEC-01 só mudam por nova versão própria. Não reduza login, trilha, criptografia nem backup.
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#4); Wagner aprovou (#42).


## Parte 2: Decisões que ainda não valem (201)

**Não execute nada desta parte.** Está aqui para o workflow conhecer o que vem.

### Resumo

| Decisão | O que fazer | Horas | Depende de |
|---|---|---|---|
| DEC-02 | **Simplificar.** Selecionar até 200 notas e confirmar uma vez; a tela envia em partes de até 49, cada uma tudo ou nada | - | - |
| DEC-03 | **Adiar.** Manter as rotinas de limpeza de dados e adiar só as duas que não têm uso nos primeiros 5 anos | - | - |
| DEC-04 | **Manter.** Manter a proteção contra registro em dobro e as duas formas de consulta | - | - |
| DEC-05 | **Simplificar.** Testar no tipo de navegador que a usuária usa, e não em quatro diferentes | - | - |
| DEC-06 | **Nova regra.** Usar um único padrão de endereços internos no sistema e corrigir a lista de tarefas | - | - |
| DEC-07 | **Nova regra.** Manter o banco sem rede privada, registrar a exceção no PRD e usar chave própria nas tabelas | - | DEC-01 |
| DEC-08 | **Manter.** Não refazer agora o documento com a lista de tarefas | - | - |
| DEC-09 | **Nova regra.** Não refazer os documentos do planejamento até as decisões fecharem e o plano estar pronto | - | - |
| DEC-10 | **Nova regra.** Registrar as decisões num único arquivo e montar o plano passo a passo antes de mexer no sistema | - | - |
| TASK-161 | **Simplificar.** Verificar antes só as regras do lugar onde os PDFs ficam guardados | 8 → 2 | TASK-38 |
| TASK-162 | **Manter.** Manter todas as verificações do banco de dados dentro do limite de 4 horas já previsto | 8 → 4 | - |
| TASK-163 | **Manter.** Manter a verificação do registro de quem mexe nos dados antes de montar a infraestrutura | 8 → 4 | - |
| TASK-164 | **Manter.** Manter todas as verificações de permissões e chaves dentro do limite de 4 horas já previsto | 8 → 4 | - |
| TASK-165 | **Manter.** Manter todas as verificações da barreira de entrada do site dentro do limite de 4 horas já previsto | 8 → 4 | - |
| TASK-166 | **Manter.** Manter as três verificações do servidor e da proteção das senhas com teto de 4 horas | 4 | - |
| TASK-167 | **Cortar.** Cortar a verificação separada e conferir o prazo das cópias na tarefa que cria o local delas | 2 → 0 | - |
| TASK-168 | **Cortar.** Cortar a verificação separada de alarmes e conferir preço e níveis de disparo durante a montagem deles | 2 → 0 | - |
| TASK-169 | **Manter.** Manter as verificações do repositório e da guarda segura da credencial com teto de 4 horas | 4 | - |
| TASK-170 | **Manter.** Verificar as oito suposições sobre o banco de testes local antes do trabalho no servidor | 8 → 4 | - |
| TASK-171 | **Cortar.** Spike: serviço de senhas vazadas | 2 → 0 | - |
| TASK-14 | **Manter.** Refazer o guia de montagem do computador de trabalho para a arquitetura atual e montar tudo de novo com ele | 4 | - |
| TASK-15 | **Simplificar.** Fixar no projeto o formato de fim de linha dos roteiros, em 1 hora | 2 → 1 | - |
| TASK-16 | **Manter.** Impedir que senhas e chaves entrem no histórico do projeto ou sejam lidas pelo assistente | 2 | - |
| TASK-17 | **Manter.** Manter o roteiro de checagens com todas as verificações, inclusive as de segurança | 8 | - |
| TASK-52 | **Manter.** Manter as quatro varreduras de segurança obrigatórias antes de aceitar mudanças no código | 4 | - |
| TASK-172 | **Manter.** Manter o registro de quem grava nos dados e resolver antes uma contradição do plano | 4 | - |
| TASK-19 | **Manter.** Conferir se os acessos humanos e do assistente funcionam e quando as chaves vencem | 2 | - |
| TASK-20 | **Cortar.** Cortar a conferência separada da chave do assistente, já coberta por outras tarefas | 2 → 0 | - |
| TASK-21 | **Manter.** Manter os perfis de acesso separados por tipo de passo, com rastro de quem fez cada ação | 4 | - |
| TASK-22 | **Manter.** Manter todos os acessos automáticos e seus limites, com todas as verificações prévias | 8 | - |
| TASK-23 | **Manter.** Manter o registro seguro da infraestrutura, feito só depois das tarefas anteriores e do plano fechado | 4 | - |
| TASK-24 | **Manter.** Manter o teto de permissões das automações do projeto | 4 | - |
| TASK-25 | **Simplificar.** Completar as permissões de quatro papéis, com 5 horas, porque as de dois vêm de outras tarefas | 8 → 5 | - |
| TASK-26 | **Manter.** Manter as travas de acesso do processo automático de publicação como estão no plano | 8 | - |
| TASK-27 | **Manter.** Manter a trilha de auditoria própria do sistema, como está no plano | 4 | - |
| TASK-28 | **Simplificar.** Manter o canal de alertas e o aviso de orçamento, usando a chave criada em outra tarefa | 4 → 3 | - |
| TASK-29 | **Manter.** Manter os registros de segurança com cópia protegida contra apagamento por um ano | 4 | - |
| TASK-30 | **Simplificar.** Manter os dois avisos de segurança da conta, com 2 horas | 4 → 2 | - |
| TASK-31 | **Manter.** Manter os cinco avisos de acesso e permissão até revisão aviso por aviso | 4 | - |
| TASK-173 | **Manter.** Manter a proteção da entrada do sistema e corrigir o número usado no teste | 4 | - |
| TASK-174 | **Manter.** Manter domínio, certificado e a proteção atual da porta de entrada do sistema | 8 | - |
| TASK-34 | **Manter.** Manter as chaves próprias de proteção previstas no plano | 4 | - |
| TASK-175 | **Manter.** Manter as oito tabelas do banco, com a proteção contra nota duplicada e o cadastro de clientes | 8 | - |
| TASK-37 | **Manter.** Manter os seis espaços de guarda de arquivos, todos privados e protegidos | 4 | - |
| TASK-38 | **Cortar.** Tirar do sistema a verificação de vírus dos PDFs, com as outras proteções mantidas | 4 → 0 | DEC-01 |
| TASK-40 | **Manter.** Manter a troca do segredo do sistema por roteiro automático | 4 | - |
| TASK-41 | **Manter.** Manter os quatro lembretes automáticos de segurança e de proteção de dados do sistema | 2 | - |
| TASK-176 | **Cortar.** Cortar a rotina de desfazer baixas, com cada envio de até 49 notas gravado de uma vez | 4 → 0 | DEC-02 |
| TASK-42 | **Manter.** Manter as funções que rodam o sistema, ligadas ao registro de acesso aos dados | 8 | - |
| TASK-43 | **Manter.** Manter a porta de entrada do sistema, com os endereços no padrão decidido e limite de tentativas no login | 8 | - |
| TASK-177 | **Manter.** Manter a cópia de segurança feita antes de qualquer correção manual de dados em produção | 4 | - |
| TASK-45 | **Manter.** Manter um canal único de avisos por e-mail para problemas do sistema | 2 | - |
| TASK-46 | **Manter.** Manter prazo de validade e proteção por chave em todos os registros do sistema, com os prazos já aprovados | 2 | - |
| TASK-47 | **Manter.** Manter todos os alarmes desta tarefa, inclusive o que vigia os lembretes automáticos | 4 | - |
| TASK-48 | **Simplificar.** Ficar só com os avisos do sistema que não se repetem | 8 → 5 | DEC-01 |
| TASK-49 | **Simplificar.** Manter o aviso de senha exposta no registro do sistema, em 1 hora, e tirar só o de vírus | 4 → 1 | TASK-38 |
| TASK-180 | **Simplificar.** Manter os avisos do banco que protegem dados de clientes e tirar só os repetidos | 4 → 3 | DEC-01 |
| TASK-181 | **Manter.** Manter os quatro alertas que avisam de mudanças graves nas partes protegidas do sistema | 4 | - |
| TASK-182 | **Manter.** Manter os seis alarmes de acesso, que fazem parte do nível de segurança atual | 4 | - |
| TASK-50 | **Manter.** Manter antes do lançamento o painel de acompanhamento e as buscas prontas para investigar falhas | 4 | - |
| TASK-51 | **Manter.** Manter a conferência automática de cada mudança no código, sem acesso à nuvem e provando que barra erros | 8 | - |
| TASK-53 | **Manter.** Manter antes do lançamento o aviso semanal de atualizações das peças prontas do sistema | 4 | - |
| TASK-244 | **Manter.** Manter a trava que exige autorização registrada antes de qualquer operação no sistema em uso | 4 | - |
| TASK-54 | **Manter.** Manter o processo de publicação completo, com a autorização dada por escrito e conferida de forma automática | 8 | - |
| TASK-55 | **Manter.** Manter as cinco verificações automáticas que apoiam a publicação e a volta à versão anterior | 4 | - |
| TASK-183 | **Manter.** Manter a tarefa de carga controlada das regras iniciais e de checagem de dados pessoais nos testes | 4 | - |
| TASK-56 | **Manter.** Manter inteiras as proteções do código e a conferência delas a cada entrega | 4 | - |
| TASK-57 | **Manter.** Manter inteira a preparação para voltar versão, com as listas de segurança | 4 | - |
| TASK-58 | **Manter.** Manter inteiro o roteiro de volta de versão, testado e registrado | 4 | - |
| TASK-59 | **Manter.** Manter a tarefa que limita o assistente automático a ler só o necessário para operar o sistema | 4 | - |
| TASK-178 | **Manter.** Manter a tarefa que limita a leitura de diagnóstico do assistente automático no banco de dados | 4 | - |
| TASK-179 | **Manter.** Manter os dois acessos separados e ajustar a tarefa ao plano de segurança e às decisões já fechadas | 4 | - |
| TASK-60 | **Manter.** Estrutura do backend | 4 | - |
| TASK-61 | **Manter.** Escrever o contrato das 24 operações do servidor com as regras já decididas de endereços, consultas e baixa em lote | 4 | TASK-60 |
| TASK-62 | **Manter.** Configuração e segredos | 4 | - |
| TASK-63 | **Manter.** Manter a base de registro de eventos com o escopo atual e 4 horas | 4 | - |
| TASK-64 | **Manter.** Rotas, erros e cabeçalhos de segurança | 4 | - |
| TASK-65 | **Manter.** Criar a verificação de saúde e de versão num único formato, o mesmo que a checagem após cada publicação usa | 2 | TASK-64 |
| TASK-66 | **Manter.** Manter os avisos internos simples, no mesmo programa, com formato único e sem dados pessoais | 4 | - |
| TASK-82 | **Manter.** Manter o disfarce de e-mail e endereço de acesso no banco e a paginação das listas | 4 | - |
| TASK-83 | **Manter.** Manter todos os limites de tentativas e de uso, com 4 horas | 4 | - |
| TASK-184 | **Manter.** Manter a base de gravação que impede notas repetidas, com no máximo 49 notas por envio | 8 | - |
| TASK-194 | **Manter.** Manter a trilha de quem mudou o quê, gravada junto com cada mudança, e a operação interna que disfarça dados | 8 | - |
| TASK-186 | **Manter.** Manter o login com senha e segundo fator, com a checagem de senhas vazadas testada junto | 8 | - |
| TASK-187 | **Manter.** Manter o link de acesso, a troca de senha e o controle de sessão enquanto existir o login próprio | 8 | TASK-186 |
| TASK-86 | **Manter.** Manter a conferência de acesso válido e de conta ativa em cada ação feita no sistema | 4 | - |
| TASK-87 | **Manter.** Manter a proteção contra registro em dobro | 4 | - |
| TASK-188 | **Cortar.** Gravar cada envio da baixa de uma só vez, com até 49 notas, e tirar a rotina que desfaz lotes parados | 8 → 0 | DEC-02 |
| TASK-89 | **Cortar.** Cortar o aviso de bloqueios em massa, porque o bloqueio da conta da usuária já tem aviso próprio | 2 → 0 | DEC-01 |
| TASK-90 | **Cortar.** Cortar o aviso de acessos negados, que já ficam gravados no registro de segurança | 2 → 0 | DEC-01 |
| TASK-91 | **Cortar.** Cortar o sinal de falha nos serviços de apoio, com o aviso e os testes que dependiam dele | 4 → 0 | DEC-01 |
| TASK-92 | **Cortar.** Cortar o sinal de serviço indisponível, porque o aviso geral de erros já cobre esse caso | 2 → 0 | DEC-01 |
| TASK-93 | **Cortar.** Cortar o aviso de falha do limite por usuária e manter os limites | 2 → 0 | DEC-01 |
| TASK-94 | **Simplificar.** Manter o sinal de falha no histórico de alterações, feito junto com outros quatro, em 1 hora | 2 → 1 | - |
| TASK-95 | **Simplificar.** Manter o aviso de importação parada no meio, feito junto com outros quatro sinais, em 1 hora | 2 → 1 | - |
| TASK-189 | **Simplificar.** Manter só os dois avisos que mostram algo fora do normal na conta da usuária | 4 → 2 | DEC-01 |
| TASK-190 | **Simplificar.** Manter o aviso de falha no registro de segurança, feito junto com outros quatro sinais, em 1 hora | 2 → 1 | - |
| TASK-191 | **Simplificar.** Manter o aviso de consulta anormal de notas, feito junto com outros quatro sinais, em 1 hora | 2 → 1 | - |
| TASK-192 | **Simplificar.** Manter o aviso de acesso fora do caminho normal, feito junto com outros quatro sinais, em 1 hora | 2 → 1 | - |
| TASK-97 | **Manter.** Manter o cálculo da data de vencimento das notas e o cadastro das regras de vencimento | 4 | - |
| TASK-98 | **Manter.** Manter o registro de notas com proteção contra registro em dobro e no padrão único de endereços | 8 | - |
| TASK-99 | **Manter.** Manter antes do lançamento a contagem do prazo de guarda a cada mudança de nota | 4 | - |
| TASK-100 | **Manter.** Manter a importação da planilha de notas, com proteção contra envio em dobro, para o histórico e o uso mensal | 8 | - |
| TASK-101 | **Simplificar.** Enviar PDF com checagem do tipo e do tamanho, sem esperar a verificação de vírus | 8 → 5 | TASK-38 |
| TASK-102 | **Manter.** Manter registrar e desfazer pagamento, ligado à proteção contra registro em dobro | 4 | - |
| TASK-103 | **Simplificar.** Dar baixa em até 49 notas por envio, tudo ou nada, mantendo a proteção contra envio repetido | 8 → 4 | - |
| TASK-104 | **Manter.** Manter cancelar nota, ligado à proteção contra registro em dobro | 4 | - |
| TASK-105 | **Manter.** Manter editar nota, ligado à proteção contra registro em dobro | 4 | - |
| TASK-106 | **Manter.** Consultar notas e total em aberto | 8 | - |
| TASK-193 | **Manter.** Manter a consulta de notas que guarda dados pessoais fora do endereço, com 4 horas | 4 | - |
| TASK-107 | **Manter.** Manter detalhe, histórico e download da nota, com a regra do download seguindo a TASK-38 | 4 | - |
| TASK-245 | **Manter.** Manter a lista curta de destinos externos que o sistema pode chamar | 4 | - |
| TASK-195 | **Manter.** Manter a entrega do site da usuária, com proteções do navegador e página do link de acesso | 4 | - |
| TASK-196 | **Manter.** Manter o roteiro que cria a conta da usuária e gera o link de primeiro acesso | 4 | TASK-82 |
| TASK-197 | **Manter.** Manter o roteiro de desativar conta com todas as travas de segurança atuais | 4 | - |
| TASK-198 | **Manter.** Manter antes do lançamento o roteiro manual de anonimização de cliente | 4 | - |
| TASK-199 | **Adiar.** Adiar para depois do primeiro lançamento o roteiro que esconde os dados da conta da usuária | 4 | DEC-03 |
| TASK-200 | **Adiar.** Adiar para depois do primeiro lançamento o roteiro que apaga registros antigos do histórico de operações | 4 | DEC-03 |
| TASK-201 | **Manter.** Manter antes do lançamento o roteiro que registra pedidos de titulares não atendidos | 4 | - |
| TASK-202 | **Manter.** Manter o roteiro que entrega ao cliente os dados dele, completo e sem esperar outra decisão | 4 | - |
| TASK-203 | **Manter.** Manter antes do lançamento o roteiro de troca de emergência da chave que protege dados pessoais | 4 | - |
| TASK-204 | **Manter.** Manter a carga de dados com cópia de segurança antes e trava contra repetir a mesma carga | 4 | - |
| TASK-205 | **Manter.** Manter a limpeza dos dados de teste antes da carga real, só com a trava de produção ativa | 4 | TASK-244 |
| TASK-206 | **Manter.** Manter o roteiro automático que confere o banco após uma restauração, feito junto com o manual | 4 | - |
| TASK-207 | **Manter.** Manter a base dos testes de integração com o escopo e as 8 horas atuais | 8 | - |
| TASK-108 | **Manter.** Teste de contrato da API | 4 | - |
| TASK-110 | **Manter.** Manter os roteiros de teste com a conferência automática de cada caso previsto, em 4 horas | 4 | - |
| TASK-111 | **Manter.** Manter os dados de teste com as 3 contas, as 8 notas e as 8 horas atuais | 8 | - |
| TASK-112 | **Cortar.** Cortar a tarefa separada de testes das regras de negócio, porque os casos já estão em outras tarefas | 4 → 0 | TASK-211 |
| TASK-113 | **Manter.** Manter os testes de entrada no sistema e de sessão, com até 8 horas | 8 | - |
| TASK-114 | **Simplificar.** Escrever os testes de registro, edição e pagamento junto com o código e usar esta tarefa só para conferir | 8 → 2 | DEC-02, DEC-06 |
| TASK-115 | **Simplificar.** Escrever os testes de importação e de PDF junto com o código e usar esta tarefa só para conferir | 8 → 2 | - |
| TASK-116 | **Simplificar.** Escrever os testes de consulta e histórico junto com o código e deixar aqui a conferência e cinco casos | 4 → 2 | - |
| TASK-117 | **Manter.** Manter as tabelas de erro completas e a ligação com a proteção contra registro em dobro | 4 | - |
| TASK-118 | **Manter.** Manter o teste dos eventos internos que gravam o histórico das notas e o prazo de guarda | 4 | - |
| TASK-208 | **Manter.** Manter completos os testes de gravação e busca de dados, com 8 horas | 8 | - |
| TASK-209 | **Manter.** Testar falhas de todos os serviços externos em uso, sem a parte do alarme que saiu, com 4 horas | 4 | DEC-01, TASK-91 |
| TASK-210 | **Manter.** Testar os roteiros de dados pessoais que entram no lançamento e deixar os outros testes com os dois adiados | 8 | - |
| TASK-211 | **Manter.** Testar a baixa em envios de até 49 notas (ou 48) e manter todos os testes de falhas e envios repetidos | 8 | DEC-02, DEC-04 |
| TASK-212 | **Simplificar.** Tirar os 28 testes repetidos de mudança de situação e manter os 20 que só existem aqui | 8 → 4 | - |
| TASK-121 | **Manter.** Manter a verificação de segurança do acesso e da privacidade dos registros, com 4 horas e as mesmas ligações | 4 | - |
| TASK-233 | **Manter.** Manter o teste que confere a troca segura de segredos do sistema | 4 | - |
| TASK-234 | **Manter.** Manter a checagem de permissões em contas antes de o sistema ir ao ar | 2 | - |
| TASK-235 | **Cortar.** Cortar o teste de download com antivírus, junto com a verificação de vírus | 4 → 0 | TASK-38 |
| TASK-122 | **Manter.** Manter a conferência automática após cada subida de versão com as 12 verificações atuais | 4 | - |
| TASK-123 | **Manter.** Manter o roteiro de subida local do sistema como tarefa própria, na fase de testes do servidor, com 4 horas | 4 | - |
| TASK-124 | **Cortar.** Cortar a rodada extra de testes por chamadas, após provar que cada caso já tem outro teste | 4 → 0 | - |
| TASK-125 | **Manter.** Estrutura das telas | 4 | - |
| TASK-126 | **Manter.** Fazer a ligação das telas com o servidor mantendo a proteção contra envio em dobro | 4 | - |
| TASK-127 | **Manter.** Mensagens e acessibilidade | 4 | - |
| TASK-128 | **Manter.** Tela de login | 8 | - |
| TASK-213 | **Manter.** Tela de primeiro acesso | 8 | - |
| TASK-214 | **Manter.** Manter a tela para a usuária trocar a senha e gerar códigos de reserva sem depender do desenvolvedor | 4 | DEC-06 |
| TASK-129 | **Manter.** Tela de regra de vencimento | 4 | - |
| TASK-130 | **Manter.** Formulário de nota | 4 | - |
| TASK-131 | **Manter.** Tela de importação | 4 | - |
| TASK-132 | **Manter.** Tela de consulta | 4 | - |
| TASK-133 | **Manter.** Manter a tela de detalhe da nota, com envio e download do arquivo | 8 | - |
| TASK-134 | **Manter.** Manter as ações de pagar, desfazer pagamento feito por engano e cancelar uma nota por vez | 4 | - |
| TASK-135 | **Simplificar.** Tela de baixa: selecionar até 200 notas, confirmar uma vez e enviar em partes de até 49 | 4 | DEC-02 |
| TASK-136 | **Manter.** Manter a tela de edição da nota, com as regras que protegem os dados | 4 | - |
| TASK-137 | **Simplificar.** Preparar os testes de tela em um só tipo de navegador, com a base comum inteira | 8 → 6 | DEC-05 |
| TASK-138 | **Manter.** Testar na tela a entrada no sistema e o vencimento, no navegador definido pelas decisões gerais | 4 | DEC-05, DEC-06 |
| TASK-139 | **Manter.** Testar na tela o registro, a importação, o arquivo da nota e a edição, sem o caso da verificação de vírus | 8 | DEC-04, DEC-05, DEC-06 |
| TASK-140 | **Manter.** Testar na tela pagamento, baixa em lote com o novo limite e cancelamento, sem desfazimento automático | 4 | DEC-02, DEC-04, DEC-05, DEC-06 |
| TASK-141 | **Manter.** Testar na tela consulta, filtros e detalhe da nota, no navegador e nos endereços definidos pelas decisões | 4 | DEC-04, DEC-05, DEC-06 |
| TASK-216 | **Manter.** Manter o teste de tela de conta e primeiro acesso completo | 8 | - |
| TASK-217 | **Simplificar.** Manter o teste de tela de conta desativada dentro do teste de login, com 2 horas | 4 → 2 | - |
| TASK-142 | **Manter.** Manter completa a verificação de segurança e privacidade das telas | 4 | - |
| TASK-143 | **Manter.** Manter completa a verificação automática de acessibilidade das telas | 4 | - |
| TASK-144 | **Manter.** Manter a tarefa que roda os testes rápidos de tela, até conferir o que depende dela | 4 | - |
| TASK-220 | **Manter.** Manter a conferência completa dos testes de segurança, com 8 horas | 8 | - |
| TASK-145 | **Manter.** Manter o roteiro de testes no sistema real, com autorização, limpeza e volta atrás | 4 | - |
| TASK-146 | **Manter.** Manter a preparação da varredura do sistema no computador local, com 4 horas | 4 | - |
| TASK-147 | **Manter.** Rodar o teste de ataque simulado, tratar falhas graves e repetir o teste na versão que vai ao ar | 4 | - |
| TASK-148 | **Manter.** Manter a bateria de testes de acessos para todos os perfis que existirem no sistema | 4 | - |
| TASK-149 | **Manter.** Manter a ferramenta que testa o disparo real de cada alarme do sistema | 4 | - |
| TASK-150 | **Manter.** Manter completo o teste da porta de entrada do sistema no ar, com 4 horas | 4 | - |
| TASK-151 | **Manter.** Manter o teste de troca de emergência dos segredos no sistema real | 4 | - |
| TASK-152 | **Manter.** Conferir no sistema em uso que os registros não guardam dado pessoal, com todas as travas de segurança | 2 | - |
| TASK-153 | **Cortar.** Cortar a revisão de privacidade separada e juntá-la à aprovação do encarregado de dados | 2 → 0 | TASK-231 |
| TASK-218 | **Manter.** Manter completo o teste de permissões e chaves e incluir a leitura final das permissões | 8 | - |
| TASK-219 | **Simplificar.** Teste de entrada e prazos de guarda: tirar repetições e reunir aqui as leituras da proteção de entrada | 4 | - |
| TASK-221 | **Simplificar.** Testar no sistema real só os alarmes da aplicação que continuam no plano | 8 → 5 | DEC-01 |
| TASK-222 | **Manter.** Manter o teste de todos os alarmes de auditoria, inclusive o dos lembretes automáticos, com 8 horas | 8 | - |
| TASK-223 | **Manter.** Testar todos os alarmes que continuarem ligados e a entrega protegida dos avisos antes de ir ao ar | 4 | - |
| TASK-224 | **Manter.** Manter o teste real de recuperação da cópia de segurança antes de o sistema entrar no ar | 4 | - |
| TASK-225 | **Manter.** Manter a limpeza dos dados de teste antes de carregar as notas reais, como última etapa dos testes | 2 | - |
| TASK-226 | **Simplificar.** Fazer a conferência final sem repetir leituras que outras duas tarefas já fazem | 8 → 6 | TASK-218, TASK-219 |
| TASK-160 | **Simplificar.** Conferir no sistema no ar só o que nenhuma outra tarefa prova, com 2 horas | 4 → 2 | - |
| TASK-246 | **Manter.** Fazer o inventário de dados pessoais e fornecedores, conferido contra o programa | 4 | - |
| TASK-154 | **Cortar.** Cortar a tarefa separada do mapa de contas técnicas, que já está na especificação e no roteiro | 2 → 0 | - |
| TASK-155 | **Cortar.** Cortar a tarefa de indicar a conta técnica em cada passo, porque o gerador de roteiros já faz isso | 2 → 0 | - |
| TASK-156 | **Manter.** Manter completo o roteiro de atendimento a pedidos de clientes sobre seus dados | 4 | - |
| TASK-157 | **Manter.** Fazer o guia de resposta a vazamento de dados, com o bloqueio de acessos já emitidos escrito nele | 4 | - |
| TASK-227 | **Manter.** Manter o guia das rotinas do administrador e anotar nele o prazo dos dois roteiros adiados | 4 | - |
| TASK-228 | **Cortar.** Juntar ao roteiro de incidente o passo de cortar acessos de conta comprometida, com teste simulado | 2 → 0 | DEC-01, TASK-157 |
| TASK-229 | **Manter.** Manter o roteiro de renovação e troca do certificado que protege a entrada do sistema | 2 | - |
| TASK-230 | **Manter.** Fazer um guia curto de restauração do banco que usa o roteiro automático de conferência | 2 | - |
| TASK-231 | **Manter.** Manter a base legal do fornecedor de rede e juntar aqui a revisão da lista de dados pessoais | 2 | - |
| TASK-159 | **Manter.** Manter um roteiro curto para investigar falhas no ambiente local | 4 | - |

### Decisões gerais

#### DEC-02: Selecionar até 200 notas e confirmar uma vez; a tela envia em partes de até 49, cada uma tudo ou nada

**Simplificar**, versão 3.

- **Justificativa:** Decido manter a baixa de até 200 notas numa única confirmação, como pede o requisito do produto, e deixar a tela dividir em partes de até 49. É o máximo que o sistema grava de uma só vez com segurança. Minha versão anterior limitava a usuária a 49 notas por vez e contrariava esse requisito. Com a divisão feita pela tela, ela não perde a operação única, e a rotina de desfazer continua fora.
- **O que se perde:** a garantia de que as 200 notas entram todas ou nenhuma; ela passa a valer para cada parte de até 49.
- **Rever se:** o volume passar de umas 300 notas por mês, ou a baixa de 200 notas demorar demais na tela.
- **Próximo passo:** medir o tempo da baixa de 200 notas e alinhar a regra de negócio da baixa.
- **Instruções:** Se fechada: mantenha no RF-96 a seleção de até 200 notas, com uma data e uma confirmação. Defina o limite por envio como (100 − itens fixos) ÷ 2, que dá 49, ou 48 se a checagem de conta ativa entrar na gravação. O servidor grava cada envio numa única transação e recusa acima desse limite. A tela divide a seleção, envia uma parte por vez, cada uma com a própria chave contra envio repetido, mostra o andamento e para na primeira falha, com a lista do que entrou e do que faltou. Falha sem resposta: repita a mesma parte com a mesma chave. Mude a BR-32: tudo ou nada por envio, e não na seleção inteira. Retire o controle de lote, a reversão, a rotina por minuto e seus testes. Meça 200 notas em 5 envios contra a meta de 1 segundo do RF-96; se não couber, pare e leve aos decisores, sem mudar a meta por conta própria.
- **Aprovação:** Ichiro aprovou (#29); Wagner ainda não votou.

#### DEC-03: Manter as rotinas de limpeza de dados e adiar só as duas que não têm uso nos primeiros 5 anos

**Adiar**, versão 3.

- **Justificativa:** Decido manter as rotinas de limpeza e adiar só duas. Antes eu mantive todas porque não sabia a idade das notas antigas. Conferindo as regras, vi que essas duas não dependem da data da nota. Elas contam 5 anos a partir de datas do próprio sistema, então não teriam nada para fazer até lá. Mantenho as de cliente, porque alguém pode pedir seus dados desde o primeiro dia.
- **O que se perde:** Ter as duas rotinas prontas desde o início. Ninguém deixa de ser atendido.
- **Rever se:** O encarregado de dados não aceitar o adiamento, o prazo de 5 anos mudar, ou o sistema receber contas ou registros com data anterior ao lançamento.
- **Próximo passo:** Pedir o aceite do encarregado de dados por escrito.
- **Instruções:** Se fechada, e só com o aceite do encarregado de dados por escrito: adie TASK-199 e TASK-200 para depois do primeiro deploy, com prazo final de 4 anos após a data dele. Sem o aceite, mantenha as duas no lançamento, como no plano original, e avise os decisores. Mantenha no lançamento TASK-99, TASK-156, TASK-198, TASK-201, TASK-202 e TASK-203, sem mudança. Não mude os prazos de guarda nem os requisitos do PRD: a seção 7.2.2 continua valendo, e o adiamento fica registrado ao lado dela. Não troque os roteiros manuais por rotina automática. Pronto quando o aceite e a data limite estão registrados, e TASK-210 e TASK-227 seguem as versões novas.
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#41); Wagner ainda não votou.

#### DEC-04: Manter a proteção contra registro em dobro e as duas formas de consulta

**Manter**, versão 2.

- **Justificativa:** Decido manter essa proteção. Ela evita que uma nota seja importada ou baixada duas vezes quando a conexão falha no meio do caminho. Não existe hoje outro mecanismo no plano que faça esse papel nessas duas operações.
- **O que se perde:** uma simplificação possível, já que continuam duas formas de fazer a mesma consulta.
- **Rever se:** surgir um jeito mais simples de dar a mesma proteção.
- **Próximo passo:** avaliar, em separado, usar essa proteção só na importação e na baixa.
- **Instruções:** Se fechada: não remova Idempotency-Key nem a tabela de idempotência, e mantenha as duas rotas de consulta de notas. Não altere contrato, coleção de testes nem cliente da tela por causa desta decisão. Restringir a chave à importação e à baixa em lote exige um parecer próprio.
- **Aprovação:** Ichiro aprovou (#4); Wagner ainda não votou.

#### DEC-05: Testar no tipo de navegador que a usuária usa, e não em quatro diferentes

**Simplificar**, versão 2.

- **Justificativa:** Decido testar só no tipo de navegador que a usuária usa. Ela é a única pessoa no sistema e usa o Brave, no Windows, que tem a mesma base do Chrome. Repetir cada teste em quatro navegadores daria trabalho sem proteger ninguém. Como o Brave bloqueia alguns recursos por conta própria, o acesso e o envio de arquivos serão conferidos nele antes de liberar o sistema.
- **O que se perde:** a garantia de que o sistema funciona igual no Firefox e no Safari.
- **Rever se:** ela trocar de navegador ou de computador, ou se entrarem outras pessoas.
- **Próximo passo:** incluir a conferência no Brave na lista do que é feito antes de liberar o sistema.
- **Instruções:** Se fechada: ajuste o requisito 7.7 do PRD para o Brave no Windows, em desktop a partir de 1280 px. Na TASK-137, configure o Playwright só com Chromium; o Brave não é um navegador oficial do Playwright. Retire msedge, firefox e webkit do TC-636 e a conferência manual no Safari (T39), e atualize o risco residual ligado a ela. Crie uma conferência manual no Brave real, com os escudos no padrão, antes da liberação do uso e quando mudar sessão, cookies, política de conteúdo, envio ou download: login, envio de PDF, gravação e download. Antes de editar, confira se algum padrão do projeto exige vários navegadores; se exigir, pare e avise os decisores.
- **Aprovação:** Ichiro aprovou (#5); Wagner ainda não votou.

#### DEC-06: Usar um único padrão de endereços internos no sistema e corrigir a lista de tarefas

**Nova regra**, versão 2.

- **Justificativa:** Decido corrigir a lista de tarefas para seguir o mesmo padrão dos outros documentos. São 24 correções de texto. O caminho contrário exigiria mudar cerca de 1.680 trechos dos testes.
- **O que se perde:** nada para quem usa o sistema.
- **Rever se:** aparecer programa já feito com o padrão antigo.
- **Próximo passo:** confirmar com o desenvolvedor que nada foi programado com o padrão antigo.
- **Instruções:** Se fechada: (1) Confirme com quem decidiu se há código da etapa 10 em outro repositório ou branch. Se houver e ele usar o caminho antigo, inclua no escopo. (2) Em docs/specs/09-task-breakdown/draft_task_backlog.md, troque /api/notas por /api/v1/notas (20 trechos) e /api/regras-vencimento por /api/v1/regras-vencimento (4 trechos, TASK-97). Não mexa em /api/auth/*. (3) Em docs/specs/07-api-specs/draft_api_contracts.md, tire 'decisão proposta' da linha 'Nomenclatura dos recursos' e marque como resolvida a questão do §8 sobre /api/auth/*. (4) Não edite à mão output_*.md nem rastreabilidade.*. Gere de novo com o script de consolidação das etapas 09 e 07, rodando antes em modo de simulação, e depois com o script de rastreabilidade. Confira que o diff só muda rotas e a questão fechada. Se for preciso reabrir etapas com custo alto, pare e use o plano B: só a edição dos rascunhos e um aviso à implementação de que valem as etapas 07 e 08. (5) Pronto quando uma busca no repositório inteiro por /api/ que não comece com /api/v1/ nem /api/auth/ só retornar as exceções conhecidas: /api/v4, /api/v2/, /api/rota-inexistente e /api/health. A divergência de health fica para um parecer separado.
- **Aprovação:** Ichiro aprovou (#4); Wagner ainda não votou.

#### DEC-07: Manter o banco sem rede privada, registrar a exceção no PRD e usar chave própria nas tabelas

**Nova regra**, versão 2.

- **Justificativa:** Decido manter o banco sem rede privada e registrar isso no requisito do produto como exceção. A rede privada traria custo fixo para um sistema de uma usuária e cerca de 110 notas por mês. Mas só escrever a exceção não protege nada. Por isso, antes de o sistema entrar no ar, as tabelas passam a usar uma chave de proteção própria, com uso liberado só para quem precisa dos dados.
- **O que se perde:** O banco fica sem isolamento de rede, e a chave traz uma peça a mais para cuidar.
- **Rever se:** o banco mudar, se entrar a emissão de notas, ou se a rede privada se mostrar barata.
- **Próximo passo:** Pedir o aceite de quem responde pelos dados e pela arquitetura, e medir o custo da chave.
- **Instruções:** Só execute se DEC-07 estiver fechada e se quem responde pelos dados e pela arquitetura tiver aceitado a exceção no pacote interno citado na DEC-01, fora deste repositório; peça a Ichiro. Siga o plano de implementação da DEC-10. No PRD, seção 7.2.2, mantenha a linha "Rede" e registre logo abaixo a exceção: banco sem rede privada, com acesso só por identidade, permissão mínima, criptografia em trânsito e chave própria nas tabelas. Gere de novo output e handoff da etapa 01. A TASK-175 e o TC-621 já pedem chave própria: alinhe a eles os documentos das etapas 04, 05 e 06 que dizem outra coisa. A regra da chave só libera o uso às funções e aos papéis que precisam dos dados. Confira também TASK-34, TASK-218 e TASK-224, porque a cópia de segurança e a restauração dependem da chave. Meça custo e horas antes de executar e avise os decisores se passar de 4 horas. A saída para a internet não entra aqui: segue a TASK-245. Pronto quando PRD, arquitetura, tarefas e testes dizem o mesmo, e o TC-621 passa antes da liberação do uso.
- **Depende de:** DEC-01
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#36); Wagner ainda não votou.

#### DEC-08: Não refazer agora o documento com a lista de tarefas

**Manter**, versão 2.

- **Justificativa:** Decido não refazer esse documento agora. Ele já foi atualizado em 22/12/2026, e cada nova versão custa tempo. É melhor fechar primeiro estas decisões e atualizar tudo de uma vez.
- **O que se perde:** nada na prática.
- **Rever se:** surgir um prazo que obrigue a começar a programar antes.
- **Próximo passo:** quando as decisões fecharem, conferir o que muda na lista e atualizar uma única vez.
- **Instruções:** Se fechada: não gere de novo o consolidado da etapa 09 enquanto houver parecer aberto, e não crie handoff para ela, porque a etapa não tem esse entregável. Quando todos os pareceres fecharem, confira o que cada um muda no backlog. Se algo mudar, edite os rascunhos, valide e rode a consolidação uma vez.
- **Aprovação:** Ichiro aprovou (#4); Wagner ainda não votou.

#### DEC-09: Não refazer os documentos do planejamento até as decisões fecharem e o plano estar pronto

**Nova regra**, versão 2.

- **Justificativa:** Decido não refazer os documentos do planejamento por enquanto. A última grande mudança levou a lista de 160 para 192 tarefas, e refazer tudo antes de fechar as decisões repetiria esse trabalho. A espera termina quando as decisões estiverem fechadas e o plano de implementação estiver pronto.
- **O que se perde:** por um tempo, os documentos ficam desatualizados em relação às decisões.
- **Rever se:** surgir um prazo que obrigue a atualizar algum documento antes.
- **Próximo passo:** fechar as decisões que ainda estão abertas.
- **Instruções:** Se fechada: não rode reabertura nem geração das etapas 01 a 09 enquanto houver parecer aberto ou o plano de implementação não estiver pronto. Correção pequena é um ajuste de texto que não reabre etapa, não muda decisão e não regera documento; ela continua permitida. Se um documento divergir de um parecer fechado, vale o parecer. Quando o plano estiver pronto, atualize os documentos só na ordem que ele definir.
- **Aprovação:** Ichiro aprovou (#6); Wagner ainda não votou.

#### DEC-10: Registrar as decisões num único arquivo e montar o plano passo a passo antes de mexer no sistema

**Nova regra**, versão 2.

- **Justificativa:** Decido registrar tudo num único arquivo e montar o plano passo a passo antes de mexer no sistema. Mudar tudo de uma vez seria difícil de conferir. Com um plano em ordem, cada passo é pequeno, tem o motivo anotado e pode ser verificado antes do próximo. Eu cuido do plano, e o Wagner só precisa aprovar as decisões.
- **O que se perde:** um começo mais rápido, porque o plano vem antes da implementação.
- **Rever se:** for preciso começar alguma parte antes de todas as decisões fecharem.
- **Próximo passo:** fechar as decisões e, em seguida, montar o plano.
- **Instruções:** Se fechada: não aplique pareceres direto no ERP. Quando não houver parecer aberto, use DECISOES.md como fonte para elaborar com Ichiro o plano de implementação: passos em ordem, dependências, horas, arquivos afetados, conferência de cada passo e o ID do parecer que o justifica. O plano não vai para este repositório público. Só implemente depois de um sim explícito, a partir da branch dev, seguindo o plano e citando o ID em cada commit.
- **Aprovação:** Ichiro aprovou (#6); Wagner ainda não votou.

### Infra

#### TASK-161: Verificar antes só as regras do lugar onde os PDFs ficam guardados

**Simplificar**, versão 2, 8 → 2 h.

- **Justificativa:** Decido manter uma verificação menor. Ela confere regras de guarda dos PDFs que continuam no plano, como apagar versões antigas e aceitar só o formato certo. Descobrir uma falha nelas mais tarde obrigaria a refazer duas tarefas. A parte da busca de vírus sai, porque decidi tirar essa verificação do sistema.
- **O que se perde:** cerca de 2 horas continuam no plano.
- **Rever se:** essas regras já forem conferidas em outra tarefa.
- **Próximo passo:** reduzir a tarefa às quatro regras que continuam valendo.
- **Instruções:** Só execute se TASK-161 e TASK-38 estiverem fechadas. Reduza a TASK-161 às premissas PP-10, PP-11, PP-13 e PP-43. Na PP-11 e na PP-13, confira só o que não depende da varredura. Retire PP-06, PP-12 e PP-46 e a espera pela Q-09-11. Mantenha a dependência em TASK-37 e TASK-101; em TASK-22, 175 e 235, só se o texto delas usar essas premissas. Horas: 2, dentro do timebox de 4 h. Pronto quando a tarefa cita só as quatro premissas e nenhuma tarefa espera por ela por causa da varredura.
- **Depende de:** TASK-38
- **Aprovação:** Ichiro aprovou (#11); Wagner ainda não votou.

#### TASK-162: Manter todas as verificações do banco de dados dentro do limite de 4 horas já previsto

**Manter**, versão 2, 8 → 4 h.

- **Justificativa:** Decido não aprovar o corte e manter todas as verificações do banco de dados dentro do limite de 4 horas que a tarefa já tem. O corte tirava testes do formato dos dados e da organização das buscas, que podem obrigar a refazer o banco se falharem tarde. Também tirava a checagem da expiração automática de sessões, que ainda está em uso. Frente ao limite já escrito, a economia real seria de 1 hora, e não de 5.
- **O que se perde:** Abro mão de cerca de 1 hora que o corte pouparia, se tudo coubesse em 3 horas.
- **Rever se:** o teste passar de 4 horas com itens menores sobrando, ou se uma premissa falhar.
- **Próximo passo:** Ajustar a estimativa da tarefa para 4 horas quando o plano de implementação for montado.
- **Instruções:** Confira se a cópia do backlog da etapa 09 usada na edição tem o mesmo texto e o mesmo timebox do draft_task_backlog.md; se não tiver, pare e avise. Não corte o escopo da TASK-162: mantenham-se PP-21, 22, 23, 39, PP-65 a 73, PI-01, 02, 03 e 05 e o critério de aceite atual. Troque só a estimativa de G para 4 h, igual ao timebox já escrito. Faça a edição quando o plano de implementação mandar (DEC-10), citando o id desta decisão. Na execução, teste primeiro PP-21, PP-22 e PP-65 a 73; se o timebox acabar com itens sobrando, registre o pendente e traga para decisão. Pronto quando a estimativa diz 4 h e a descrição e o critério de aceite seguem iguais.
- **Aprovação:** Ichiro aprovou (#8); Wagner ainda não votou.

#### TASK-163: Manter a verificação do registro de quem mexe nos dados antes de montar a infraestrutura

**Manter**, versão 3, 8 → 4 h.

- **Justificativa:** Decido manter esta verificação. Ela não serve só a alarmes que saíram. Ela confere o registro de quem mexe nos dados de notas, de clientes e da auditoria, algo que o responsável técnico decidiu manter. A decisão geral de segurança não cortou esta tarefa, então não pode servir de motivo para o corte. Corrijo só a estimativa: o limite já fixado para a tarefa é de quatro horas, não oito.
- **O que se perde:** Não há economia de horas. A estimativa só cai de oito para quatro, que já era o limite da tarefa.
- **Rever se:** uma decisão formal tirar do plano o registro de quem mexe nos dados, ou se esses pontos forem conferidos em outra tarefa.
- **Próximo passo:** Tirar da tarefa a condição ligada à decisão geral e corrigir a lista das onze tarefas que dependem dela.
- **Instruções:** Mantenha TASK-163 no backlog, sem condição ligada a DEC-01. Escopo: PP-24, PP-41, PP-51, Q-NS-37, PP-48, PP-49, PP-50 e PP-61. Se alguma premissa servir só a tarefas cortadas em DEC-01 (TASK-89 a 93 e 228), retire essa premissa e registre o motivo na tarefa. Mantenha as dependências de TASK-22, 27, 30, 31, 41, 160, 172, 175, 181 e 182, conforme draft_task_dependencies.md. A ligação com a TASK-176 sai quando o corte dela fechar; até lá, conserve. Corrija a estimativa para 4 h, que é o timebox da descrição. Pronto quando TASK-163 não cita DEC-01 como condição, a estimativa é 4 h e as dependências conferem com o arquivo.
- **Aprovação:** Ichiro aprovou (#23); Wagner ainda não votou.

#### TASK-164: Manter todas as verificações de permissões e chaves dentro do limite de 4 horas já previsto

**Manter**, versão 2, 8 → 4 h.

- **Justificativa:** Decido não aprovar o corte e manter todas as verificações de permissões dentro do limite de 4 horas que a tarefa já tem. O corte tirava duas proteções exigidas pelo nível de segurança atual: as regras finas de acesso ao banco e as regras das chaves de criptografia. Outra tarefa depende direto de uma delas. E a tarefa já tinha limite de 4 horas, então o corte não pouparia nenhuma hora.
- **O que se perde:** Nada em horas, porque o limite já era de 4 horas; só a chance de terminar antes sem esses testes.
- **Rever se:** o limite de 4 horas acabar com itens sobrando, ou se uma das regras falhar no teste.
- **Próximo passo:** Ajustar a estimativa da tarefa para 4 horas quando o plano de implementação for montado.
- **Instruções:** Confira se a cópia do backlog da etapa 09 usada na edição tem o mesmo texto e o mesmo timebox do draft_task_backlog.md; se não tiver, pare e avise. Não corte o escopo da TASK-164: mantenham-se PP-27, 28, 42, 45, 53, 56 e 57, o teste negativo de nome de sessão e o limite de 900 s no critério de aceite. Troque só a estimativa de G para 4 h, igual ao timebox já escrito. Faça a edição quando o plano de implementação mandar (DEC-10), citando o id desta decisão. Pronto quando a estimativa diz 4 h e a descrição e o critério de aceite seguem iguais.
- **Aprovação:** Ichiro aprovou (#8); Wagner ainda não votou.

#### TASK-165: Manter todas as verificações da barreira de entrada do site dentro do limite de 4 horas já previsto

**Manter**, versão 2, 8 → 4 h.

- **Justificativa:** Decido não aprovar o corte e manter todas as verificações da barreira de entrada do site, dentro do limite de 4 horas que a tarefa já tem. O corte dependia de uma decisão geral que manteve o nível de segurança e não incluiu esta tarefa entre os cortes. O texto também deixava em dúvida a proteção que impede chegar ao servidor por fora do caminho previsto. A economia real seria de 1 hora.
- **O que se perde:** Abro mão de cerca de 1 hora que o corte pouparia, se tudo coubesse em 3 horas.
- **Rever se:** o limite de 4 horas acabar com itens sobrando, ou se uma das proteções falhar no teste.
- **Próximo passo:** Ajustar a estimativa da tarefa para 4 horas quando o plano de implementação for montado.
- **Instruções:** Confira se a cópia do backlog da etapa 09 usada na edição tem o mesmo texto e o mesmo timebox do draft_task_backlog.md; se não tiver, pare e avise. Não corte o escopo da TASK-165: mantenham-se PP-17, 18, 19, 26, 38 e 44 e o critério de aceite atual, inclusive a recusa da origem direta. Troque só a estimativa de G para 4 h, igual ao timebox já escrito. Faça a edição quando o plano de implementação mandar (DEC-10), citando o id desta decisão. Na execução, teste primeiro PP-18. Pronto quando a estimativa diz 4 h e a descrição e o critério de aceite seguem iguais.
- **Aprovação:** Ichiro aprovou (#8); Wagner ainda não votou.

#### TASK-166: Manter as três verificações do servidor e da proteção das senhas com teto de 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido não aprovar o corte e manter as três verificações da tarefa no limite de 4 horas que ela já tem. A tarefa só tem três itens, e o texto do corte não diz qual sai. Também resumia o teste da senha a 'funciona ou não', quando o que importa é rodar rápido e sem faltar memória. Como 4 horas é teto, terminar em 2 continua possível sem reescrever nada.
- **O que se perde:** Nada de fato: se tudo couber em 2 horas, a tarefa termina em 2 horas mesmo com o teto de 4.
- **Rever se:** o teste da senha passar do tempo ou da memória previstos, ou se faltar cota na conta.
- **Próximo passo:** Manter a tarefa como está no plano e executar começando pelo teste da senha.
- **Instruções:** Não edite a TASK-166 no backlog da etapa 09: mantenham-se PP-05, PP-25 e PP-37, a estimativa M, o timebox de 4 h e o critério de aceite com os parâmetros completos da PP-25. Não altere o texto da tarefa. Na execução, teste primeiro PP-25 e encerre ao fechar as três premissas. Pronto quando DECISOES.md registra que a TASK-166 segue sem mudança.
- **Aprovação:** Ichiro aprovou (#8); Wagner ainda não votou.

#### TASK-167: Cortar a verificação separada e conferir o prazo das cópias na tarefa que cria o local delas

**Cortar**, versão 2, 2 → 0 h.

- **Justificativa:** Decido cortar esta verificação separada, mas pelo motivo certo. Ela não confere a recuperação contínua do banco, que já é verificada em outra tarefa. Ela confere se a cópia feita antes de ajustes em massa nos dados é apagada no prazo certo. Essa cópia segue no plano. Por isso, essa conferência passa para a tarefa que cria o local das cópias, em vez de sumir.
- **O que se perde:** Se a regra de prazo falhar, isso aparece na montagem do local das cópias, e não antes dela.
- **Rever se:** a regra de prazo falhar na montagem, ou se for decidido que a cópia antes de ajustes em massa não é mais necessária.
- **Próximo passo:** Remover a verificação separada e pôr a conferência do prazo nos critérios da tarefa que cria o local das cópias.
- **Instruções:** Remova TASK-167 do backlog e risque o ID, sem reutilizá-lo. Antes, mova a verificação da PP-40 (regra de ciclo de vida de 14 dias do cofre para o backup sob demanda) para o critério de aceite da TASK-177. Retire a dependência de TASK-22, TASK-175 e TASK-177. Não mexa na TASK-162: a verificação do PITR segue lá. Horas: de 2 para 0. Pronto quando TASK-177 cita a PP-40 no critério de aceite, nenhuma tarefa ativa depende de TASK-167 e nenhum teste ou documento a cita como obrigatória.
- **Aprovação:** Ichiro aprovou (#8); Wagner ainda não votou.

#### TASK-168: Cortar a verificação separada de alarmes e conferir preço e níveis de disparo durante a montagem deles

**Cortar**, versão 2, 2 → 0 h.

- **Justificativa:** Decido cortar esta verificação separada. Conferi a conta: mesmo no pior caso, e com mais alarmes do que restaram, o custo fica abaixo do orçamento. Mas a tarefa também define o nível em que cada alarme dispara, e isso não pode sumir. Por isso, a conferência do preço e o ajuste desses níveis passam para as tarefas que montam os alarmes.
- **O que se perde:** O ajuste dos níveis de disparo acontece durante a montagem dos alarmes, não antes dela.
- **Rever se:** a nova conta de custo passar perto do orçamento, ou se o ajuste dos níveis exigir mudar o desenho dos alarmes.
- **Próximo passo:** Remover a verificação separada e pôr a conferência do preço e o ajuste dos níveis nas tarefas que montam os alarmes.
- **Instruções:** Remova TASK-168 do backlog e risque o ID, sem reutilizá-lo. Antes, ponha a PP-63 no critério de aceite da TASK-47: conferir na tabela de preços oficial o custo do alarme com expressão. Ponha a PP-64 (calibrar limiares de A-51 a A-58 e A-62 a A-65 pelo consumo de leitura) no critério de aceite da tarefa que cria cada um desses alarmes, se ele continuar no plano depois de DEC-01. Refaça a contagem de alarmes e métricas depois de DEC-01 e confirme que o custo mensal fica abaixo do orçamento A-14. Retire a dependência de TASK-47, TASK-48 e TASK-180. Horas: de 2 para 0. Pronto quando PP-63 e PP-64 estão nos critérios das tarefas que montam os alarmes, a conta nova está registrada e nenhuma tarefa ativa depende de TASK-168.
- **Aprovação:** Ichiro aprovou (#8); Wagner ainda não votou.

#### TASK-169: Manter as verificações do repositório e da guarda segura da credencial com teto de 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido não aprovar o corte e manter todas as verificações da tarefa no limite de 4 horas que ela já tem. O corte tirava a conferência de que a credencial do desenvolvedor fica guardada de forma segura no computador dele. Nenhum teste do sistema pega isso depois. Também tirava travas contra atualizações de dependências sem conferência, sem dizer quem as testa.
- **O que se perde:** Abro mão de até 2 horas que o corte pouparia, se o resto coubesse nesse tempo.
- **Rever se:** ficar confirmado que o computador do desenvolvedor já foi conferido fora do projeto.
- **Próximo passo:** Manter a tarefa como está no plano e executar começando pela guarda segura da credencial.
- **Instruções:** Não edite a TASK-169 no backlog da etapa 09: mantenham-se PP-29, 52, 58, 59 e 62, a estimativa M, o timebox de 4 h e o critério de aceite atual. Não altere o texto da tarefa. Na execução, teste primeiro PP-59 e PP-52. Pronto quando DECISOES.md registra que a TASK-169 segue sem mudança.
- **Aprovação:** Ichiro aprovou (#8); Wagner ainda não votou.

#### TASK-170: Verificar as oito suposições sobre o banco de testes local antes do trabalho no servidor

**Manter**, versão 2, 8 → 4 h.

- **Justificativa:** Decido manter a verificação completa das oito suposições sobre o banco de testes local. O plano manda confirmar antes toda suposição ainda não confirmada, e treze testes dependem disso. Três delas tratam de gravar várias notas de uma vez, que é a base da baixa em lote. Descobrir tarde que o banco de testes age diferente do real custa mais do que a verificação. A tarefa já tem um limite de 4 horas.
- **O que se perde:** Deixo de poupar cerca de uma hora nesta tarefa.
- **Rever se:** Quando o registro de resultados mostrar que alguma dessas suposições já foi confirmada antes.
- **Próximo passo:** Conferir no registro de resultados quais suposições já foram confirmadas e tirar só essas da tarefa.
- **Instruções:** Mantenha a tarefa com as oito premissas: PP-30, PP-54, PP-74, PP-75, PP-76, PP-77, PP-78 e PP-79. Se docs/infra/spikes/pp-resultados.md registrar alguma como já verificada, retire só essa e cite o registro. Não altere os casos de teste liberados nem as dependências com TASK-51, TASK-54 e TASK-207. Horas: 4, que é o timebox da descrição, ou menos só se alguma premissa sair por já estar verificada. Pronto quando a tarefa cobre todas as premissas ainda não verificadas e o critério de aceite libera os mesmos casos de teste. O texto da tarefa está no backlog da etapa 09.
- **Aprovação:** Ichiro aprovou (#8); Wagner ainda não votou.

#### TASK-171: Spike: serviço de senhas vazadas

**Cortar**, versão 1, 2 → 0 h.

- **Justificativa:** Decido aprovar o corte. A checagem de senhas vazadas é uma consulta simples a um serviço externo. Só sai do sistema um pedaço pequeno e embaralhado da senha, e há uma lista de reserva interna. Testar essa consulta junto com a tarefa de entrada no sistema custa pouco e não muda o desenho. O parecer esquece uma tarefa dependente, mas a regra de pronto obriga a revisar todas.
- **O que se perde:** A conferência do acesso ao serviço passa para a tarefa de entrada no sistema. Parte do tempo só muda de lugar.
- **Rever se:** o padrão de segurança exigir que a checagem bloqueie quando o serviço cair, ou se o teste falhar na entrada no sistema.
- **Próximo passo:** Remover a verificação separada e conferir o acesso ao serviço como parte da tarefa de entrada no sistema.
- **Instruções:** Remova a tarefa do backlog e risque o ID, sem reutilizá-lo. Motivo: É uma chamada opcional que falha aberta. Testar junto com o login. Horas: de 2 para 0. Antes, retire esta dependência de TASK-186, TASK-187, TASK-246. Pronto quando nenhuma tarefa ativa depende dela e nenhum teste ou documento a cita como obrigatória. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#7); Wagner ainda não votou.

#### TASK-14: Refazer o guia de montagem do computador de trabalho para a arquitetura atual e montar tudo de novo com ele

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa, mas com o texto refeito. O guia de montagem do computador de trabalho ainda descreve o banco de dados antigo, que foi trocado em dezembro. Já existe uma montagem marcada como concluída com esse guia velho. Pelo texto atual, a tarefa poderia ser dada como pronta sem corrigir nada. Por isso exijo um guia novo e uma montagem nova feita com ele.
- **O que se perde:** A montagem já registrada como concluída deixa de valer e terá de ser feita de novo.
- **Rever se:** Quando entrar mais gente no projeto, surgir outro ambiente ou o banco de dados mudar de novo.
- **Próximo passo:** Refazer o guia e montar tudo de novo com ele, quando o plano liberar o início da implementação.
- **Instruções:** Só execute se TASK-14 estiver fechada e se DECISOES.md liberar o início da implementação, pelo fim da pausa ou por um pacote próprio da primeira etapa. O texto da tarefa está no backlog da etapa 09, dentro do repositório do ERP (docs/specs/09-task-breakdown/draft_task_backlog.md). Gere uma revisão nova de passos.yaml e runbook.md com a arquitetura atual. Tire qualquer menção ao banco relacional antigo, inclua o banco local descrito na TASK-14 e alinhe o passo da conta do assistente à conta usada hoje. Ajuste scripts/setup-ambiente.sh se ele divergir. Pronto quando houver uma execução nova, iniciada depois da nova revisão, com situação 'concluida' e passos de instalação na mesma ordem e com os mesmos IDs do script. A execução de 20/11/2026 não vale.
- **Aprovação:** Ichiro aprovou (#14); Wagner ainda não votou.

#### TASK-15: Fixar no projeto o formato de fim de linha dos roteiros, em 1 hora

**Simplificar**, versão 2, 2 → 1 h.

- **Justificativa:** Decido manter a tarefa, com instruções corrigidas e menos horas. Ela cria uma regra de uma linha para que os roteiros do projeto não quebrem em outro computador. A configuração atual protege só a máquina de hoje. O texto antigo mandava buscar a tarefa no lugar errado e ignorava a pausa da implementação. Duas horas é muito para uma mudança desse tamanho.
- **O que se perde:** Quase nada. Perde-se a folga de tempo, que pode faltar se houver arquivos antigos para corrigir.
- **Rever se:** Quando o projeto ganhar novos roteiros ou entrar alguém que trabalhe em outro tipo de computador.
- **Próximo passo:** Fazer a tarefa junto com a proteção da pasta de segredos, quando a implementação for liberada.
- **Instruções:** Só execute se TASK-15 estiver fechada e se DECISOES.md liberar o início da implementação, pelo fim da pausa ou por um pacote próprio da primeira etapa. O texto da tarefa está no backlog da etapa 09, dentro do repositório do ERP (docs/specs/09-task-breakdown/draft_task_backlog.md). Antes, rode 'git ls-files --eol scripts/' e registre o resultado. Crie .gitattributes na raiz com '*.sh text eol=lf' e normalize os arquivos que precisarem. Pode ser feita no mesmo commit da TASK-16. Pronto quando 'git ls-files --eol scripts/' não mostrar nenhum arquivo com crlf.
- **Aprovação:** Ichiro aprovou (#14); Wagner ainda não votou.

#### TASK-16: Impedir que senhas e chaves entrem no histórico do projeto ou sejam lidas pelo assistente

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter a tarefa, com o texto corrigido. Ela impede que senhas e chaves entrem por engano no histórico do projeto. Mas, do jeito que está, a trava que impede o assistente de ler essas senhas não seria guardada no projeto e sumiria numa cópia nova. A regra de pronto também não testa essa trava. A nova versão corrige isso e confere se nada vazou antes.
- **O que se perde:** Nada de proteção. Ganha-se um pouco de trabalho para ajustar a regra que hoje esconde as configurações do assistente.
- **Rever se:** Quando entrar mais gente no projeto ou o trabalho passar a ser feito em outro tipo de computador.
- **Próximo passo:** Fazer a tarefa junto com a regra de fim de linha, quando a implementação for liberada.
- **Instruções:** Só execute se TASK-16 estiver fechada e se DECISOES.md liberar o início da implementação, pelo fim da pausa ou por um pacote próprio da primeira etapa. O texto da tarefa está no backlog da etapa 09, dentro do repositório do ERP (docs/specs/09-task-breakdown/draft_task_backlog.md). Antes, rode o detector de segredos no histórico inteiro e registre o resultado. Inclua no .gitignore a pasta de segredos e a pasta temporária citadas na TASK-16. Troque a regra que ignora a pasta de configurações do assistente por uma que mantenha versionado o arquivo de configurações do projeto. Ponha nesse arquivo a regra de negação de leitura da pasta de segredos. Pronto quando: 'git check-ignore' sai 0 para um arquivo dentro de cada uma das duas pastas; o arquivo de configurações aparece em 'git ls-files'; uma tentativa de leitura da pasta de segredos pelo assistente é negada; e a permissão da pasta é 700 no Linux/WSL ou, em pasta do Windows, fica restrita ao usuário, com o método registrado no runbook.
- **Aprovação:** Ichiro aprovou (#14); Wagner ainda não votou.

#### TASK-17: Manter o roteiro de checagens com todas as verificações, inclusive as de segurança

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter o roteiro de checagens com todas as verificações. A esteira de publicação usa esse mesmo roteiro, e as verificações de segurança que sairiam são exigidas pelo nível de segurança que decidimos manter. Cortar quebraria a esteira ou tiraria proteção sem autorização. O próprio parecer da tarefa de varreduras quer manter uma checagem que este corte retiraria.
- **O que se perde:** Deixo de poupar até quatro horas nesta tarefa.
- **Rever se:** o nível de segurança do projeto mudar, ou a esteira de publicação deixar de usar este roteiro.
- **Próximo passo:** Manter a tarefa como está no plano e fazê-la como segundo passo da fase inicial.
- **Instruções:** Não altere o escopo da TASK-17: mantenha todas as checagens atuais, inclusive as de segurança, dependências, configuração e formato. Horas: 8. Pronto quando a descrição, as horas e o critério de aceite estão iguais aos do plano atual. O texto da tarefa está no backlog da etapa 09.
- **Aprovação:** Ichiro aprovou (#8); Wagner ainda não votou.

#### TASK-52: Manter as quatro varreduras de segurança obrigatórias antes de aceitar mudanças no código

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter as varreduras de segurança como estão no plano. O parecer dependia de baixar o nível de segurança, e a decisão geral manteve o nível e deixou esta tarefa fora dos cortes. As varreduras que sairiam olham código e configuração que continuam existindo. Elas também são exigidas para liberar o sistema para uso. Poupar duas horas não compensa.
- **O que se perde:** Deixo de poupar duas horas nesta tarefa.
- **Rever se:** o nível de segurança do projeto mudar por uma nova decisão geral.
- **Próximo passo:** Manter a tarefa como está no plano, sem reescrever o backlog.
- **Instruções:** Não altere o escopo da TASK-52: mantenha as quatro varreduras e o job de integridade como obrigatórios para aceitar mudanças. Não mexa nas tarefas que dependem dela. Horas: 4. Pronto quando a descrição, as horas e o critério de aceite estão iguais aos do plano atual. O texto da tarefa está no backlog da etapa 09.
- **Aprovação:** Ichiro aprovou (#10); Wagner ainda não votou.

#### TASK-172: Manter o registro de quem grava nos dados e resolver antes uma contradição do plano

**Manter**, versão 3, 4 h.

- **Justificativa:** Mantenho a tarefa, porque ela mostra quem mexeu nos dados por fora do sistema. Mas o plano se contradiz sobre o que ela faz e quando. Não quero escolher sozinho um ponto de arquitetura, então deixo a pergunta escrita e a execução espera a resposta.
- **O que se perde:** Nada do plano. A tarefa só espera uma resposta.
- **Rever se:** Quem responde pela arquitetura aprovar outra proteção equivalente.
- **Próximo passo:** Perguntar a quem responde pela arquitetura qual versão vale.
- **Instruções:** Só execute se TASK-172 estiver fechada com esta versão e se quem responde pela arquitetura tiver respondido, por escrito, a dois pontos. 1) Conteúdo do módulo auditoria-inicial: a ficha pede os eventos de dados do banco; a etapa 05 pede a configuração inicial dos recursos e papéis de auditoria. Vale um, o outro ou os dois? 2) Ordem: o aceite confere a trilha que a TASK-27 cria depois; a TASK-172 espera a TASK-27, ou cria a trilha e a TASK-27 só a completa? Sem as respostas, pare. Não deixe as duas tarefas criarem a mesma trilha. Mantenha 4 horas, as seis dependentes (TASK-37, 40, 42, 160, 175 e 181) e o teste ligado a ela. Se a resposta aumentar o trabalho, avise os decisores antes. Pronto quando a ficha, a etapa 05 e a ordem dizem a mesma coisa e o critério de aceite passa.
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#40); Wagner ainda não votou.

#### TASK-19: Conferir se os acessos humanos e do assistente funcionam e quando as chaves vencem

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter a tarefa, mas com o texto refeito. Ela confere se os acessos humanos e do assistente funcionam antes de qualquer trabalho na nuvem. O texto antigo a justificava como se ela cortasse permissões, mas ela só confere. A regra de pronto também deixava de fora parte do que deve ser conferido. A nova versão passa a cobrir tudo, inclusive o prazo da chave do assistente.
- **O que se perde:** Nada de proteção. Perde-se só o texto antigo, que descrevia outra tarefa.
- **Rever se:** Quando entrar mais gente no projeto ou a conta na nuvem exigir mais separação de acessos.
- **Próximo passo:** Confirmar se a estrutura de acessos na nuvem já foi criada, antes de começar a conferência.
- **Instruções:** Só execute se TASK-19 estiver fechada e se DECISOES.md liberar o início da implementação, pelo fim da pausa ou por um pacote próprio da primeira etapa. O texto da tarefa está no backlog da etapa 09, dentro do repositório do ERP (docs/specs/09-task-breakdown/draft_task_backlog.md). Primeiro confirme se a pilha base de identidades foi aplicada. Se não foi, pare, registre o bloqueio no runbook e não crie identidades. Mantenha o critério de aceite original e acrescente: cada perfil de assistente previsto responde à consulta de identidade com a conta esperada; a chave de acesso do assistente ao repositório tem escopo 'api' e validade registrada; se ela vencer em menos de 30 dias, registre um alerta. Grave o resultado no diretório do runbook de setup local, sem copiar chaves nem números de conta para arquivos públicos.
- **Aprovação:** Ichiro aprovou (#15); Wagner ainda não votou.

#### TASK-20: Cortar a conferência separada da chave do assistente, já coberta por outras tarefas

**Cortar**, versão 2, 2 → 0 h.

- **Justificativa:** Decido cortar a tarefa. Ela confere a chave de acesso do assistente, mas duas outras tarefas já conferem o mesmo. Ela não libera nenhum outro trabalho. A regra de pronto dela nem prova o que promete. A única conferência que faltava, o prazo de validade da chave, passa para a tarefa geral de conferência de acessos. Assim cumpro a regra de cortar só o que está repetido, sem perder proteção.
- **O que se perde:** Some uma conferência separada da chave do assistente. O conteúdo dela continua coberto por duas outras tarefas.
- **Rever se:** uma regra de segurança ou de auditoria exigir essa conferência como tarefa separada.
- **Próximo passo:** Tirar a tarefa do plano e conferir o prazo da chave na tarefa geral de conferência de acessos.
- **Instruções:** Se TASK-20 estiver fechada com esta decisão, não a execute. No backlog da etapa 09, dentro do repositório do ERP (docs/specs/09-task-breakdown/draft_task_backlog.md), marque TASK-20 como cortada por redundância com TASK-19 e TASK-169, com referência à DEC-01. Retire-a do grafo de dependências, onde ela não bloqueia nenhuma tarefa. Confira que PP-52 e PP-59 seguem rastreados para TASK-169 e que a checagem de validade da chave consta no critério da TASK-19. Faça essa mudança no backlog só quando DECISOES.md liberar a correção de documentos.
- **Aprovação:** Ichiro aprovou (#15); Wagner ainda não votou.

#### TASK-21: Manter os perfis de acesso separados por tipo de passo, com rastro de quem fez cada ação

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter os perfis de acesso como estão no plano, um para cada tipo de passo. O parecer dependia de baixar o nível de segurança, e a decisão geral manteve o nível sem cortar esta tarefa. Juntar tudo em dois perfis daria poder demais a um só acesso. O roteiro que deixa rastro de quem fez o quê também fica. Esta tarefa segue alinhada com a de criação dos acessos.
- **O que se perde:** Deixo de poupar duas horas nesta tarefa.
- **Rever se:** o nível de segurança mudar por nova decisão geral, ou se entrar mais gente no projeto.
- **Próximo passo:** Manter a tarefa como está no plano, junto com a tarefa de criação dos acessos.
- **Instruções:** Não altere o escopo da TASK-21: mantenha todos os perfis previstos e o script com nome de sessão rastreável. Mantenha a decisão alinhada com TASK-22. Não mexa nas tarefas que dependem dela. Horas: 4. Pronto quando a descrição, as horas e o critério de aceite estão iguais aos do plano atual. O texto da tarefa está no backlog da etapa 09.
- **Aprovação:** Ichiro aprovou (#9); Wagner ainda não votou.

#### TASK-22: Manter todos os acessos automáticos e seus limites, com todas as verificações prévias

**Manter**, versão 3, 8 h.

- **Justificativa:** Decido manter a criação de todos os acessos automáticos e dos limites que eles têm. O parecer dependia de baixar o nível de segurança, e a decisão geral manteve o nível sem cortar esta tarefa. Nove tarefas usam esses acessos. As três verificações que o parecer mandava desligar seguem ativas e bloqueantes no plano. Esta tarefa fica alinhada com a dos perfis de acesso.
- **O que se perde:** Deixo de poupar quatro horas nesta tarefa.
- **Rever se:** o nível de segurança mudar por nova decisão geral, ou se entrar mais gente no projeto.
- **Próximo passo:** Manter a tarefa e todas as suas ligações como estão no plano, junto com a tarefa dos perfis.
- **Instruções:** Não altere o escopo da TASK-22: mantenha todos os papéis, o provedor de identidade e os dois limites de permissão. Mantenha as dependências com TASK-161, TASK-162, TASK-163, TASK-164, TASK-166, TASK-17, TASK-19, TASK-21, TASK-52 e TASK-56. A ligação com a TASK-167 sai quando o corte dela fechar; até lá, conserve. Mantenha a decisão alinhada com TASK-21. Horas: 8. Pronto quando a descrição, as horas, as dependências e o critério de aceite estão iguais aos do plano atual. O texto da tarefa está no backlog da etapa 09.
- **Aprovação:** Ichiro aprovou (#23); Wagner ainda não votou.

#### TASK-23: Manter o registro seguro da infraestrutura, feito só depois das tarefas anteriores e do plano fechado

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa, mas não com o texto atual. Ela guarda o registro de como a infraestrutura foi montada, e o resto depende disso. O texto atual manda soltar a ligação com a tarefa que impede desligar a auditoria, e eu decidi manter essa tarefa. Ele também manda executar logo, quando as decisões gerais mantêm a execução parada até o plano fechar. A nova versão mantém o trabalho, as ligações e a espera.
- **O que se perde:** Nada no conteúdo da tarefa. Só se perde a pressa: ela espera o plano fechar e as tarefas que vêm antes.
- **Rever se:** o time crescer, se surgirem mais ambientes ou se for aprovado o corte da tarefa das travas de auditoria.
- **Próximo passo:** Esperar o plano de implementação e fazer esta tarefa depois da que protege a auditoria.
- **Instruções:** Só comece quando o plano de implementação da DEC-10 estiver pronto e a lista de tarefas estiver corrigida por ele. Confira que TASK-17, TASK-22 e TASK-24 estão concluídas. Mantenha todas as dependências do mapa, inclusive TASK-24. Execute TASK-23 como está em docs/specs/09-task-breakdown/draft_task_backlog.md. Se outra cópia do texto divergir desse arquivo, pare e pergunte. Pronto quando o critério de aceite desse backlog passa.
- **Aprovação:** Ichiro aprovou (#15); Wagner ainda não votou.

#### TASK-24: Manter o teto de permissões das automações do projeto

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter esta tarefa. Ela cria um teto de permissões para as automações do projeto. Esse teto impede, por exemplo, que uma automação desligue o registro de auditoria, mesmo por erro. Ele é uma das proteções combinadas do plano. O próprio pedido de corte mandava conferir antes com quem administra a conta, e isso não foi feito.
- **O que se perde:** Ficam no plano 4 horas de trabalho que o corte economizaria.
- **Rever se:** quem responde pela arquitetura aprovar outra trava equivalente.
- **Próximo passo:** Seguir com a tarefa como está no plano, com as mesmas dependências e testes.
- **Instruções:** Não remova a TASK-24. Mantenha a estimativa de 4 horas, as seis tarefas dependentes (TASK-23, 25, 26, 148, 179 e 218) e os dois testes ligados a ela, como estão no backlog da etapa 09. Registre no backlog que o pedido de corte foi recusado porque a tarefa protege a auditoria. Pronto quando backlog, mapa de dependências e matriz de rastreabilidade seguem citando a tarefa sem alteração.
- **Aprovação:** Ichiro aprovou (#10); Wagner ainda não votou.

#### TASK-25: Completar as permissões de quatro papéis, com 5 horas, porque as de dois vêm de outras tarefas

**Simplificar**, versão 3, 8 → 5 h.

- **Justificativa:** Decido manter os seis papéis e ajustar as horas. Antes eu disse que uma redução pedia olhar criação e permissões juntas. Olhei: as permissões de dois papéis já são o trabalho de outras duas tarefas. Aqui ficam só as quatro restantes.
- **O que se perde:** A folga de tempo contada duas vezes. Nenhum controle de acesso sai.
- **Rever se:** A quantidade de papéis mudar, ou o tempo real passar de 5 horas.
- **Próximo passo:** Fazer as duas tarefas que entregam as permissões prontas antes desta.
- **Instruções:** Mantenha os seis papéis e as dependentes TASK-148, 149, 150, 151, 152 e 160. As políticas de claude-readonly e de claude-db-prod vêm prontas das TASK-59 e TASK-178: só anexe, sem reescrever. Escreva aqui as dos outros quatro, a partir da tabela de papéis da etapa 05. Não amplie nenhuma permissão além dessa tabela. Confira na ordem do plano se algum passo anterior já usa um papel que só fica completo aqui; se usar, avise os decisores antes de executar. Horas: de 8 para 5. Pronto quando o teste da TASK-148 passa para cada papel.
- **Aprovação:** Ichiro aprovou (#40); Wagner ainda não votou.

#### TASK-26: Manter as travas de acesso do processo automático de publicação como estão no plano

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter as travas de acesso do processo automático de publicação como estão no plano. A proposta corta 'condições extras' sem dizer quais. Elas limitam de onde e por quanto tempo o acesso pode ser usado. A proposta também solta a ligação com a tarefa que impede desligar o registro de auditoria, e essa tarefa segue ativa. Com uma pessoa só, uma senha vazada continua sendo um risco real.
- **O que se perde:** Deixo de economizar até 4 horas de trabalho nesta tarefa.
- **Rever se:** Quando entrar mais gente no projeto, ou surgir proposta que diga exatamente qual trava sai e o que entra no lugar.
- **Próximo passo:** Executar a tarefa como está no plano, mantendo a ligação com a tarefa que protege o registro de auditoria.
- **Instruções:** Mantenha a TASK-26 como está no backlog da etapa 09: todas as condições de confiança dos dois papéis, 8 horas e o critério de aceite atual. Mantenha a dependência de TASK-24. Se TASK-24 sair por outra decisão, não remova a ligação sozinho: registre o conflito para as duas pessoas. Pronto quando a tarefa no backlog estiver igual ao texto atual.
- **Aprovação:** Ichiro aprovou (#15); Wagner ainda não votou.

#### TASK-27: Manter a trilha de auditoria própria do sistema, como está no plano

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a trilha de auditoria própria do sistema, como está no plano. A proposta depende da decisão geral de manter o nível de segurança, mas essa decisão não lista esta tarefa entre os cortes. A ideia de reaproveitar outra trilha já foi analisada e descartada no projeto. A regra pede um registro que nem quem administra consegue editar. Dez tarefas dependem desta.
- **O que se perde:** Deixo de economizar 2 horas nesta tarefa.
- **Rever se:** surgir outra trilha que cumpra formalmente todas as exigências, ou se o volume crescer muito.
- **Próximo passo:** Executar a tarefa como está no plano, mantendo antes dela a verificação técnica já prevista.
- **Instruções:** Mantenha a TASK-27 como está no backlog da etapa 09: trilha própria, 4 horas e critério de aceite atual. Mantenha a dependência de TASK-163. Se TASK-163 sair por outra decisão, não remova a ligação sozinho: registre o conflito para as duas pessoas. Pronto quando a tarefa no backlog estiver igual ao texto atual.
- **Aprovação:** Ichiro aprovou (#15); Wagner ainda não votou.

#### TASK-28: Manter o canal de alertas e o aviso de orçamento, usando a chave criada em outra tarefa

**Simplificar**, versão 3, 4 → 3 h.

- **Justificativa:** Mantenho o canal e o aviso de orçamento. Encontrei um erro no plano: a mesma chave aparece em duas tarefas, e o canal não esperava por ela. Escolho a tarefa das chaves como dona, acerto a ordem e tiro 1 hora daqui.
- **O que se perde:** Nada. A chave continua no plano, em um lugar só.
- **Rever se:** Os alertas gerarem ruído frequente, ou surgir proposta de canal único.
- **Próximo passo:** Colocar a tarefa das chaves antes desta na ordem.
- **Instruções:** Crie o tópico de segurança e o orçamento, com o alarme A-14, como na ficha. Não crie a chave aqui: use a que a TASK-34 cria. Acrescente a dependência da TASK-34; ela só depende das TASK-17, 22, 23 e 164, então não há ciclo. Não mude o escopo da TASK-34 e não crie dependência da TASK-45. Horas: de 4 para 3. Pronto quando o tópico usa a chave da TASK-34, a assinatura está confirmada e o TC-614 continua ligado a esta tarefa.
- **Aprovação:** Ichiro aprovou (#40); Wagner ainda não votou.

#### TASK-29: Manter os registros de segurança com cópia protegida contra apagamento por um ano

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a cópia dos registros de segurança que ninguém consegue apagar antes do prazo. As regras do projeto pedem registro que não pode ser alterado, guardado por um ano. A proposta depende da decisão geral de manter o nível de segurança, que não liberou este corte. O argumento dela fala de alarmes e não trata do risco de alguém com acesso indevido apagar as provas. Cinco tarefas usam o local de guarda criado aqui.
- **O que se perde:** Deixo de economizar 3 horas nesta tarefa.
- **Rever se:** houver desvio formal aprovado, com aval do encarregado de dados e outra barreira real contra apagar os registros.
- **Próximo passo:** Executar a tarefa como está no plano, com a cópia protegida contra apagamento.
- **Instruções:** Mantenha a TASK-29 como está no backlog da etapa 09: grupo de logs de segurança, cópia e armazenamento com retenção protegida, 4 horas e critério de aceite atual. Não altere as tarefas que dependem dela. Pronto quando a tarefa no backlog estiver igual ao texto atual.
- **Aprovação:** Ichiro aprovou (#15); Wagner ainda não votou.

#### TASK-30: Manter os dois avisos de segurança da conta, com 2 horas

**Simplificar**, versão 3, 4 → 2 h.

- **Justificativa:** Mantenho os dois avisos, porque eles mostram uso indevido da conta principal e mudança no registro de auditoria. Reduzo as horas: outras tarefas montam cinco ou seis avisos iguais no tempo que esta reserva para dois.
- **O que se perde:** Só a folga de tempo. Os dois avisos continuam.
- **Rever se:** Quem administra a conta confirmar avisos equivalentes com responsável definido, ou o tempo real passar de 2 horas.
- **Próximo passo:** Montar os dois junto com os outros avisos de auditoria.
- **Instruções:** Mantenha os dois alarmes com o escopo da ficha, as dependências atuais, a dependente TASK-222 e os testes ligados a ela. Se possível, faça junto com a TASK-31, que usa a mesma trilha e o mesmo canal. Horas: de 4 para 2. Pronto quando os dois alarmes estão ativos e os testes deles na TASK-222 continuam apontando para esta tarefa.
- **Aprovação:** Ichiro aprovou (#40); Wagner ainda não votou.

#### TASK-31: Manter os cinco avisos de acesso e permissão até revisão aviso por aviso

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter esta tarefa. Ela cria cinco avisos sobre acessos e permissões. Um deles está marcado como exigido pelo nível de segurança atual. Só um dos cinco repete outro aviso, e cortar todos, junto com a tarefa vizinha, poderia deixar um evento grave sem aviso. Três tarefas dependem desta, e a regra geral de cortar só o que está repetido não a inclui.
- **O que se perde:** Ficam no plano 4 horas de trabalho que o corte economizaria.
- **Rever se:** uma proposta própria mostrar, aviso por aviso, qual repete outro ou só gera barulho, com aval de quem responde pelos padrões.
- **Próximo passo:** Seguir com a tarefa como está no plano e confirmar quem age quando um aviso de segurança chega.
- **Instruções:** Não remova a TASK-31. Mantenha a estimativa de 4 horas, as três tarefas dependentes (TASK-25, 182 e 222), os cinco testes ligados e o critério de aceite da tarefa de regras de segurança que a cita, como estão no backlog da etapa 09. Registre no backlog que o pedido de corte foi recusado porque um aviso é exigido pelo nível de segurança e só um repete outro. Pronto quando backlog, mapa de dependências e matriz de rastreabilidade seguem citando a tarefa sem alteração.
- **Aprovação:** Ichiro aprovou (#10); Wagner ainda não votou.

#### TASK-173: Manter a proteção da entrada do sistema e corrigir o número usado no teste

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a proteção da entrada do sistema, mas não com o texto atual. Ela faz mais do que apontar o endereço: limita tentativas, confere de onde vem o tráfego e protege a conta com uma segunda verificação. O texto atual descreve só o endereço e fala como se fosse cortar algo. E o teste de aceite usa um número diferente da regra de segurança. Vale o da regra, que já está na arquitetura, e o teste é corrigido.
- **O que se perde:** Nada da proteção. Só se perde a pressa: a tarefa espera o plano ficar pronto.
- **Rever se:** houver tentativa de acesso fora do normal, mais usuários, ou se a configuração manual sair do checklist.
- **Próximo passo:** Corrigir o número no teste de aceite, na lista de tarefas.
- **Instruções:** Só comece quando o plano de implementação da DEC-10 estiver pronto e a lista de tarefas estiver corrigida por ele. Antes, corrija o critério de aceite da TASK-173 para usar o limite da regra de limite por endereço descrito na arquitetura e na especificação de segurança de rede, que hoje é diferente. Não mude a regra. Confira também os testes ligados a ela. O responsável técnico executa à mão, pelo checklist: endereço, regra de limite, verificação de origem e segunda verificação na conta. Você só confere o resultado. Pronto quando o critério de aceite corrigido passa.
- **Aprovação:** Ichiro aprovou (#14); Wagner ainda não votou.

#### TASK-174: Manter domínio, certificado e a proteção atual da porta de entrada do sistema

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a proteção atual da porta de entrada do sistema na internet. A proposta troca essa proteção por outra 'mais simples', mas o desenho dela não foi apresentado. Opções simples já foram analisadas e descartadas no projeto. A decisão geral de manter o nível de segurança não liberou esta mudança. A troca ainda exigiria mexer na outra ponta da ligação e em seis tarefas que dependem desta.
- **O que se perde:** Deixo de economizar 4 horas nesta tarefa.
- **Rever se:** houver tentativa de acesso fora do normal, mais usuários, ou proposta com desenho completo de uma proteção equivalente.
- **Próximo passo:** Executar a tarefa como está no plano, junto com a outra ponta da ligação já prevista.
- **Instruções:** Mantenha a TASK-174 como está no backlog da etapa 09: domínio, certificado, autenticação mútua com a borda e acesso direto desligado, 8 horas e critério de aceite atual. Não altere TASK-173 nem as tarefas que dependem de TASK-174. Pronto quando a tarefa no backlog estiver igual ao texto atual.
- **Aprovação:** Ichiro aprovou (#14); Wagner ainda não votou.

#### TASK-34: Manter as chaves próprias de proteção previstas no plano

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter as chaves próprias de proteção como estão no plano. A decisão geral sobre segurança manteve o nível atual e deixou esta tarefa fora dos cortes. As regras desse nível pedem chave própria para os registros e para a auditoria, e o arquiteto confirmou essas chaves. O parecer cita uma chave que não existe na tarefa. E a economia de horas não foi conferida.
- **O que se perde:** Não ganhamos as cerca de 3 horas que o parecer previa. Não consegui confirmar esse número no plano.
- **Rever se:** uma exceção às regras de segurança for aprovada e registrada, ou se uma auditoria pedir outra forma de organizar as chaves.
- **Próximo passo:** Manter a tarefa como está no plano e registrar esta decisão no arquivo de decisões.
- **Instruções:** Só aja se TASK-34 estiver fechada com esta decisão. Não mude escopo, horas, critério de aceite nem dependências da tarefa no backlog da etapa 09. Pronto quando o backlog continuar igual e a decisão estiver registrada.
- **Aprovação:** Ichiro aprovou (#15); Wagner ainda não votou.

#### TASK-175: Manter as oito tabelas do banco, com a proteção contra nota duplicada e o cadastro de clientes

**Manter**, versão 3, 8 h.

- **Justificativa:** Decido manter as oito tabelas do banco. Três das que o parecer corta guardam coisas centrais: a proteção contra lançar a mesma nota duas vezes, a trava usada na manutenção e o cadastro de clientes. Nenhum documento diz para onde isso iria. O próprio texto do parecer defende manter essa proteção. E a decisão que ele cita como condição trata de outro assunto.
- **O que se perde:** Não ganhamos as cerca de 3 horas que o parecer previa. Não consegui confirmar esse número no plano.
- **Rever se:** o banco ou o volume de notas mudarem, ou se um novo desenho mostrar outro lugar seguro para esses dados.
- **Próximo passo:** Manter a tarefa como está no plano e registrar esta decisão no arquivo de decisões.
- **Instruções:** Só aja se TASK-175 estiver fechada com esta decisão. Não mude escopo, horas, critério de aceite nem as dependências de TASK-161, TASK-163 e TASK-172 no backlog da etapa 09. A ligação com a TASK-167 sai quando o corte dela fechar; até lá, conserve. Pronto quando só essa ligação tiver mudado no backlog e a decisão estiver registrada.
- **Aprovação:** Ichiro aprovou (#23); Wagner ainda não votou.

#### TASK-37: Manter os seis espaços de guarda de arquivos, todos privados e protegidos

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter os seis espaços de guarda de arquivos previstos no plano. O parecer deixaria só dois. Os outros quatro guardam o histórico de auditoria, os registros de segurança e a base da própria estrutura. Nenhum documento diz para onde iriam. A decisão geral de segurança não liberou este corte. E o texto do parecer foi copiado de outra tarefa, sem falar do risco real.
- **O que se perde:** Não ganhamos as cerca de 2 horas que o parecer previa. Não consegui confirmar esse número no plano.
- **Rever se:** uma decisão aprovada mostrar que algum desses espaços já existe em outra tarefa ou deixou de ser necessário.
- **Próximo passo:** Manter a tarefa como está no plano e registrar esta decisão no arquivo de decisões.
- **Instruções:** Só aja se TASK-37 estiver fechada com esta decisão. Não mude escopo, horas, critério de aceite nem as dependências de TASK-161 e TASK-172 no backlog da etapa 09. Pronto quando o backlog continuar igual e a decisão estiver registrada.
- **Aprovação:** Ichiro aprovou (#15); Wagner ainda não votou.

#### TASK-38: Tirar do sistema a verificação de vírus dos PDFs, com as outras proteções mantidas

**Cortar**, versão 4, 4 → 0 h.

- **Justificativa:** Decido tirar a verificação de vírus do sistema. Confirmei que o computador da usuária tem antivírus ativo. Só ela envia os PDFs, com acesso em duas etapas. O sistema continua recusando arquivo que não seja PDF e só entrega o arquivo como download.
- **O que se perde:** o sistema deixa de examinar os PDFs em busca de vírus.
- **Rever se:** o computador da usuária deixar de ter antivírus ativo, outra pessoa passar a enviar arquivos ou os PDFs passarem a vir de outra origem.
- **Próximo passo:** ter o aceite de quem responde pelos dados e mudar a regra de liberação do download no mesmo passo.
- **Instruções:** Só execute se TASK-38 estiver fechada e se o pacote interno citado na DEC-01, fora deste repositório, tiver o aceite de quem responde pelos dados e pela arquitetura; peça a Ichiro. Ichiro confirmou em 23/12/2026 que o computador da usuária tem antivírus ativo. Sem o aceite, não execute a TASK-38 nem a parte da varredura nas TASK-49, 101, 107, 115, 161 e 235. Remova a TASK-38 e risque o ID, sem reutilizá-lo. No mesmo passo, troque a regra de liberação do PDF: envio e download deixam de esperar a etiqueta da varredura e passam a depender só da checagem de tipo e tamanho; ajuste BR-25, o contrato da API e a permissão de leitura que exige a etiqueta. Mantenha a checagem do tipo pelo conteúdo e a entrega só como anexo, com teste próprio, porque hoje o TC-566 testa as duas coisas juntas. Revise TASK-49, 101, 107, 108, 115, 160, 211, 218, 226 e 235. Pronto quando um PDF válido é enviado e baixado sem a varredura, um arquivo de outro tipo é recusado e nenhum teste cita a varredura.
- **Depende de:** DEC-01
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#28); Wagner ainda não votou.

#### TASK-40: Manter a troca do segredo do sistema por roteiro automático

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a troca do segredo do sistema por um roteiro automático. As regras do nível de segurança mantido pedem isso. Também pedem uma troca rápida em caso de suspeita de vazamento. Fazer à mão, sem roteiro escrito, cria risco de erro e de derrubar o sistema. A troca se repete a cada três meses, então o trabalho manual não acaba. O texto do parecer foi copiado de outra tarefa.
- **O que se perde:** Não ganhamos as cerca de 2 horas que o parecer previa. Não consegui confirmar esse número no plano.
- **Rever se:** uma exceção às regras de segurança for aprovada, ou se o roteiro automático se mostrar caro demais de manter.
- **Próximo passo:** Manter a tarefa como está no plano e registrar esta decisão no arquivo de decisões.
- **Instruções:** Só aja se TASK-40 estiver fechada com esta decisão. Não mude escopo, horas, critério de aceite nem a dependência de TASK-172 no backlog da etapa 09. Pronto quando o backlog continuar igual e a decisão estiver registrada.
- **Aprovação:** Ichiro aprovou (#16); Wagner ainda não votou.

#### TASK-41: Manter os quatro lembretes automáticos de segurança e de proteção de dados do sistema

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter os quatro lembretes automáticos do sistema. O parecer de corte justifica com outro assunto, a publicação de novas versões, e não fala dos lembretes reais. Um deles é o aviso anual que o responsável pelos dados exigiu ao aceitar a limpeza manual de dados antigos. Os outros avisam da troca periódica de chaves secretas, do vencimento de um certificado e de uma conferência mensal. O custo previsto é zero e a tarefa leva até 2 horas.
- **O que se perde:** Perco a economia de até 2 horas de trabalho.
- **Rever se:** alguém propuser outro jeito de avisar, com aval do responsável pelos dados e sem depender da conta de uma só pessoa.
- **Próximo passo:** manter a tarefa como está no plano.
- **Instruções:** Mantenha a TASK-41 no backlog com 2 h, sem mudar descrição nem prioridade. Não remova a dependência da TASK-231 nem a cobertura da ameaça AM-22. O texto da tarefa está no backlog da etapa 09, no próprio repositório do ERP. Pronto quando DECISOES.md registra TASK-41 como mantida e nenhuma tarefa, teste ou documento foi alterado por esta decisão.
- **Aprovação:** Ichiro aprovou (#10); Wagner ainda não votou.

#### TASK-176: Cortar a rotina de desfazer baixas, com cada envio de até 49 notas gravado de uma vez

**Cortar**, versão 4, 4 → 0 h.

- **Justificativa:** Continuo cortando a rotina que desfaz baixas: com cada envio gravado de uma vez, não há nada para desfazer. Corrijo um erro da versão anterior, que mandava tirar também um alarme e dois testes. Eles cobrem outras partes que continuam no plano.
- **O que se perde:** A volta automática das partes já pagas quando uma parte seguinte falha.
- **Rever se:** O volume passar de umas 300 notas por mês, ou a baixa de 200 notas demorar demais na tela, ou o teste da gravação única falhar.
- **Próximo passo:** Rodar o teste que confirma quantas notas cabem numa gravação.
- **Instruções:** Só execute se TASK-176 estiver fechada com esta versão e DEC-02 também. 1) Rode o teste prático da PP-21: confirme quantos itens cabem numa gravação, contando nota, trilha, o item contra envio duplicado e, se houver, a checagem de conta ativa. Se não couberem 48 notas, pare e reporte. 2) Reescreva a BR-32 com o limite confirmado (49, ou 48 com a checagem), gravação única e sem reversão. O RF-96 mantém a seleção de até 200 notas, como na DEC-02. 3) Leia a TASK-50; se ela precisar da rotina, pare e reporte. Senão, retire a dependência da TASK-176 em TASK-47, 50 e 179. 4) Mantenha o alarme A-42, o TC-612 e o TC-613: eles cobrem os lembretes da TASK-41 e os outros alarmes; tire deles só a citação à rotina. Retire da TASK-179 a permissão e o teste do agendamento da rotina. 5) Na TASK-188, remova o tratamento de lotes parados e os sinais de A-17, A-18 e A-36; avise a TASK-48. 6) Se a importação em lote usar esta rotina, pare e reporte. 7) Revise TC-576 a TC-578. Remova a tarefa e risque o ID, sem reutilizá-lo. Horas: de 4 para 0. Pronto quando nada ativo depende da rotina.
- **Depende de:** DEC-02
- **Aprovação:** Ichiro aprovou (#40); Wagner ainda não votou.

#### TASK-42: Manter as funções que rodam o sistema, ligadas ao registro de acesso aos dados

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter as funções que rodam o sistema, mas não com o texto anterior. Sem elas o sistema não funciona. O texto anterior mandava soltar a ligação com a tarefa que registra quem mexeu nos dados, e eu decidi manter essa tarefa. Ele também mandava executar logo, contra a pausa. A nova versão corrige os dois pontos e faz a ida ao ar esperar a decisão sobre a rede do banco.
- **O que se perde:** Nada do conteúdo. Só se perde a pressa: a tarefa espera o plano ficar pronto.
- **Rever se:** o time crescer, surgirem mais ambientes, ou for aprovado o corte da tarefa de registro de acesso aos dados.
- **Próximo passo:** Esperar o plano de implementação e a decisão sobre a rede do banco.
- **Instruções:** Só comece quando o plano de implementação da DEC-10 estiver pronto e a lista de tarefas estiver corrigida por ele. Mantenha todas as dependências do mapa, inclusive TASK-172. Execute TASK-42 como está em docs/specs/09-task-breakdown/draft_task_backlog.md. Na Fase 0, só validar e planejar; a aplicação fica para a etapa 11. Não libere em produção antes de a DEC-07 e a TASK-245 estarem decididas e de cumprir o que elas exigirem. Pronto quando o critério de aceite desse backlog passa.
- **Aprovação:** Ichiro aprovou (#16); Wagner ainda não votou.

#### TASK-43: Manter a porta de entrada do sistema, com os endereços no padrão decidido e limite de tentativas no login

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a porta de entrada do sistema, mas não com o texto atual. O texto manda executar como está na lista de tarefas, e essa lista ainda usa um padrão de endereços diferente do que já foi decidido. Executar assim garante retrabalho. A lista também deixa de fora o limite de tentativas no login, previsto na regra de segurança. A nova versão exige as duas correções antes de executar.
- **O que se perde:** Nada da tarefa. Só se perde a pressa: ela espera a correção dos endereços na lista e o fechamento do plano.
- **Rever se:** o time crescer, surgirem mais ambientes, ou o padrão de endereços mudar por nova decisão.
- **Próximo passo:** Corrigir os endereços e o limite de login desta tarefa no plano de implementação.
- **Instruções:** Só comece quando o plano de implementação da DEC-10 estiver pronto e a lista de tarefas estiver corrigida por ele. Antes, confirme que TASK-43 no backlog usa /api/v1 para as rotas de negócio e /api/auth/ sem versão para autenticação (DEC-06), e que inclui o limite das rotas de autenticação previsto em AM-30 da especificação de segurança de rede. Se faltar algo, pare e avise. Execute então como está no backlog corrigido. Pronto quando o critério de aceite corrigido passa.
- **Aprovação:** Ichiro aprovou (#16); Wagner ainda não votou.

#### TASK-177: Manter a cópia de segurança feita antes de qualquer correção manual de dados em produção

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a cópia de segurança feita antes de correções manuais de dados. O pedido de corte dizia que a recuperação automática de 14 dias cobre essa cópia, mas o plano trata as duas como proteções separadas. A cópia é exigida antes das rotinas que apagam ou escondem dados pessoais, que não têm volta. Oito tarefas dependem dela, não três. E a justificativa do pedido falava de outro assunto.
- **O que se perde:** Ficam no plano as 4 horas de trabalho que o corte pouparia.
- **Rever se:** as regras de segurança confirmarem que a recuperação automática basta e um teste real provar a restauração em até 24 horas.
- **Próximo passo:** Deixar a tarefa pronta antes da primeira correção manual de dados ou rotina de anonimização em produção.
- **Instruções:** Mantenha a TASK-177 no backlog da etapa 09 com 4 horas e com todas as dependências: TASK-54, 183, 198, 199, 200, 203, 204 e 227. Não altere a cobertura do AM-25, o job de backup do pipeline nem o dados-check.sh. Garanta que a tarefa fique pronta antes do primeiro script de dados ou roteiro de anonimização ou eliminação em produção. Pronto quando backlog, mapa de dependências e matriz AM-25 seguirem com a TASK-177 ativa.
- **Aprovação:** Ichiro aprovou (#9); Wagner ainda não votou.

#### TASK-45: Manter um canal único de avisos por e-mail para problemas do sistema

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter o canal único de avisos por e-mail. Ele é simples, barato e basta para o tamanho do sistema. Não aprovo o texto atual porque ele fala como se estivesse cortando alarmes, quando a tarefa só cria o canal e os alarmes ficam em outra tarefa. Ele também manda executar logo, contra a pausa até o plano fechar. A nova versão diz o que a tarefa faz de verdade.
- **O que se perde:** Nada da tarefa. Só se perde a pressa: ela espera o plano fechar.
- **Rever se:** um problema passar despercebido, o volume crescer muito ou o responsável ficar ausente por longo tempo.
- **Próximo passo:** Fazer a tarefa quando o plano liberar e ajustar as ligações com os alarmes que saírem.
- **Instruções:** Só comece quando o plano de implementação da DEC-10 estiver pronto e a lista de tarefas estiver corrigida por ele. Execute TASK-45 como está em docs/specs/09-task-breakdown/draft_task_backlog.md. Não crie nem altere alarmes aqui; eles ficam em TASK-47. As ligações de TASK-48 com tarefas cortadas pela DEC-01 são tratadas no plano da DEC-10, não nesta tarefa. Pronto quando o critério de aceite desse backlog passa.
- **Aprovação:** Ichiro aprovou (#16); Wagner ainda não votou.

#### TASK-46: Manter prazo de validade e proteção por chave em todos os registros do sistema, com os prazos já aprovados

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter a tarefa, mas com um texto que a descreve de verdade. O texto anterior falava de cortar alarmes, que é outro assunto, e apontava o lugar errado da lista de tarefas. A tarefa real dá prazo de validade e proteção por chave aos registros do sistema. Os prazos estão no documento de requisitos e já têm o aval do encarregado de dados. Custa até 2 horas e evita registros guardados para sempre.
- **O que se perde:** Nada da tarefa se perde. Só se gasta um pouco de tempo para acertar o texto e o critério de aceite.
- **Rever se:** os prazos de guarda exigidos mudarem, se o custo de guardar os registros subir ou se o volume do sistema crescer muito.
- **Próximo passo:** Atualizar a descrição e o critério de aceite da tarefa na lista do projeto.
- **Instruções:** O texto da tarefa está em docs/specs/09-task-breakdown/draft_task_backlog.md. Configure prazo de retenção e criptografia com a chave dedicada de logs em todos os grupos de log do projeto, com os prazos da especificação de infraestrutura (§5) e do PRD 7.2.2. Nenhum grupo pode ficar sem expiração. Corrija a descrição da tarefa: logs de acesso e de segurança guardam IP completo por finalidade de segurança, e logs de aplicação guardam IP truncado. Pronto quando nenhum grupo do projeto fica sem retenção, cada grupo tem o prazo da tabela da §5 e usa a chave dedicada, e o TC-624 passa.
- **Aprovação:** Ichiro aprovou (#16); Wagner ainda não votou.

#### TASK-47: Manter todos os alarmes desta tarefa, inclusive o que vigia os lembretes automáticos

**Manter**, versão 4, 4 h.

- **Justificativa:** Corrijo um erro meu. Na versão anterior, tirei um alarme junto com a rotina de desfazer baixas. Conferindo a especificação, vi que ele também avisa quando um lembrete automático falha. Os lembretes ficam no plano, então o alarme também fica.
- **O que se perde:** Nada. O alarme volta ao plano.
- **Rever se:** Um parecer novo mostrar, alarme por alarme, quais são repetidos, ou alarmes forem ignorados no uso real.
- **Próximo passo:** Ligar o alarme aos quatro lembretes.
- **Instruções:** Mantenha o escopo, as horas e o critério de aceite do backlog da etapa 09, inclusive o alarme A-42. Se a TASK-176 estiver fechada com o corte, o A-42 passa a vigiar só os quatro lembretes da TASK-41: tire da descrição dele a rotina cortada e troque a dependência da TASK-176 pela da TASK-41. Se a TASK-168 estiver fechada com o corte, retire a ligação com ela e ponha a PP-63 no critério de aceite. Não retire nenhum alarme. Horas: 4. Pronto quando cada alarme tem sinal e teste, e nada cita a rotina cortada.
- **Aprovação:** Ichiro aprovou (#40); Wagner ainda não votou.

#### TASK-48: Ficar só com os avisos do sistema que não se repetem

**Simplificar**, versão 2, 8 → 5 h.

- **Justificativa:** Decido encolher esta tarefa, e não apagá-la. Saem só os avisos repetidos, como já decidi na DEC-01. Continuam os avisos de falha grave e de segurança, porque com uma pessoa só cuidando do sistema um problema pode passar muito tempo sem ninguém ver.
- **O que se perde:** a economia cai de 8 para cerca de 3 horas.
- **Rever se:** um problema passar despercebido, ou se um aviso tocar sem ninguém agir.
- **Próximo passo:** ajustar a lista de avisos e os testes ligados a eles no plano de implementação.
- **Instruções:** Só execute se TASK-48 e DEC-01 estiverem fechadas. Não corte a tarefa inteira. A lista dos alarmes que saem fica no pacote interno citado na DEC-01, fora deste repositório; peça a Ichiro. Mantenha todos os outros, sem mover nenhum para a TASK-47. Se a TASK-176 estiver fechada com o corte, saem também os alarmes ligados à rotina que ela remove. Atualize os testes e a TASK-221 para os alarmes que ficam. Horas: de 8 para cerca de 5, a confirmar. Pronto quando cada alarme restante tem sinal de tarefa ativa e teste correspondente.
- **Depende de:** DEC-01
- **Aprovação:** Ichiro aprovou (#10); Wagner ainda não votou.

#### TASK-49: Manter o aviso de senha exposta no registro do sistema, em 1 hora, e tirar só o de vírus

**Simplificar**, versão 3, 4 → 1 h.

- **Justificativa:** Mantenho o aviso de senha exposta, porque nenhum outro mostra esse erro. O de vírus sai com a verificação. Baixo de 2 para 1 hora porque sobra um único alarme, igual em forma aos da tarefa principal.
- **O que se perde:** A folga de 1 hora e, se a verificação de vírus sair, o aviso dela.
- **Rever se:** A verificação de vírus voltar ao plano, ou o tempo real passar muito de 1 hora.
- **Próximo passo:** Montar este alarme junto com os da tarefa principal.
- **Instruções:** Só execute se TASK-49 e TASK-38 estiverem fechadas e se o pacote interno tiver o aceite pedido na TASK-38; sem isso, valem o escopo e as horas do backlog. Mantenha o filtro e o alarme de segredo em log nas 3 funções. Retire só a regra e o alarme da varredura de PDFs, com o teste TC-594. Não mova o aviso de segredo para a TASK-63: ela esconde o dado, mas não avisa. Se possível, faça junto com a TASK-48, no mesmo módulo. Retire a dependência da TASK-38. Horas: de 4 para 1. Pronto quando o alarme de segredo dispara no TC-583 e nada cita o alarme da varredura.
- **Depende de:** TASK-38
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#39); Wagner ainda não votou.

#### TASK-180: Manter os avisos do banco que protegem dados de clientes e tirar só os repetidos

**Simplificar**, versão 2, 4 → 3 h.

- **Justificativa:** Decido manter quase todos os avisos do banco. Eles mostram quando alguém lê dados em quantidade fora do normal, o que pode ser sinal de vazamento. Com pouco uso no dia a dia, uma leitura assim chama ainda mais atenção. Tiro só os repetidos, como já decidi na DEC-01.
- **O que se perde:** a economia cai de 4 para cerca de 1 hora.
- **Rever se:** os avisos tocarem muito por engano nos primeiros 30 dias de uso.
- **Próximo passo:** ajustar os limites dos avisos depois de 30 dias de uso real.
- **Instruções:** Só execute se TASK-180 e DEC-01 estiverem fechadas. Não corte a tarefa inteira. A lista dos alarmes que saem fica no pacote interno citado na DEC-01, fora deste repositório; peça a Ichiro. Mantenha a dependência de TASK-223 e atualize os testes dos alarmes que saem. Horas: de 4 para cerca de 3, a confirmar. Pronto quando cada alarme restante tem teste correspondente e nenhum teste cita alarme retirado.
- **Depende de:** DEC-01
- **Aprovação:** Ichiro aprovou (#9); Wagner ainda não votou.

#### TASK-181: Manter os quatro alertas que avisam de mudanças graves nas partes protegidas do sistema

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter os quatro alertas desta tarefa. O motivo do corte era que eles vigiam partes que sairiam do sistema. Conferi o plano: essas partes continuam lá. Os alertas avisam de eventos raros e graves, ligados ao nível de segurança que o projeto manteve. A decisão geral citada como condição manteve esse nível e não pôs esta tarefa entre os cortes.
- **O que se perde:** Deixo de economizar até 4 horas de trabalho. Esse número é o teto da estimativa, não uma medida.
- **Rever se:** alguma das partes vigiadas sair mesmo do plano, ou se o nível de segurança mudar por decisão formal.
- **Próximo passo:** manter a tarefa como está no plano.
- **Instruções:** Mantenha a TASK-181 no backlog da etapa 09 como está: estimativa M (até 4 h), prioridade Alta. Não remova dependências, casos de teste nem linhas da matriz de rastreabilidade ligados a ela. Não risque o ID. Se DECISOES.md mostrar outra decisão aprovada para a TASK-181, pare e avise, sem executar nada. Pronto quando a tarefa segue ativa, sem mudança no texto, e a TASK-222 continua dependendo dela.
- **Aprovação:** Ichiro aprovou (#9); Wagner ainda não votou.

#### TASK-182: Manter os seis alarmes de acesso, que fazem parte do nível de segurança atual

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter os seis alarmes desta tarefa. O motivo dado era 'o mesmo de outra tarefa', mas essa outra tarefa continua no plano e não foi cortada. Parte dos alarmes é exigida pelo nível de segurança que o projeto manteve. Outra parte dá avisos que não existem em nenhum outro lugar. Só um alarme repete outro, e o próprio plano decidiu manter os dois.
- **O que se perde:** Deixo de economizar até 4 horas, que é o teto da estimativa, e um custo mensal de poucos centavos.
- **Rever se:** o nível de segurança mudar por decisão formal.
- **Próximo passo:** manter a tarefa como está no plano.
- **Instruções:** Mantenha a TASK-182 no backlog da etapa 09 como está: estimativa M (até 4 h), prioridade Alta. Não remova dependências, casos de teste, linhas da matriz de rastreabilidade nem as referências nas tabelas AM-34 e AM-35. Não risque o ID. Se DECISOES.md mostrar outra decisão aprovada para a TASK-182, pare e avise, sem executar nada. Pronto quando a tarefa segue ativa, sem mudança no texto, e a TASK-222 continua dependendo dela.
- **Aprovação:** Ichiro aprovou (#9); Wagner ainda não votou.

#### TASK-50: Manter antes do lançamento o painel de acompanhamento e as buscas prontas para investigar falhas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa do painel antes do lançamento. Ela não serve só para ver gráficos. Ela também guarda as buscas prontas que o guia de investigação de falhas usa, e outras três tarefas dependem desse guia. O pedido de adiar critica excesso de avisos, mas esta tarefa não cria avisos. Além disso, ela não entrou na lista de cortes da decisão sobre o nível de segurança.
- **O que se perde:** Gasto até 4 horas antes do lançamento numa tarefa que não traz função nova para a usuária.
- **Rever se:** uma conta mostrar que separar as buscas prontas do painel economiza tempo de verdade, sem quebrar o guia de investigação.
- **Próximo passo:** O desenvolvedor faz a tarefa no fim da fase de preparação da infraestrutura, como já está no plano.
- **Instruções:** Mantenha a TASK-50 no plano, no grupo de fim da Fase 0, com o escopo do backlog da etapa 09: o painel declarado como código de infraestrutura, e não criado à mão, e as consultas salvas que servem de base à TASK-159. Não altere as dependências de TASK-159, TASK-59 e TASK-155. Horas: 4, sem mudança. Pronto quando a tarefa segue no plano com esse escopo e o critério de aceite do backlog continua igual.
- **Aprovação:** Ichiro aprovou (#16); Wagner ainda não votou.

#### TASK-51: Manter a conferência automática de cada mudança no código, sem acesso à nuvem e provando que barra erros

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a tarefa, mas com um texto fiel a ela. O texto anterior dizia que ela garante a publicação segura do sistema. Na verdade, ela só confere de forma automática cada mudança no código; a publicação fica em outras tarefas. A lista de tarefas também se contradiz com o desenho da infraestrutura num ponto de segurança. Mantenho até 8 horas porque a tarefa está no caminho que define o prazo da primeira fase.
- **O que se perde:** Não se corta nada. Perde-se um pouco de tempo para acertar o texto, e a ideia de um fluxo único fica para depois.
- **Rever se:** mais de uma pessoa passar a mexer no código, ou se os padrões internos aceitarem um fluxo automático único.
- **Próximo passo:** Corrigir na lista do projeto a parte que valida a infraestrutura e fazer a tarefa quando o plano liberar.
- **Instruções:** O texto da tarefa está em docs/specs/09-task-breakdown/draft_task_backlog.md. Monte só o fluxo de pedidos de mudança e de ramos: qualidade, build, testes, contrato e validação de infraestrutura, com os mesmos comandos de scripts/gates-locais.sh. Na validação de infraestrutura, rode só formatação, inicialização sem estado remoto e validação, sem credencial de nuvem e sem plano, como na especificação de infraestrutura (§3). Corrija a descrição da tarefa no backlog para isso. Inclua a falha quando nenhum teste rodar. Antes de começar, leia a TASK-52. Não repita estágios de segurança que já estejam lá. Se não estiverem em nenhuma das duas, pare e avise. Não inclua publicação nem reversão. Pronto quando o validador da configuração termina sem erro, um pedido de exemplo termina com sucesso, e um pedido com teste quebrado e outro com zero testes terminam em falha.
- **Aprovação:** Ichiro aprovou (#16); Wagner ainda não votou.

#### TASK-53: Manter antes do lançamento o aviso semanal de atualizações das peças prontas do sistema

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter antes do lançamento a tarefa que avisa, toda semana, quando há versão nova das peças prontas que o sistema usa, inclusive correções de segurança. O pedido de adiar fala de entregas do sistema, que é outro assunto. Sem esta tarefa, um teste automático já escrito fica sem o que conferir, e a fase de preparação não fecha. Ela também não entrou na lista de cortes da decisão sobre segurança.
- **O que se perde:** Gasto até 4 horas antes do lançamento e dependo de um acesso que outra equipe ainda precisa criar.
- **Rever se:** esse acesso não sair até o fim da fase de preparação, ou se o padrão de segurança aceitar uma checagem semanal mais simples no lugar.
- **Próximo passo:** Pedir já o acesso necessário à outra equipe e fazer a tarefa na fase de preparação, como está no plano.
- **Instruções:** Mantenha a TASK-53 no plano, no grupo de fim da Fase 0, com o escopo do backlog da etapa 09: o projeto de atualização automática e o arquivo de configuração lido pelo TC-537. Registre como pendência que a credencial de automação (Q-CI-03) precisa existir antes do fim da Fase 0. Não altere o TC-537 nem a TASK-220. Horas: 4, sem mudança. Pronto quando a tarefa segue no plano com esse escopo e a pendência da credencial está registrada.
- **Aprovação:** Ichiro aprovou (#16); Wagner ainda não votou.

#### TASK-244: Manter a trava que exige autorização registrada antes de qualquer operação no sistema em uso

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a trava que bloqueia qualquer operação no sistema em uso sem uma autorização registrada. O parecer descreveu a tarefa errado e propôs um substituto que o arquiteto do projeto já recusou. Esse substituto não confere se a operação vai para o lugar certo nem limita os testes. Com uma pessoa só operando, essa conferência automática evita um erro grave por descuido. E 17 tarefas dependem dela, não 11.
- **O que se perde:** Deixo de economizar até 4 horas, que é o teto da estimativa, não uma medida.
- **Rever se:** o arquiteto aprovar por escrito outra trava que faça as mesmas conferências automáticas.
- **Próximo passo:** manter a tarefa como está no plano.
- **Instruções:** Mantenha a TASK-244 no backlog da etapa 09 como está: estimativa M (até 4 h), prioridade Bloqueante. Mantenha as 17 dependências registradas em draft_task_dependencies.md e os critérios de aceite das tarefas da Fase 3 que exigem o script. Não troque o script por aprovação manual no pipeline. Não risque o ID. Se DECISOES.md mostrar outra decisão aprovada para a TASK-244, pare e avise, sem executar nada. Pronto quando a tarefa e as 17 dependências seguem sem mudança.
- **Aprovação:** Ichiro aprovou (#10); Wagner ainda não votou.

#### TASK-54: Manter o processo de publicação completo, com a autorização dada por escrito e conferida de forma automática

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido não aprovar e manter a tarefa como está no plano. O parecer pede uma aprovação manual que o projeto já recusou: hoje a autorização para publicar é dada por escrito e conferida de forma automática. Ele também não diz quais das 10 partes saem. Uma delas trava a publicação sem o aval do encarregado de dados. Outra faz a cópia de segurança antes de publicar. Cortar sem uma lista pode tirar proteções que o projeto decidiu manter.
- **O que se perde:** Perde-se uma economia de até 3 horas, que não foi medida.
- **Rever se:** Quando um novo parecer listar cada parte que sai e o que a substitui.
- **Próximo passo:** Seguir a tarefa como está no plano, com as ligações para a cópia de segurança, os dados e a trava de produção.
- **Instruções:** Mantenha a TASK-54 com o escopo do backlog da etapa 09: as 10 partes do pipeline, incluindo a conferência da autorização, a cópia de segurança e a parte de dados. Não acrescente aprovação manual no GitLab; siga o modelo da etapa 05. Mantenha as dependências de TASK-177, TASK-183 e TASK-244. Se DECISOES.md mostrar alguma delas cortada, não remova a parte ligada: pare e registre a pergunta para um novo parecer. Mantenha o critério de aceite e o TC-542. Estimativa G (até 8 h). Pronto quando a tarefa no backlog refletir este escopo e não citar aprovação manual.
- **Aprovação:** Ichiro aprovou (#16); Wagner ainda não votou.

#### TASK-55: Manter as cinco verificações automáticas que apoiam a publicação e a volta à versão anterior

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido não aprovar e manter os cinco itens da tarefa. Três dos quatro itens que o parecer corta são usados pela própria publicação: um confere o plano antes de aplicar, outro barra a publicação se algo foi mudado por fora, e outro vigia por 30 minutos os sinais que mandam voltar à versão anterior. Sem eles, o processo de publicação não fecha. O parecer copia o argumento de outra tarefa e não analisa nenhum desses itens.
- **O que se perde:** Perde-se uma economia de até 3 horas, que não foi medida.
- **Rever se:** Quando um parecer analisar cada item e mostrar o que o substitui na publicação.
- **Próximo passo:** Fazer esta tarefa junto com a do processo de publicação, porque uma depende da outra.
- **Instruções:** Mantenha a TASK-55 com o escopo do backlog da etapa 09: os quatro scripts e a chamada do teste rápido da TASK-122. Não corte nenhum script: três deles são usados pelo deploy e pelo rollback da TASK-54, conforme a etapa 05. Mantenha as dependências de TASK-17 e TASK-122. Estimativa M (até 4 h). Pronto quando a tarefa no backlog refletir este escopo.
- **Aprovação:** Ichiro aprovou (#17); Wagner ainda não votou.

#### TASK-183: Manter a tarefa de carga controlada das regras iniciais e de checagem de dados pessoais nos testes

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter esta tarefa, com as 4 horas previstas. Ela não serve só para carregar as 3 regras iniciais. Ela também impede que dados pessoais reais entrem nos dados de teste e exige uma cópia de segurança antes de mexer nos dados. Duas outras tarefas usam o que ela cria. Cortar a zero deixaria essas proteções sem dono, e o esforço só mudaria de lugar.
- **O que se perde:** Não economizamos as 4 horas desta tarefa.
- **Rever se:** Quando outra tarefa assumir a checagem dos dados de teste e o controle da carga, ou quando mais de uma pessoa publicar o sistema.
- **Próximo passo:** Manter a tarefa no plano, sem mudar o que ela faz nem as tarefas que dependem dela.
- **Instruções:** Mantenha a TASK-183 no backlog da etapa 09, com estimativa M (4 h), sem mudar escopo, aceite ou dependências. Mantenha as ligações com TASK-17, TASK-177, TASK-54 e TASK-204. Não remova nem renomeie os dois scripts da tarefa. Pronto quando o backlog e o mapa de dependências estiverem iguais ao estado anterior ao parecer de corte. O texto completo está em draft_task_backlog.md, no repositório.
- **Aprovação:** Ichiro aprovou (#9); Wagner ainda não votou.

#### TASK-56: Manter inteiras as proteções do código e a conferência delas a cada entrega

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa inteira. Ela não é trabalho repetido. Ela guarda as travas que impedem mudar o sistema sem revisão e sem as verificações automáticas de segurança. Ela também protege a marca que libera a ida ao ar. Essas travas são conferidas a cada entrega, e sem elas a entrega para. A regra geral já tomada só corta o que é repetido, e esta tarefa não está na lista. A configuração manual já está prevista: o corte tiraria só a conferência.
- **O que se perde:** Perde-se a economia de até 3 horas. Na prática, ela seria menor ou viraria retrabalho em outras tarefas.
- **Rever se:** Quando ficar provado que o padrão interno de segurança dispensa algum desses controles e o desvio for registrado.
- **Próximo passo:** Seguir a tarefa como está no plano e registrar as horas reais, porque 4 horas é só o teto.
- **Instruções:** Não mude o escopo: mantenha a descrição, as horas e o critério de aceite como estão no backlog da etapa 09. Pronto quando o texto da tarefa no backlog seguir igual e o DECISOES.md registrar esta decisão.
- **Aprovação:** Ichiro aprovou (#17); Wagner ainda não votou.

#### TASK-57: Manter inteira a preparação para voltar versão, com as listas de segurança

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa inteira. Os dois arquivos que o parecer chama de controle não são papelada. Um impede voltar para uma versão retirada por falha grave de segurança. O outro confere, a cada entrega, em quais sistemas o ambiente confia. Esta é a única tarefa que cobre esse segundo ponto. Sem eles, uma volta de versão pode reativar uma versão perigosa. A regra geral só corta o que é repetido.
- **O que se perde:** Perde-se a economia de até 2 horas, que não descontava o retrabalho em outras partes do plano.
- **Rever se:** Quando outra tarefa assumir essas duas conferências, ou quando a decisão que criou a lista de versões proibidas for revogada.
- **Próximo passo:** Seguir a tarefa como está no plano e registrar as horas reais, porque 4 horas é só o teto.
- **Instruções:** Não mude o escopo: mantenha a descrição, as horas e o critério de aceite como estão no backlog da etapa 09. Pronto quando o texto da tarefa no backlog seguir igual e o DECISOES.md registrar esta decisão.
- **Aprovação:** Ichiro aprovou (#17); Wagner ainda não votou.

#### TASK-58: Manter inteiro o roteiro de volta de versão, testado e registrado

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa inteira. O roteiro de volta de versão não serve só para leitura. Outras tarefas usam o arquivo organizado que ela gera para definir permissões e conferir quem faz cada passo. O critério de pronto exige rodar o roteiro e registrar o resultado, o que prova que ele funciona antes de uma emergência. Trocar isso por uma página de comandos quebra essas tarefas e um padrão interno para poupar no máximo 2 horas.
- **O que se perde:** Perde-se a economia de até 2 horas, que não descontava o retrabalho em duas tarefas e nos critérios de pronto.
- **Rever se:** Quando as tarefas que leem esse roteiro deixarem de depender dele, ou quando o padrão interno for revisto com registro de desvio.
- **Próximo passo:** Seguir a tarefa como está no plano e registrar as horas reais, porque 4 horas é só o teto.
- **Instruções:** Não mude o escopo: mantenha a descrição, as horas e o critério de aceite como estão no backlog da etapa 09. Pronto quando o texto da tarefa no backlog seguir igual e o DECISOES.md registrar esta decisão.
- **Aprovação:** Ichiro aprovou (#17); Wagner ainda não votou.

#### TASK-59: Manter a tarefa que limita o assistente automático a ler só o necessário para operar o sistema

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter esta tarefa. Ela garante que o assistente automático leia só o necessário para operar. A decisão geral de segurança manteve o nível atual e só cortou trabalho repetido, e esta tarefa não está entre os cortes. A tarefa para onde o parecer mandava o trabalho só cria papéis vazios. Além disso, cinco tarefas dependem desta, e não uma só.
- **O que se perde:** Não economizamos as 4 horas desta tarefa.
- **Rever se:** uma decisão própria reduzir o nível de segurança, ou se o assistente automático deixar de ter acesso ao ambiente de produção.
- **Próximo passo:** Manter a tarefa como está. Se quiserem, abrir um parecer próprio sobre tirar o assistente do ambiente de produção.
- **Instruções:** Esta decisão não depende da DEC-01. Mantenha a TASK-59 no backlog da etapa 09, com estimativa M (4 h), sem mudar escopo nem aceite. Não mova a política de leitura para a TASK-22. Mantenha as ligações com TASK-25, TASK-148, TASK-150, TASK-151 e TASK-160 e com as tarefas de runbook das quais ela depende. Pronto quando o backlog e o mapa de dependências estiverem iguais ao estado anterior ao parecer de corte. O texto completo está em draft_task_backlog.md, no repositório.
- **Aprovação:** Ichiro aprovou (#10); Wagner ainda não votou.

#### TASK-178: Manter a tarefa que limita a leitura de diagnóstico do assistente automático no banco de dados

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter esta tarefa. O parecer diz que o papel foi removido, mas o que saiu foi uma versão antiga. O papel atual continua no plano. Esta tarefa é a que limita esse papel a poucas informações de diagnóstico, sem poder alterar nada. Ela é a única que cumpre uma obrigação já registrada, e quatro tarefas dependem dela. Cortá-la deixaria um acesso ativo sem a restrição prevista.
- **O que se perde:** Não economizamos as 4 horas desta tarefa.
- **Rever se:** uma decisão própria retirar de fato esse papel do plano, ou reduzir o nível de segurança.
- **Próximo passo:** Manter a tarefa como está, com prioridade alta e as quatro tarefas que dependem dela.
- **Instruções:** Esta decisão não depende da DEC-01. Mantenha a TASK-178 no backlog da etapa 09, com estimativa M (4 h), prioridade Alta, sem mudar escopo nem aceite. Mantenha a cobertura de Q-IX-05, AM-17 e AM-33 nela. Mantenha as ligações com TASK-25, TASK-148, TASK-218 e TASK-234. Pronto quando o backlog, o mapa de dependências e a tabela de cobertura estiverem iguais ao estado anterior ao parecer de corte. O texto completo está em draft_task_backlog.md, no repositório.
- **Aprovação:** Ichiro aprovou (#9); Wagner ainda não votou.

#### TASK-179: Manter os dois acessos separados e ajustar a tarefa ao plano de segurança e às decisões já fechadas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter os dois acessos separados e não aprovar o corte. As regras de segurança que mantivemos exigem testar os alarmes com um evento de verdade. Esse teste precisa de um acesso próprio e limitado. O acesso que sobraria tem outro uso e não foi feito para testar alarmes. Juntar os dois aumenta o estrago se a senha vazar. A economia de 2 horas não está provada, e o corte obrigaria a refazer sete documentos.
- **O que se perde:** Perco a chance de economizar até 2 horas e de ter um acesso a menos para cuidar.
- **Rever se:** Revejo se o responsável pelos dados dispensar o teste real de alarmes, ou se entrar mais gente e for preciso separar mais os acessos.
- **Próximo passo:** Corrigir o texto da tarefa no plano de implementação, depois que fecharem as decisões sobre as tarefas ligadas a ela.
- **Instruções:** Só execute depois que a pausa da DEC-09 terminar, seguindo o plano de implementação da DEC-10, citando esta decisão. Mantenha os dois papéis da TASK-179. Alinhe as permissões do papel de teste de alarme às da etapa 05 de infraestrutura, sem nada a mais e sem nada a menos. Tire da lista fechada os alarmes que DECISOES.md confirmar fora do plano pela DEC-01. Se DECISOES.md confirmar que a TASK-176 saiu, retire o acesso ao agendamento e a ligação com ela; senão, conserve. Conserve a dependência da TASK-24. Confira as tarefas que dependem da TASK-179 (TASK-148, 149, 221, 222, 223, 227 e 234) e ajuste só o que mudar. O texto está no backlog da etapa 09, no repositório de especificações. Pronto quando descrição, permissões e critério de aceite batem com a etapa 05 e com as decisões fechadas.
- **Aprovação:** Ichiro aprovou (#14); Wagner ainda não votou.

### Backend

#### TASK-60: Estrutura do backend

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido aprovar a base do código como está. Ela é a primeira peça do servidor, e todas as outras partes dependem dela. O esforço é pequeno, até 4 horas, e o teste de pronto é claro. Sem essa base, cada parte seguinte seria montada de um jeito, e a mesma pessoa teria de manter tudo. O texto do parecer é genérico, mas a tarefa não conflita com nenhuma decisão geral.
- **O que se perde:** Perde-se a chance de começar com menos peças, se parte da estrutura prevista se mostrar desnecessária para uma só usuária.
- **Rever se:** Quando a forma de hospedar o sistema mudar ou se cortes de outras decisões deixarem partes da estrutura sem uso.
- **Próximo passo:** Começar só depois do fim da pausa geral de implementação e com as duas tarefas anteriores prontas.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Base do código. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#13); Wagner ainda não votou.

#### TASK-61: Escrever o contrato das 24 operações do servidor com as regras já decididas de endereços, consultas e baixa em lote

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o contrato das 24 operações do servidor, mas sem cortes. O parecer falava em refletir cortes. Só que a decisão geral sobre registro em dobro mantém tudo, e ninguém achou que cortes seriam esses. O contrato passa a seguir as regras já decididas: padrão único de endereços, as duas formas de consulta e a baixa em lote com tudo ou nada em cada envio. Assim, as tarefas seguintes não se apoiam num contrato errado.
- **O que se perde:** Nada da tarefa sai. Perde-se só a ideia vaga de cortar partes do contrato, que não tinha base nos documentos.
- **Rever se:** Quando o limite final da baixa em lote fechar ou uma nova decisão criar ou remover operações.
- **Próximo passo:** Começar depois da base do código, quando o plano de implementação liberar.
- **Instruções:** Só execute depois do fim da pausa de implementação (DEC-08, DEC-09 e DEC-10) e com a TASK-60 pronta. Escreva o contrato da API a partir da especificação da etapa 07, com 24 operações. Rotas de negócio ficam em /api/v1 e as de autenticação em /api/auth, sem versão (DEC-06). Mantenha as duas rotas de consulta e a chave de repetição (DEC-04). Descreva a baixa em lote com o limite por envio e a gravação tudo ou nada da DEC-02, e não com blocos de 50 e reversão. Não remova nenhuma operação. Pronto quando o verificador do contrato passa sem erro, o arquivo tem exatamente 24 operações e os casos de teste ligados à tarefa passam.
- **Depende de:** TASK-60
- **Aprovação:** Ichiro aprovou (#17); Wagner ainda não votou.

#### TASK-62: Configuração e segredos

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido aprovar como está. Esta tarefa impede o sistema de ligar com configuração errada ou faltando. Ela também garante que senhas internas não apareçam em mensagens de erro. Custa até 4 horas e tem teste claro. Faz parte da proteção mínima mantida pela decisão geral de segurança, e nenhum documento a marca como repetida.
- **O que se perde:** Perde-se pouco: até 4 horas de trabalho, que evitam um erro grave no dia em que o sistema entrar no ar.
- **Rever se:** Quando a decisão sobre a rede do banco pedir novas configurações ou o nível de segurança mudar.
- **Próximo passo:** Começar depois do fim da pausa geral de implementação e das tarefas de que esta depende.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: A aplicação não pode subir mal configurada. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#13); Wagner ainda não votou.

#### TASK-63: Manter a base de registro de eventos com o escopo atual e 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa como está, com 4 horas. A decisão geral sobre segurança lista quais tarefas saem ou encolhem, e esta não está na lista. Ela diz que as demais seguem como estão. Esta tarefa é a base de registro de eventos que outras 17 tarefas usam. O corte proposto não deixa claro o que sairia, e cortar sem saber o que sai pode quebrar outras partes.
- **O que se perde:** Perde-se uma economia estimada de 1 hora, que não tem conta por trás.
- **Rever se:** Quando o time crescer, o projeto ganhar mais ambientes ou surgir uma proposta que diga exatamente o que sai.
- **Próximo passo:** Manter a tarefa no plano com o escopo e as horas atuais.
- **Instruções:** Mantenha todo o escopo atual da ficha de TASK-63 no backlog da etapa 09, sem cortar nada. Horas: 4. Não altere as dependências nem os testes ligados. Pronto quando a ficha, as horas e o critério de aceite de TASK-63 estão iguais aos atuais.
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

#### TASK-64: Rotas, erros e cabeçalhos de segurança

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido aprovar como está. Esta tarefa é o ponto único por onde passam todos os pedidos ao servidor. Ela organiza os caminhos, padroniza as mensagens de erro e liga a proteção básica para quem usa o navegador. Custa até 4 horas e cumpre proteções exigidas pelo nível de segurança mantido. Na ordem do plano, ela já espera o contrato, então segue a versão dele que for aprovada.
- **O que se perde:** Perde-se pouco: até 4 horas, que evitam que cada parte do sistema trate erros e proteção do seu jeito.
- **Rever se:** a camada de proteção na frente do sistema já fizer parte deste trabalho ou se o padrão de endereços mudar.
- **Próximo passo:** Antes de começar, conferir o que a camada da frente já aplica, e esperar o contrato e o fim da pausa geral.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Proteção básica da aplicação web. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#13); Wagner ainda não votou.

#### TASK-65: Criar a verificação de saúde e de versão num único formato, o mesmo que a checagem após cada publicação usa

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter a verificação de saúde e de versão, mas num formato só. Hoje a lista de tarefas e o documento de infraestrutura descrevem endereços e formatos diferentes. Depois de cada publicação, uma checagem automática usa essa verificação e, se falhar, desfaz a publicação. Com formatos diferentes, ela poderia desfazer uma versão boa. Vale o formato do documento de infraestrutura.
- **O que se perde:** Nada da tarefa sai.
- **Rever se:** a checagem automática após cada publicação, ou a volta automática de versão, sair do plano.
- **Próximo passo:** Corrigir a lista de tarefas para usar o formato do documento de infraestrutura.
- **Instruções:** Só execute se TASK-65 estiver fechada, depois do fim da pausa de implementação (DEC-08, DEC-09 e DEC-10) e com a TASK-64 pronta. Vale o formato da etapa 05 de infraestrutura: rota /api/health com o campo version, e /versao.json com a versão publicada, os dois com o identificador do commit em 12 caracteres hexadecimais. Corrija no backlog da etapa 09 a TASK-65, que cita /health e o identificador completo, e a TASK-122, que implementa a checagem e também cita /health. Pronto quando a rota responde ok nesse formato, /versao.json traz o commit publicado e as checagens SMK-01 e SMK-12 passam localmente.
- **Depende de:** TASK-64
- **Aprovação:** Ichiro aprovou (#17); Wagner ainda não votou.

#### TASK-66: Manter os avisos internos simples, no mesmo programa, com formato único e sem dados pessoais

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa, com um nome que diga o que ela é. Ela cria um jeito único e simples de avisar as outras partes do sistema quando algo acontece, tudo dentro do mesmo programa. O corte partia da ideia de que ela criava uma estrutura pesada, mas o plano já proíbe isso. Ela também é a única parte que impede dados pessoais nesses avisos. Outras três tarefas e vinte testes dependem dela.
- **O que se perde:** Não economizamos agora até 4 horas. Esse número é o limite da estimativa, não uma medida.
- **Rever se:** a execução mostrar que ela pede algo pesado, ou se outra tarefa passar a barrar dados pessoais nos avisos.
- **Próximo passo:** Trocar o nome da tarefa, para deixar claro que é simples e roda no mesmo programa.
- **Instruções:** Mantenha a TASK-66 no backlog com o mesmo ID e as mesmas dependências: TASK-60 antes; TASK-95, TASK-99 e TASK-118 depois. Troque o título para 'Eventos de domínio síncronos no mesmo processo'. Deixe explícito no texto: sem fila, broker, barramento assíncrono ou outbox, conforme a arquitetura; formato padrão para os 17 eventos de domínio; nenhum dado pessoal além do necessário nos eventos. Não mude os critérios de pronto nem os testes ligados. Horas: 4 (tamanho M). Pronto quando o backlog e a matriz de rastreabilidade usarem o novo título e nenhum documento descrever a tarefa como fila ou barramento assíncrono.
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

#### TASK-82: Manter o disfarce de e-mail e endereço de acesso no banco e a paginação das listas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa, com o texto corrigido. A tarefa vale e fica: ela disfarça o e-mail e o endereço de acesso antes de usá-los como índice no banco, e organiza a paginação das listas. Mas a justificativa do parecer fala de outro assunto, a escolha das chaves que cifram os dados guardados. Votar esse texto seria decidir sobre a tarefa errada.
- **O que se perde:** Nenhuma proteção. Só sai o texto antigo, que justificava a tarefa com um assunto que não é dela.
- **Rever se:** o responsável pelos dados dispensar esse disfarce, ou se a operação interna que depende dele sair do plano.
- **Próximo passo:** Corrigir a ficha da tarefa no plano de implementação e só depois executar.
- **Instruções:** Só execute se TASK-82 estiver fechada e se a ficha dela no backlog da etapa 09 já tiver sido atualizada pelo plano de implementação (DEC-10). Escopo: utilitário de pseudonimização por HMAC com a chave de pseudonimização, usado nos índices de e-mail e de endereço de acesso, e cursor de paginação. A escolha de chaves de cifragem em repouso não faz parte desta tarefa. Pronto quando o critério de aceite da ficha passa: testes do utilitário verdes; o mesmo valor com a mesma chave dá o mesmo resultado; com outra chave, dá resultado diferente.
- **Aprovação:** Ichiro aprovou (#17); Wagner ainda não votou.

#### TASK-83: Manter todos os limites de tentativas e de uso, com 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter os quatro limites de tentativas e de uso, com 4 horas. A decisão geral de segurança mantém o nível atual e não põe esta tarefa entre os cortes. O limite por usuária logada faz parte do padrão de segurança desse nível. Ele também está escrito em quatro documentos já revisados. A economia estimada é de 1 hora, sem conta por trás, e tirar esse limite obrigaria a refazer esses documentos.
- **O que se perde:** Perde-se uma economia estimada de 1 hora nesta tarefa.
- **Rever se:** Quando houver tentativa de acesso fora do normal, mais usuários ou mudança no nível de segurança.
- **Próximo passo:** Manter a tarefa no plano com os quatro limites e as horas atuais.
- **Instruções:** Mantenha todo o escopo atual da ficha de TASK-83 no backlog da etapa 09, com os quatro limites. Horas: 4. Não altere os documentos de arquitetura nem de dados. Pronto quando a ficha, as horas e o critério de aceite de TASK-83 estão iguais aos atuais.
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

#### TASK-184: Manter a base de gravação que impede notas repetidas, com no máximo 49 notas por envio

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a tarefa, com o texto corrigido. A tarefa é essencial: impede notas repetidas e grava cada mudança inteira de uma vez, sem meio-termo. Mas o parecer escreve 'garante duplicidade', o contrário do que quer dizer. E manda seguir a ficha atual, que ainda não traz o limite de 49 notas por envio já decidido. Executar assim daria retrabalho certo.
- **O que se perde:** Nenhuma proteção. Perde-se só a chance de começar já, antes de corrigir a ficha da tarefa.
- **Rever se:** o tipo de banco mudar, se o volume de notas crescer muito ou se o limite de notas por envio for revisto.
- **Próximo passo:** Atualizar a ficha com o limite de 49 notas e a proteção contra envio repetido, no plano de implementação.
- **Instruções:** Só execute se TASK-184 estiver fechada e se a ficha dela no backlog da etapa 09 já tiver sido atualizada pelo plano de implementação (DEC-10). Escopo: camada de dados com transações, itens de unicidade de nota, CPF e e-mail, token de requisição da transação e cifra de campos. Ajustes obrigatórios: baixa em lote com até 49 notas por transação, ou 48 se a checagem de conta ativa entrar na baixa (DEC-02), sem reversão entre blocos; token da transação derivado da chave de repetição mantida pela DEC-04 na importação e na baixa em lote. Se a DEC-07 criar uma exigência que caiba nesta camada, registre isso na ficha. Pronto quando o critério de aceite da ficha atualizada passa, incluindo o cancelamento de transação mapeado ao erro de negócio.
- **Aprovação:** Ichiro aprovou (#14); Wagner ainda não votou.

#### TASK-194: Manter a trilha de quem mudou o quê, gravada junto com cada mudança, e a operação interna que disfarça dados

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a tarefa, com o texto corrigido. A trilha que registra quem mudou o quê é central e fica. Mas o parecer manda cortar a operação interna que disfarça dados pessoais. Três rotinas dependem dela: o cadastro de contas, a busca de cliente por CPF e a troca de emergência do segredo. Não achei aval do responsável pelos dados para esse corte. E o texto se contradiz.
- **O que se perde:** Perde-se a economia, ainda sem tamanho conhecido, que viria de cortar a operação interna de disfarce de dados.
- **Rever se:** surgir uma forma aprovada de substituir essa operação nas três rotinas que dependem dela, ou se o tipo de banco mudar.
- **Próximo passo:** Corrigir a ficha no plano de implementação, mantendo a operação interna, e executar depois.
- **Instruções:** Só execute se TASK-194 estiver fechada e se a ficha dela no backlog da etapa 09 já tiver sido atualizada pelo plano de implementação (DEC-10). Escopo: trilha de auditoria na mesma transação da mudança, histórico e a operação interna de pseudonimização (AP-37), usada pelo roteiro de contas, pela busca por CPF e pela rotação emergencial da chave. Não dispense AP-37. Os itens de trilha da baixa em lote entram na mesma transação e contam no limite de itens da DEC-02. Pronto quando o critério de aceite da ficha passa: testes do módulo verdes e transação cancelada sem deixar item de trilha.
- **Aprovação:** Ichiro aprovou (#15); Wagner ainda não votou.

#### TASK-186: Manter o login com senha e segundo fator, com a checagem de senhas vazadas testada junto

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a tarefa, com o texto corrigido. O login com senha e segundo fator fica, porque os dados são financeiros e o sistema fica na internet. O texto anterior soltava duas tarefas de apoio sem dizer quem faria o trabalho delas. Uma eu já decidi cortar, e o teste da consulta de senhas vazadas passa para cá. A outra limita os destinos com que o sistema pode falar e tem decisão própria.
- **O que se perde:** Parte das horas da tarefa cortada volta para cá, dentro do teto de 8 horas.
- **Rever se:** a empresa oferecer um login único com segundo fator, ou se o sistema puder sair da internet aberta para acesso privado.
- **Próximo passo:** Incluir na ficha do login o teste da consulta de senhas vazadas.
- **Instruções:** Só execute se TASK-186 estiver fechada e se a ficha dela no backlog da etapa 09 já tiver sido atualizada pelo plano de implementação (DEC-10). Mantenha a checagem de senhas vazadas no escopo. Se a TASK-171 fechar como cortada, retire a dependência dela e confira aqui o acesso ao serviço externo, inclusive o comportamento quando ele estiver fora do ar. Mantenha a dependência de TASK-245 até a decisão dela fechar. Confirme e corrija no critério de aceite a frase 'conta inexistente e inexistente', que deve comparar o tempo de resposta de conta inexistente com o de senha errada. Rotas de autenticação no prefixo sem versão da DEC-06. Pronto quando o critério de aceite da ficha atualizada passa.
- **Aprovação:** Ichiro aprovou (#14); Wagner ainda não votou.

#### TASK-187: Manter o link de acesso, a troca de senha e o controle de sessão enquanto existir o login próprio

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a tarefa, com o texto corrigido. O link de acesso, a definição de senha, os códigos de recuperação e o controle de sessão só existem por causa do login próprio, e ficam enquanto ele ficar. O texto anterior não amarrava esta tarefa ao login. Também soltava duas tarefas de apoio sem lembrar que definir a senha usa a consulta de senhas vazadas.
- **O que se perde:** Nada da proteção. A tarefa continua presa à de login.
- **Rever se:** o login próprio sair, se a empresa adotar login único ou se o teste no navegador da usuária mostrar falha de sessão.
- **Próximo passo:** Ajustar a ficha para reaproveitar a consulta de senhas vazadas feita na tarefa de login.
- **Instruções:** Só execute se TASK-186 e TASK-187 estiverem fechadas, com TASK-186 mantida, e se a ficha desta tarefa no backlog da etapa 09 já tiver sido atualizada pelo plano de implementação (DEC-10). Se TASK-186 sair, esta tarefa sai junto. A definição e a troca de senha usam a consulta de senhas vazadas: reaproveite a checagem feita na TASK-186. Se a TASK-171 fechar como cortada, retire a dependência dela. Mantenha a dependência de TASK-245 até a decisão dela fechar. Escreva as rotas com o prefixo completo de autenticação sem versão da DEC-06. Teste login, link e sessão no navegador definido pela DEC-05. Pronto quando o critério de aceite da ficha atualizada passa.
- **Depende de:** TASK-186
- **Aprovação:** Ichiro aprovou (#14); Wagner ainda não votou.

#### TASK-86: Manter a conferência de acesso válido e de conta ativa em cada ação feita no sistema

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a conferência de acesso em cada ação do sistema, com até 4 horas. A cada pedido, ela verifica se a entrada da pessoa ainda vale e se a conta está ativa. Assim, quem saiu ou teve a conta desligada para de usar o sistema na hora. Os dados são financeiros e o sistema fica na internet. Senha e segundo código de acesso são outra tarefa e não entram aqui.
- **O que se perde:** Nada sai do plano. Só muda a justificativa, que antes falava de uma proteção que pertence a outra tarefa.
- **Rever se:** o grupo adotar uma entrada única para todos os sistemas, ou se sair do plano uma tarefa da qual esta depende.
- **Próximo passo:** Confirmar que as tarefas ligadas a esta seguem no plano e só começar quando terminar a revisão dos documentos.
- **Instruções:** Só comece quando TASK-86 estiver fechada e quando a pausa de implementação das DEC-08, DEC-09 e DEC-10 tiver terminado. Execute a TASK-86 conforme a ficha do backlog da etapa 09: conferir a sessão em cada chamada e negar sessão revogada ou de conta desativada. Login, senha e segundo fator não fazem parte desta tarefa. Antes de começar, confirme em DECISOES.md que TASK-113 e TASK-192 continuam no plano. Se alguma saiu, pare e peça decisão. Pronto quando o critério de aceite da ficha passa.
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

#### TASK-87: Manter a proteção contra registro em dobro

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter, por enquanto, a proteção contra registro em dobro como está no plano. O número único da nota e a conferência da situação bastam no cadastro simples. Não bastam na importação da planilha nem na baixa de várias notas de uma vez. Ali, essa proteção marca o trabalho em andamento, barra um segundo envio ao mesmo tempo e deixa retomar. A decisão geral sobre o tema já mandou manter.
- **O que se perde:** Não economizamos agora até 4 horas. A proteção também continua onde ela sobra.
- **Rever se:** Quando sair o parecer próprio que limita a proteção à importação e à baixa de várias notas de uma vez.
- **Próximo passo:** Corrigir a ficha da tarefa para dizer em quais operações a proteção é obrigatória.
- **Instruções:** Mantenha a TASK-87 no backlog com o mesmo ID, as mesmas dependências e os mesmos testes: TASK-64 e TASK-184 antes; TASK-98, 100, 101, 102, 103, 104, 105, 114 e 117 depois. Não remova a chave de repetição de nenhuma rota. Corrija só a ficha da tarefa para dizer que a chave é obrigatória em E8 e em E12, como já diz a especificação da API. Não mude aqui o desenho da baixa em lote: ele segue a DEC-02. Horas: 4 (tamanho M). Pronto quando a ficha e a especificação concordarem sobre as rotas com chave obrigatória.
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

#### TASK-188: Gravar cada envio da baixa de uma só vez, com até 49 notas, e tirar a rotina que desfaz lotes parados

**Cortar**, versão 3, 8 → 0 h.

- **Justificativa:** Decido cortar a rotina que desfaz lotes parados. Gravar cada envio de uma vez só acaba com ela e com o tempo em que notas aparecem pagas sem estar. Cabem 49 notas por envio, ou 48, e não 50. A usuária não perde a operação única: seleciona até 200 notas, confirma uma vez, e a tela divide. O texto também cobre os alarmes e a regra de voltar a versão anterior, que dependiam da rotina.
- **O que se perde:** Se uma parte falhar, as anteriores não são desfeitas: a usuária repete só o que faltou.
- **Rever se:** o volume passar de umas 300 notas por mês, ou a baixa de 200 notas demorar demais na tela, ou se os ajustes custarem mais que a economia.
- **Próximo passo:** Somar as horas de ajuste nas outras tarefas.
- **Instruções:** Só execute se esta decisão e a DEC-02 estiverem fechadas. A seleção de até 200 notas do RF-96 continua, dividida em envios pela tela. Limite por envio: 49 notas, ou 48 se a checagem de conta ativa entrar na mesma gravação; se a contagem de itens não puder ser confirmada, use 48. Antes do corte, ajuste: TASK-211 (retire a dependência e os testes de reversão de lotes parados); TASK-48 (retire a dependência e os alarmes dos sinais da rotina, conferindo os IDs pela numeração atual, que mudou na revisão r8); o critério de rollback que usa a falha da rotina; a regra BR-32 (troque baixa de até 200 notas em partes com reversão por seleção de até 200 notas dividida em envios, com tudo ou nada em cada envio); os documentos de dados e de infraestrutura (bloco da baixa, transação de reversão, agendamento e permissões da rotina); a rastreabilidade da mitigação AM-45; e os testes TC-240, TC-447 a TC-450, TC-532 e os de alarme da rotina. Confirme que a chave de repetição continua valendo na baixa, como diz a DEC-04. Depois, remova a TASK-188 do backlog e risque o ID, sem reutilizá-lo. Horas: de 8 para 0. Pronto quando nenhuma tarefa ativa, teste ou documento cita a rotina como obrigatória.
- **Depende de:** DEC-02
- **Aprovação:** Ichiro aprovou (#29); Wagner ainda não votou.

#### TASK-89: Cortar o aviso de bloqueios em massa, porque o bloqueio da conta da usuária já tem aviso próprio

**Cortar**, versão 2, 2 → 0 h.

- **Justificativa:** Decido cortar este sinal e, junto, o aviso que ele alimentava. O sistema tem uma única conta real, e o bloqueio dela já tem um aviso próprio, que continua no plano. Este é um dos avisos repetidos que a DEC-01 mandou tirar. Os bloqueios continuam gravados no registro de segurança.
- **O que se perde:** Um aviso próprio para bloqueios de contas que não existem.
- **Rever se:** entrar uma segunda usuária, ou se uma tentativa de ataque passar despercebida.
- **Próximo passo:** Tirar o aviso, o sinal e o teste dele no mesmo passo, depois do aceite do pacote interno.
- **Instruções:** Só execute se TASK-89 e DEC-01 estiverem fechadas e se o pacote interno citado na DEC-01, fora deste repositório, tiver o aceite de quem responde pelos dados e pela arquitetura; peça a Ichiro. Antes, confirme que o evento continua gravado no log, com a mesma retenção, e que nenhum padrão do N3 obriga este aviso; se obrigar, pare e pergunte. Remova a TASK-89 e risque o ID, sem reutilizá-lo. No mesmo passo, retire da TASK-48 o alarme que ela alimentava, da TASK-221 o teste dele e do catálogo a métrica, e ajuste a rastreabilidade. Horas: de 2 para 0. Pronto quando nenhum alarme fica sem sinal e nenhuma tarefa, teste ou documento cita a TASK-89 como obrigatória.
- **Depende de:** DEC-01
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#22); Wagner ainda não votou.

#### TASK-90: Cortar o aviso de acessos negados, que já ficam gravados no registro de segurança

**Cortar**, versão 2, 2 → 0 h.

- **Justificativa:** Decido cortar este sinal e, junto, o aviso que ele alimentava. Quando ele tocaria, o sistema já recusou o acesso, então o aviso só copia o que fica no registro de segurança. É o tipo de aviso que a DEC-01 mandou tirar. Os avisos que mostram algo fora do normal na conta da usuária continuam no plano.
- **O que se perde:** Um aviso rápido quando houver muitas recusas em pouco tempo.
- **Rever se:** entrar uma segunda usuária, ou se uma tentativa de acesso indevido passar despercebida.
- **Próximo passo:** Tirar o aviso, o sinal e o teste dele no mesmo passo, depois do aceite do pacote interno.
- **Instruções:** Só execute se TASK-90 e DEC-01 estiverem fechadas e se o pacote interno citado na DEC-01, fora deste repositório, tiver o aceite de quem responde pelos dados e pela arquitetura; peça a Ichiro. Antes, confirme que o evento continua gravado no log, com a mesma retenção, e que nenhum padrão do N3 obriga este aviso; se obrigar, pare e pergunte. Confira também se o roteiro de resposta a incidente cita este aviso e ajuste o texto. Remova a TASK-90 e risque o ID, sem reutilizá-lo. No mesmo passo, retire da TASK-48 o alarme que ela alimentava, da TASK-221 o teste dele e do catálogo a métrica, e ajuste a rastreabilidade. Horas: de 2 para 0. Pronto quando nenhum alarme fica sem sinal e nenhuma tarefa, teste ou documento cita a TASK-90 como obrigatória.
- **Depende de:** DEC-01
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#22); Wagner ainda não votou.

#### TASK-91: Cortar o sinal de falha nos serviços de apoio, com o aviso e os testes que dependiam dele

**Cortar**, versão 2, 4 → 0 h.

- **Justificativa:** Decido cortar este sinal e, junto, o aviso e os testes que só existiam por causa dele. Se a falha afetar a usuária, ela vira erro do sistema, e o aviso geral de erros continua no plano. Este é um dos avisos repetidos que a DEC-01 mandou tirar. Os registros continuam guardados.
- **O que se perde:** Um aviso rápido quando um serviço de apoio falha sem derrubar o sistema.
- **Rever se:** uma falha desse tipo passar despercebida, ou se o volume de notas crescer muito.
- **Próximo passo:** Tirar o aviso, o sinal e o teste dele no mesmo passo, depois do aceite do pacote interno.
- **Instruções:** Só execute se TASK-91 e DEC-01 estiverem fechadas e se o pacote interno citado na DEC-01, fora deste repositório, tiver o aceite de quem responde pelos dados e pela arquitetura; peça a Ichiro. Antes, confirme que o evento continua gravado no log, com a mesma retenção, e que nenhum padrão do N3 obriga este aviso; se obrigar, pare e pergunte. Confira se algum teste da TASK-209 usa algo da TASK-91; se usar, pare e pergunte. Remova a TASK-91 e risque o ID, sem reutilizá-lo. No mesmo passo, retire da TASK-48 o alarme que ela alimentava, da TASK-221 o teste dele e do catálogo a métrica, e ajuste a rastreabilidade. Horas: de 4 para 0. Pronto quando nenhum alarme fica sem sinal e nenhuma tarefa, teste ou documento cita a TASK-91 como obrigatória.
- **Depende de:** DEC-01
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#22); Wagner ainda não votou.

#### TASK-92: Cortar o sinal de serviço indisponível, porque o aviso geral de erros já cobre esse caso

**Cortar**, versão 2, 2 → 0 h.

- **Justificativa:** Decido cortar este sinal e, junto, o aviso e o teste que só existiam por causa dele. As mesmas falhas contam no aviso geral de erros, que continua no plano. É uma repetição, como a DEC-01 definiu. O aviso geral pode demorar alguns minutos a mais, e isso é aceitável com uma só usuária.
- **O que se perde:** Alguns minutos na chegada do aviso quando o sistema fica fora do ar.
- **Rever se:** uma parada do sistema demorar a ser percebida, ou se o volume de notas crescer muito.
- **Próximo passo:** Tirar o aviso, o sinal e o teste dele no mesmo passo, depois do aceite do pacote interno.
- **Instruções:** Só execute se TASK-92 e DEC-01 estiverem fechadas e se o pacote interno citado na DEC-01, fora deste repositório, tiver o aceite de quem responde pelos dados e pela arquitetura; peça a Ichiro. Antes, confirme que o evento continua gravado no log, com a mesma retenção, e que nenhum padrão do N3 obriga este aviso; se obrigar, pare e pergunte. Confirme que essas falhas contam no aviso geral de erros; se não contarem, pare e pergunte. Remova a TASK-92 e risque o ID, sem reutilizá-lo. No mesmo passo, retire da TASK-48 o alarme que ela alimentava, da TASK-221 o teste dele e do catálogo a métrica, e ajuste a rastreabilidade. Horas: de 2 para 0. Pronto quando nenhum alarme fica sem sinal e nenhuma tarefa, teste ou documento cita a TASK-92 como obrigatória.
- **Depende de:** DEC-01
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#22); Wagner ainda não votou.

#### TASK-93: Cortar o aviso de falha do limite por usuária e manter os limites

**Cortar**, versão 2, 2 → 0 h.

- **Justificativa:** Decido cortar este sinal e, junto, o aviso e o teste que dependiam dele. O limite por usuária continua no plano, com os outros limites. Há uma única usuária, que já entrou com senha e segundo fator, então uma falha curta nesse limite tem efeito pequeno. É um dos avisos que a DEC-01 mandou tirar.
- **O que se perde:** O aviso de que o limite por usuária parou de funcionar por um momento.
- **Rever se:** entrar uma segunda usuária, ou se o padrão de segurança exigir este aviso.
- **Próximo passo:** Tirar o aviso, o sinal e o teste dele no mesmo passo, depois do aceite do pacote interno.
- **Instruções:** Só execute se TASK-93 e DEC-01 estiverem fechadas e se o pacote interno citado na DEC-01, fora deste repositório, tiver o aceite de quem responde pelos dados e pela arquitetura; peça a Ichiro. Antes, confirme que o evento continua gravado no log, com a mesma retenção, e que nenhum padrão do N3 obriga este aviso; se obrigar, pare e pergunte. Não mexa nos limites da TASK-83: eles ficam. Remova a TASK-93 e risque o ID, sem reutilizá-lo. No mesmo passo, retire da TASK-48 o alarme que ela alimentava, da TASK-221 o teste dele e do catálogo a métrica, e ajuste a rastreabilidade. Horas: de 2 para 0. Pronto quando nenhum alarme fica sem sinal e nenhuma tarefa, teste ou documento cita a TASK-93 como obrigatória.
- **Depende de:** DEC-01
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#22); Wagner ainda não votou.

#### TASK-94: Manter o sinal de falha no histórico de alterações, feito junto com outros quatro, em 1 hora

**Simplificar**, versão 3, 2 → 1 h.

- **Justificativa:** Mantenho o sinal, porque uma falha no histórico é grave e precisa chegar a quem cuida do sistema. Reduzo só o tempo, porque são cinco tarefas quase iguais, cada uma com um sinal, e fazê-las juntas evita repetir a preparação.
- **O que se perde:** A folga de 1 hora. O sinal, o alarme e o teste continuam.
- **Rever se:** O aviso sair do plano de alarmes, ou o tempo real passar muito de 1 hora.
- **Próximo passo:** Fazer os cinco sinais no mesmo bloco de trabalho.
- **Instruções:** Faça as TASK-94, 95, 190, 191 e 192 num único bloco, depois das TASK-86, 100, 106 e 194, com o emissor de métricas da TASK-63 e um commit por tarefa. Emita a métrica de falha de gravação da trilha quando a operação é negada, como na ficha. Confirme que o alarme A-26 segue na TASK-48 e o TC-588 na TASK-221; se um deles saiu, pare e pergunte. Não mude alarme, teste nem rastreabilidade. Horas: de 2 para 1. Pronto quando o critério de aceite do backlog passa.
- **Aprovação:** Ichiro aprovou (#39); Wagner ainda não votou.

#### TASK-95: Manter o aviso de importação parada no meio, feito junto com outros quatro sinais, em 1 hora

**Simplificar**, versão 3, 2 → 1 h.

- **Justificativa:** Mantenho o aviso, porque uma importação incompleta pode deixar notas de fora sem ninguém perceber. Reduzo só o tempo, porque são cinco tarefas quase iguais, cada uma com um sinal, e fazê-las juntas evita repetir a preparação.
- **O que se perde:** A folga de 1 hora. O sinal, o alarme e o teste continuam.
- **Rever se:** A importação passar a ser rara, ou o tempo real passar muito de 1 hora.
- **Próximo passo:** Fazer os cinco sinais no mesmo bloco de trabalho.
- **Instruções:** Faça as TASK-94, 95, 190, 191 e 192 num único bloco, depois das TASK-86, 100, 106 e 194, com o emissor de métricas da TASK-63 e um commit por tarefa. Mantenha as ligações com TASK-66 e TASK-100, o alarme na TASK-48 e o teste na TASK-221. Não mude alarme, teste nem rastreabilidade. Horas: de 2 para 1. Pronto quando o critério de aceite do backlog passa.
- **Aprovação:** Ichiro aprovou (#39); Wagner ainda não votou.

#### TASK-189: Manter só os dois avisos que mostram algo fora do normal na conta da usuária

**Simplificar**, versão 2, 4 → 2 h.

- **Justificativa:** Decido manter dois dos quatro avisos. Ficam os que mostram algo fora do normal na conta da usuária, porque nenhum outro aviso faz isso. Saem os dois que só contam algo que outra proteção já resolveu na hora, como a DEC-01 definiu. Nenhuma proteção de acesso sai.
- **O que se perde:** Dois avisos sobre casos raros, que continuam gravados nos registros.
- **Rever se:** entrar uma segunda usuária, ou se o padrão de segurança exigir um dos avisos retirados.
- **Próximo passo:** Ajustar a tarefa para dois sinais, depois do aceite do pacote interno.
- **Instruções:** Só execute se TASK-189 e DEC-01 estiverem fechadas e se o pacote interno citado na DEC-01, fora deste repositório, tiver o aceite de quem responde pelos dados e pela arquitetura; peça a Ichiro. A lista dos dois sinais que saem fica nesse pacote. Antes, confirme que nenhum padrão do N3 obriga os que saem; se obrigar, pare e pergunte. Mantenha os outros dois, com alarme na TASK-48 e teste na TASK-221. Não mexa nas proteções de acesso. Se a TASK-171 estiver fechada como cortada, retire a dependência dela. Horas: de 4 para cerca de 2, a confirmar. Pronto quando cada sinal que fica tem alarme e teste, e nada cita os que saíram.
- **Depende de:** DEC-01
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#19); Wagner ainda não votou.

#### TASK-190: Manter o aviso de falha no registro de segurança, feito junto com outros quatro sinais, em 1 hora

**Simplificar**, versão 3, 2 → 1 h.

- **Justificativa:** Mantenho o aviso, porque os outros controles de segurança dependem de esse registro estar funcionando. Reduzo só o tempo, porque são cinco tarefas quase iguais, cada uma com um sinal, e fazê-las juntas evita repetir a preparação.
- **O que se perde:** A folga de 1 hora. O sinal, o alarme e o teste continuam.
- **Rever se:** Existir outro aviso independente que detecte a mesma falha, ou o tempo real passar muito de 1 hora.
- **Próximo passo:** Fazer os cinco sinais no mesmo bloco de trabalho.
- **Instruções:** Faça as TASK-94, 95, 190, 191 e 192 num único bloco, depois das TASK-86, 100, 106 e 194, com o emissor de métricas da TASK-63 e um commit por tarefa. Emita a métrica nas duas funções previstas na ficha. Mantenha o alarme na TASK-48 e o TC-592 na TASK-221. Não mude alarme, teste nem rastreabilidade. Horas: de 2 para 1. Pronto quando o critério de aceite do backlog passa.
- **Aprovação:** Ichiro aprovou (#39); Wagner ainda não votou.

#### TASK-191: Manter o aviso de consulta anormal de notas, feito junto com outros quatro sinais, em 1 hora

**Simplificar**, versão 3, 2 → 1 h.

- **Justificativa:** Mantenho o aviso, porque é o que distingue uma sessão roubada do uso normal. Reduzo só o tempo, porque são cinco tarefas quase iguais, cada uma com um sinal, e fazê-las juntas evita repetir a preparação.
- **O que se perde:** A folga de 1 hora. O sinal, o alarme e o teste continuam.
- **Rever se:** Surgir outro aviso que cubra a consulta em massa, ou o tempo real passar muito de 1 hora.
- **Próximo passo:** Fazer os cinco sinais no mesmo bloco de trabalho.
- **Instruções:** Faça as TASK-94, 95, 190, 191 e 192 num único bloco, depois das TASK-86, 100, 106 e 194, com o emissor de métricas da TASK-63 e um commit por tarefa. Emita o número de notas devolvidas por consulta, como na ficha. Mantenha o alarme na TASK-48 e o TC-593 na TASK-221. Não mude alarme, teste nem rastreabilidade. Horas: de 2 para 1. Pronto quando o critério de aceite do backlog passa.
- **Aprovação:** Ichiro aprovou (#39); Wagner ainda não votou.

#### TASK-192: Manter o aviso de acesso fora do caminho normal, feito junto com outros quatro sinais, em 1 hora

**Simplificar**, versão 3, 2 → 1 h.

- **Justificativa:** Mantenho o aviso, porque um acesso aberto por fora da entrada normal é sinal de invasão. Reduzo só o tempo, porque são cinco tarefas quase iguais, cada uma com um sinal, e fazê-las juntas evita repetir a preparação.
- **O que se perde:** A folga de 1 hora. O sinal, o alarme e o teste continuam.
- **Rever se:** Surgir outro aviso imediato que cubra esse caso, ou o tempo real passar muito de 1 hora.
- **Próximo passo:** Fazer os cinco sinais no mesmo bloco de trabalho.
- **Instruções:** Faça as TASK-94, 95, 190, 191 e 192 num único bloco, depois das TASK-86, 100, 106 e 194, com o emissor de métricas da TASK-63 e um commit por tarefa. A ficha da TASK-86 já cita este sinal: emita-o uma vez só. Mantenha a dependência da TASK-113, o alarme na TASK-48, TC-414 e TC-580. Não mude alarme, teste nem rastreabilidade. Horas: de 2 para 1. Pronto quando o critério de aceite do backlog passa.
- **Aprovação:** Ichiro aprovou (#39); Wagner ainda não votou.

#### TASK-97: Manter o cálculo da data de vencimento das notas e o cadastro das regras de vencimento

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o cálculo da data de vencimento das notas e o cadastro das regras, com até 4 horas. É parte central para a usuária deixar a planilha, e o registro de notas depende dele. A tarefa precisa seguir o padrão único de endereços já decidido. Do contrário, o trabalho não bate com os testes prontos e precisa ser refeito. Ela só começa quando terminar a revisão dos documentos de planejamento.
- **O que se perde:** Nada sai do plano. Só se troca a ordem de seguir o texto antigo pela de seguir o padrão já decidido.
- **Rever se:** a usuária mostrar no uso real que calcula o vencimento de outro jeito ou que quase nunca muda as regras.
- **Próximo passo:** Conferir as regras com a planilha real da usuária e confirmar que a lista de tarefas já usa o padrão de endereços.
- **Instruções:** Só comece quando TASK-97 estiver fechada e quando a pausa de implementação das DEC-08, DEC-09 e DEC-10 tiver terminado. Execute a TASK-97 conforme a ficha do backlog da etapa 09, mas use as rotas da especificação (draft_rest_apis.md, E5 e E6), no padrão /api/v1/regras-vencimento e /api/v1/regras-vencimento/{empresaEmissora}, como define a DEC-06. Siga esse padrão mesmo que a ficha mostre outro caminho. Se os testes TC-088 a 091 e TC-298 a 304 usarem outro caminho, pare e peça decisão. Pronto quando o critério de aceite da ficha passa.
- **Aprovação:** Ichiro aprovou (#22); Wagner ainda não votou.

#### TASK-98: Manter o registro de notas com proteção contra registro em dobro e no padrão único de endereços

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter o registro de notas, com até 8 horas. É o coração do sistema: sem ele, a usuária continua na planilha. Mantenho a proteção contra o registro em dobro, que outra decisão já preservou. Não há decisão formal para tirá-la. A tarefa segue o padrão único de endereços já decidido. Ela só começa quando terminar a revisão dos documentos de planejamento.
- **O que se perde:** Nada sai do plano. Cai a ordem de retirar a proteção contra registro em dobro, que contrariava outra decisão.
- **Rever se:** uma decisão formal cortar a proteção contra registro em dobro, ou se a usuária mostrar que registra notas de outro jeito.
- **Próximo passo:** Conferir os campos com a planilha real da usuária antes de começar.
- **Instruções:** Só comece quando TASK-98 estiver fechada e quando a pausa de implementação das DEC-08, DEC-09 e DEC-10 tiver terminado. Execute a TASK-98 conforme a ficha do backlog da etapa 09. Mantenha todas as dependências, inclusive a TASK-87 (chave contra envio repetido, mantida pela DEC-04). Use a rota da especificação no padrão /api/v1 (POST /api/v1/notas), como define a DEC-06, mesmo que a ficha mostre outro caminho. Se DECISOES.md trouxer decisão formal cortando a TASK-87, ou se alguma das TASK-61, 64, 97, 184 e 194 tiver saído, pare e peça decisão. Pronto quando o critério de aceite da ficha passa e as mitigações AM-15 e AM-16 seguem cobertas.
- **Aprovação:** Ichiro aprovou (#22); Wagner ainda não votou.

#### TASK-99: Manter antes do lançamento a contagem do prazo de guarda a cada mudança de nota

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a contagem do prazo de guarda antes do lançamento. O pedido de adiar parte de uma premissa errada. Ele diz que dá para calcular o prazo uma vez por ano, mas o plano pede recalcular a cada mudança de nota. Ele também esquece duas tarefas de limpeza que dependem desta. E a decisão geral sobre limpeza de dados já mandou manter essas rotinas no plano.
- **O que se perde:** Gasto até 4 horas do desenvolvedor antes do lançamento.
- **Rever se:** Revejo se o esforço real medido ficar muito acima de 4 horas ou se a regra do prazo de guarda mudar.
- **Próximo passo:** O desenvolvedor mede o esforço real e confirma quais tarefas dependem desta.
- **Instruções:** Só execute se esta decisão estiver aprovada lá. Mantenha a TASK-99 no plano de lançamento, com 4 horas. Confira que a lista de dependentes traz TASK-112, TASK-114, TASK-198, TASK-200 e TASK-210, e complete a lista se faltar alguma. Não remova dependências. Pronto quando a tarefa segue no plano de lançamento com a lista de dependentes completa.
- **Aprovação:** Ichiro aprovou (#22); Wagner ainda não votou.

#### TASK-100: Manter a importação da planilha de notas, com proteção contra envio em dobro, para o histórico e o uso mensal

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a importação da planilha, com até 8 horas. Ela traz o histórico de notas antes do uso e, depois, a planilha que chega todo mês, sem digitar de novo. A proteção contra envio em dobro fica obrigatória, como outra decisão já definiu, porque é ela que permite retomar uma importação interrompida. A tarefa segue o padrão único de endereços já decidido.
- **O que se perde:** Nada sai do plano. Cai a ordem de retirar a proteção contra envio em dobro, que deixava a tarefa incoerente.
- **Rever se:** a importação for usada só uma vez, ou se a planilha real não bater com o que a tarefa espera.
- **Próximo passo:** Testar uma planilha real da usuária antes de começar.
- **Instruções:** Só comece quando TASK-100 estiver fechada e quando a pausa de implementação das DEC-08, DEC-09 e DEC-10 tiver terminado. Execute a TASK-100 conforme a ficha do backlog da etapa 09. Mantenha todas as dependências, inclusive a TASK-87: a chave contra envio repetido é obrigatória na importação, como define a DEC-04. Use a rota da especificação no padrão /api/v1 (POST /api/v1/notas/importacoes), como define a DEC-06, mesmo que a ficha mostre outro caminho. Se a TASK-95 ou alguma das TASK-98, 184 e 194 tiver saído do plano, pare e peça decisão. Pronto quando o critério de aceite da ficha passa.
- **Aprovação:** Ichiro aprovou (#19); Wagner ainda não votou.

#### TASK-101: Enviar PDF com checagem do tipo e do tamanho, sem esperar a verificação de vírus

**Simplificar**, versão 3, 8 → 5 h.

- **Justificativa:** Decido simplificar o envio de PDF. A espera pela verificação de vírus sai, porque já decidi tirar essa verificação na TASK-38. O computador da usuária tem antivírus ativo. A mudança só vale depois do aceite de quem responde pelos dados e pela arquitetura. Ficam a checagem de tipo e tamanho e a proteção contra envio repetido.
- **O que se perde:** A verificação de vírus no envio, como na TASK-38.
- **Rever se:** a TASK-38 mudar, ou se outra pessoa passar a enviar arquivos.
- **Próximo passo:** Mudar o envio no mesmo passo da TASK-38.
- **Instruções:** Só execute se TASK-101 e TASK-38 estiverem fechadas e se as condições da TASK-38 estiverem cumpridas, inclusive o aceite do pacote interno. Sem isso, mantenha a tarefa como está no backlog da etapa 09, com 8 horas. Retire só a espera pelo resultado da varredura e os testes dela. Mantenha a política fixa de envio, a conferência de tamanho e de tipo pelo conteúdo e as dependências de TASK-87 e TASK-161. Horas: de 8 para cerca de 5, a confirmar. Pronto quando um PDF válido é aceito sem varredura e um arquivo de outro tipo é recusado.
- **Depende de:** TASK-38
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#28); Wagner ainda não votou.

#### TASK-102: Manter registrar e desfazer pagamento, ligado à proteção contra registro em dobro

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o registro e a reversão do pagamento, com 4 horas, com o texto corrigido. Esta função é central para a usuária largar a planilha. O texto anterior mandava tirar a ligação com a proteção contra registro em dobro, dizendo que ela ia sair. Só que essa proteção foi mantida por uma decisão geral. Por isso, a tarefa segue com essa ligação, como no plano.
- **O que se perde:** Nada da função. Perde-se só a ideia de soltar a tarefa da proteção contra registro em dobro.
- **Rever se:** uma decisão nova cortar a proteção contra registro em dobro, ou se a usuária mostrar que quase nunca desfaz pagamentos.
- **Próximo passo:** Usar o texto novo da tarefa e só programar quando a pausa geral de implementação terminar.
- **Instruções:** Só execute se TASK-102 estiver fechada e se a pausa de implementação da DEC-08 tiver terminado. Execute a tarefa do backlog da etapa 09, no repositório do sistema. Mantenha as dependências de TASK-87, TASK-98 e TASK-194, como no plano. Use as rotas no padrão com versão decidido na DEC-06. Pronto quando o critério de aceite original passa.
- **Aprovação:** Ichiro aprovou (#19); Wagner ainda não votou.

#### TASK-103: Dar baixa em até 49 notas por envio, tudo ou nada, mantendo a proteção contra envio repetido

**Simplificar**, versão 3, 8 → 4 h.

- **Justificativa:** Decido fazer a baixa numa gravação única por envio, com até 49 notas, e não 50, que pode passar do limite do banco. A usuária não perde a baixa do mês inteiro: ela seleciona até 200 notas, confirma uma vez, e a tela divide em partes. Mantenho a proteção contra envio repetido. Some a janela em que notas aparecem como pagas sem estar.
- **O que se perde:** O tudo ou nada vale para cada parte de até 49 notas, e não para a seleção inteira.
- **Rever se:** o volume passar de umas 300 notas por mês, ou a baixa de 200 notas demorar demais na tela.
- **Próximo passo:** Confirmar se o limite fica em 49 ou 48 e ajustar a tarefa e a regra de negócio da baixa.
- **Instruções:** Confirme no modelo de dados quantos itens a gravação da baixa leva além das notas e trilhas; use 49 notas por envio, ou 48 se a checagem de conta ativa entrar na mesma gravação. Reescreva TASK-103: baixa numa única transação, tudo ou nada, sem reversão. O servidor não conhece a seleção inteira: a divisão de até 200 notas em envios é da tela (TASK-135, DEC-02), com uma chave contra envio repetido por envio. A resposta de cada envio diz se ele entrou ou não. Mantenha a dependência de TASK-87. Atualize a BR-32: tudo ou nada por envio. A TASK-188 tem decisão própria. Não altere aqui as TASK-114, 135, 208 e 211; anote o que precisa mudar nelas. Horas: 4. Pronto quando ficha, horas, critério de aceite e BR-32 refletem esse escopo.
- **Aprovação:** Ichiro aprovou (#29); Wagner ainda não votou.

#### TASK-104: Manter cancelar nota, ligado à proteção contra registro em dobro

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o cancelamento de nota, com 4 horas, com o texto corrigido. Cancelar nota com motivo faz parte da rotina que hoje está na planilha. O texto anterior mandava tirar a ligação com a proteção contra registro em dobro, dizendo que ela ia sair. Essa proteção foi mantida por decisão geral. Por isso, a tarefa segue com essa ligação, como no plano.
- **O que se perde:** Nada da função. Perde-se só a ideia de soltar a tarefa da proteção contra registro em dobro.
- **Rever se:** uma decisão nova cortar a proteção contra registro em dobro, ou se a usuária mostrar que quase não cancela notas.
- **Próximo passo:** Usar o texto novo da tarefa e só programar quando a pausa geral de implementação terminar.
- **Instruções:** Só execute se TASK-104 estiver fechada e se a pausa de implementação da DEC-08 tiver terminado. Execute a tarefa do backlog da etapa 09, no repositório do sistema. Mantenha as dependências de TASK-87, TASK-98 e TASK-194, como no plano. Use as rotas no padrão com versão decidido na DEC-06. Pronto quando o critério de aceite original passa.
- **Aprovação:** Ichiro aprovou (#19); Wagner ainda não votou.

#### TASK-105: Manter editar nota, ligado à proteção contra registro em dobro

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a edição de nota, com 4 horas, com o texto corrigido. Corrigir uma nota lançada faz parte da rotina que hoje está na planilha. O texto anterior mandava tirar a ligação com a proteção contra registro em dobro, dizendo que ela ia sair. Essa proteção foi mantida por decisão geral. Por isso, a tarefa segue com essa ligação, como no plano.
- **O que se perde:** Nada da função. Perde-se só a ideia de soltar a tarefa da proteção contra registro em dobro.
- **Rever se:** uma decisão nova cortar a proteção contra registro em dobro, ou se a usuária mostrar que quase não corrige notas.
- **Próximo passo:** Usar o texto novo da tarefa e só programar quando a pausa geral de implementação terminar.
- **Instruções:** Só execute se TASK-105 estiver fechada e se a pausa de implementação da DEC-08 tiver terminado. Execute a tarefa do backlog da etapa 09, no repositório do sistema. Mantenha as dependências de TASK-87, TASK-98 e TASK-194, como no plano. Use as rotas no padrão com versão decidido na DEC-06. Pronto quando o critério de aceite original passa.
- **Aprovação:** Ichiro aprovou (#19); Wagner ainda não votou.

#### TASK-106: Consultar notas e total em aberto

**Manter**, versão 1, 8 h.

- **Justificativa:** Decido manter a consulta de notas e o total em aberto, com 8 horas. Ver as notas e quanto falta receber é o centro do controle que hoje está na planilha. Esta tarefa não depende de nenhuma regra em disputa. O endereço errado no plano já tem correção decidida no próprio plano, e o momento de programar segue a pausa geral. Por isso aprovo o parecer.
- **O que se perde:** Nada da função. Fica sem prova, por enquanto, que todos os filtros valem as 8 horas logo no início.
- **Rever se:** a usuária mostrar que só precisa da lista e do total, o que permite simplificar e cortar horas.
- **Próximo passo:** Programar a partir do plano já corrigido e só depois que a pausa geral de implementação terminar.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Função de negócio. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#18); Wagner ainda não votou.

#### TASK-193: Manter a consulta de notas que guarda dados pessoais fora do endereço, com 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter esta tarefa como está, com 4 horas. Ela é justamente a forma de consulta que guarda os dados pessoais fora do endereço da página, e a proposta de ficar só com ela não a reduz. Outra decisão geral mantém as duas formas de consulta. A outra forma já recusa dados pessoais no endereço. O texto da proposta ainda mistura um assunto diferente, sobre envio repetido.
- **O que se perde:** Nada se perde além da economia estimada de 3 horas, que vinha de um texto apontado para a tarefa errada.
- **Rever se:** Quando surgir uma proposta própria, clara e alinhada às decisões gerais, sobre juntar as duas formas de consulta.
- **Próximo passo:** Manter a tarefa no plano com o escopo e as horas atuais.
- **Instruções:** Mantenha todo o escopo atual de TASK-193 no backlog da etapa 09. Horas: 4. Não altere TASK-106 nem os testes ligados às duas consultas. Pronto quando a ficha, as horas e o critério de aceite de TASK-193 estão iguais aos atuais.
- **Aprovação:** Ichiro aprovou (#20); Wagner ainda não votou.

#### TASK-107: Manter detalhe, histórico e download da nota, com a regra do download seguindo a TASK-38

**Manter**, versão 3, 4 h.

- **Justificativa:** Decido manter o detalhe da nota, o histórico e o download do arquivo, com 4 horas. Hoje o download espera a verificação de vírus, que decidi tirar na TASK-38. A regra do download muda no mesmo passo que ela, e não antes. O computador da usuária tem antivírus ativo. A mudança só vale depois do aceite de quem responde pelos dados e pela arquitetura.
- **O que se perde:** Nada da função.
- **Rever se:** a TASK-38 mudar, ou se outra pessoa passar a enviar arquivos.
- **Próximo passo:** Mudar a regra do download junto com a TASK-38.
- **Instruções:** Só execute se TASK-107 estiver fechada e quando a pausa de implementação da DEC-08 terminar. Execute a tarefa do backlog da etapa 09, com as rotas no padrão com versão da DEC-06. Se a TASK-38 estiver fechada e com as condições cumpridas, retire a exigência da etiqueta da varredura no download, no mesmo passo dela. Se não, mantenha a exigência. Mantenha a entrega só como anexo. Pronto quando o critério de aceite passa e um PDF válido pode ser baixado.
- **Aprovação:** Ichiro aprovou (#28); Wagner ainda não votou.

#### TASK-245: Manter a lista curta de destinos externos que o sistema pode chamar

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa. Ela limita a quais serviços externos o sistema pode se conectar, e essa limitação fica no próprio programa. O parecer fala de outra coisa, a porta de entrada, e por isso não pode valer como está. Como são poucos destinos, a lista é curta e fácil de manter. Seis tarefas dependem dela, e a decisão geral que o parecer cita não a inclui entre os cortes.
- **O que se perde:** Gasto até 4 horas de desenvolvimento que poderiam ir para outra tarefa.
- **Rever se:** Quando a rede passar a fazer essa limitação, ou se um parecer próprio mostrar que uma versão mais simples basta.
- **Próximo passo:** Manter a tarefa no plano como está e não mexer nas seis tarefas que dependem dela.
- **Instruções:** Mantenha a TASK-245 no backlog da etapa 09 como está, com até 4 h e prioridade Alta. Não retire a dependência de TASK-153, 186, 187, 218, 220 e 246, e não altere TC-574 nem TC-575. Uma simplificação só entra com parecer próprio, depois de ler a seção PA r13 §6, o PAD-WF-SEG-010 e a barreira técnica de DEC-07. Pronto quando o critério de aceite da TASK-245 for cumprido.
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

#### TASK-195: Manter a entrega do site da usuária, com proteções do navegador e página do link de acesso

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa que entrega o site à usuária, mas com um texto novo. O texto antigo dizia que todas as outras tarefas dependem dela. Isso não é verdade: só três dependem. A tarefa entrega as telas, liga proteções de segurança do navegador e abre a página do link de primeiro acesso. A usuária precisa disso para usar o sistema. As 4 horas são um limite máximo, não uma medida.
- **O que se perde:** Nada no sistema. Só sai o texto antigo, que exagerava a importância da tarefa.
- **Rever se:** a forma de entregar o site mudar, ou se o limite de tamanho dos arquivos deixar de servir.
- **Próximo passo:** Conferir no registro de decisões se a pausa da implementação acabou e então executar a tarefa.
- **Instruções:** Só execute se TASK-195 estiver fechada e se a pausa da implementação das DEC-08, DEC-09 e DEC-10 já tiver acabado. Siga a ficha da TASK-195 no backlog da etapa 09: entregar o site e os arquivos com os cabeçalhos de segurança e de cache previstos, os binários dentro do limite de tamanho e a rota /acesso. Pronto quando o critério de aceite da ficha passa e os testes ligados a ela (TC-556, TC-558 e TC-631) passam. Se as cópias do backlog divergirem, pare e pergunte qual vale.
- **Aprovação:** Ichiro aprovou (#20); Wagner ainda não votou.

#### TASK-196: Manter o roteiro que cria a conta da usuária e gera o link de primeiro acesso

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o roteiro que cria a conta da usuária e gera o link de primeiro acesso. O texto antigo dizia que esta tarefa faz o login com segundo fator e controla as sessões. Ela não faz isso. Ela só cria a conta e o link, que vale 24 horas e serve para a usuária criar a senha e cadastrar o autenticador. A proteção do login fica em outra parte do plano. Sem este roteiro, a usuária não entra pela primeira vez.
- **O que se perde:** Nada no sistema. Sai a ideia errada de que esta tarefa sozinha protege o login.
- **Rever se:** o grupo adotar um login único para todos, ou se houver mais de uma usuária.
- **Próximo passo:** Executar este roteiro depois das tarefas de login e de link de acesso, quando o plano liberar.
- **Instruções:** Só execute se TASK-196 estiver fechada, se a pausa da implementação das DEC-08, DEC-09 e DEC-10 tiver acabado e se TASK-82, 184, 187 e 194 seguirem mantidas ou prontas. Siga a ficha da TASK-196: roteiro que cria a conta e gera o link de uso único, conforme BR-02 e BR-50, com modo de simulação, proteção contra execução em dobro e trilha gravada na mesma operação. Não construa aqui a tela de login nem o controle de sessão. Pronto quando o modo de simulação termina com sucesso sem gravar nada e o teste da TASK-210 passa.
- **Depende de:** TASK-82
- **Aprovação:** Ichiro aprovou (#20); Wagner ainda não votou.

#### TASK-197: Manter o roteiro de desativar conta com todas as travas de segurança atuais

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido não aprovar a redução e manter a tarefa como está. Ela já faz só o que o parecer pede: desativa a conta e encerra as sessões de uma vez. O resto são travas: registro de quem fez, proteção contra repetir a ação, ensaio sem gravar e acesso com confirmação extra. O parecer não diz qual trava sairia. Cortar sem saber o quê enfraquece a proteção que o projeto decidiu manter.
- **O que se perde:** Perde-se uma economia de até 2 horas, que era só estimada e nunca foi medida.
- **Rever se:** Quando alguém apontar por escrito uma trava repetida nesta tarefa, ou quando o login passar a ser único para todo o grupo.
- **Próximo passo:** Manter a tarefa no plano com o texto, as horas e o critério de aceite atuais.
- **Instruções:** Não reduza escopo nem horas. Mantenha a tarefa como está no backlog da etapa 09, no repositório do ERP (docs/specs/09-task-breakdown/draft_task_backlog.md): mesma descrição, tamanho M (até 4 h), mesmo critério de aceite e mesmas dependências. Se algum texto de escopo menor já tiver sido aplicado, restaure o original. Pronto quando a tarefa no backlog estiver igual à versão original, sem menção a escopo menor.
- **Aprovação:** Ichiro aprovou (#20); Wagner ainda não votou.

#### TASK-198: Manter antes do lançamento o roteiro manual de anonimização de cliente

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o roteiro de anonimização de cliente antes do lançamento. Ele já é a versão manual e enxuta que o encarregado de dados aprovou. O atendimento a pedidos de titulares depende dele. Cliente que fica sem nenhuma nota é anonimizado na rotina anual seguinte, sem esperar 5 anos. E o histórico pode trazer notas já vencidas. A decisão geral sobre limpeza de dados mandou manter essas rotinas.
- **O que se perde:** Gasto até 4 horas do desenvolvedor antes do lançamento.
- **Rever se:** Revejo se a decisão geral sobre limpeza de dados mudar ou se o esforço real ficar muito acima de 4 horas.
- **Próximo passo:** O desenvolvedor mede o esforço real e alguém confirma a data da nota mais antiga do histórico.
- **Instruções:** Só execute se esta decisão estiver aprovada lá. Mantenha a TASK-198 no plano de lançamento, com 4 horas. Não remova as dependências de TASK-156, TASK-210 e TASK-227, nem a dependência dela em TASK-99. Pronto quando a tarefa segue no plano de lançamento com as dependências intactas.
- **Aprovação:** Ichiro aprovou (#20); Wagner ainda não votou.

#### TASK-199: Adiar para depois do primeiro lançamento o roteiro que esconde os dados da conta da usuária

**Adiar**, versão 3, 4 h.

- **Justificativa:** Decido adiar este roteiro. Antes eu o mantive para não mexer nos testes e no guia duas vezes. Esse ajuste é pequeno, e o roteiro só teria uso 5 anos depois de a conta ser desativada. Prefiro que o primeiro lançamento tenha só o que vai ser usado.
- **O que se perde:** Ter o roteiro pronto desde o lançamento.
- **Rever se:** O encarregado de dados não aceitar o adiamento, ou o prazo de 5 anos mudar.
- **Próximo passo:** Registrar a data limite para fazer o roteiro.
- **Instruções:** Só execute se TASK-199 e DEC-03 estiverem fechadas nas versões atuais e se o encarregado de dados tiver aceitado o adiamento por escrito; sem isso, vale o plano original. Mova a TASK-199 para depois do primeiro deploy, com prazo final de 4 anos após a data dele. Não corte a tarefa nem reutilize o ID; mantenha descrição, 4 horas, critério de aceite e dependências. O TC-319 sai do aceite da TASK-210 no lançamento e passa a ser executado junto com esta tarefa; ele não conta como falha no Go/No-Go do primeiro deploy, e o motivo fica registrado lá. TC-442 e TC-615 continuam no lançamento pelas TASK-211 e 121. A TASK-197 continua no lançamento e elimina as credenciais na desativação. Se a TASK-206 chamar este roteiro na conferência após restauração, o passo é pulado enquanto ele não existir, com aviso na saída. Pronto quando a tarefa está fora do primeiro deploy, com data limite registrada.
- **Depende de:** DEC-03
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#41); Wagner ainda não votou.

#### TASK-200: Adiar para depois do primeiro lançamento o roteiro que apaga registros antigos do histórico de operações

**Adiar**, versão 3, 4 h.

- **Justificativa:** Decido adiar este roteiro. Antes eu o mantive por dúvida sobre as notas antigas. Conferi a regra: o prazo conta do dia em que o sistema gravou o registro, e não da data da nota. Então não há nada para apagar nos primeiros 5 anos. Até lá, nenhum acesso precisa poder apagar o histórico, o que também é mais seguro.
- **O que se perde:** Ter o roteiro pronto desde o lançamento.
- **Rever se:** O encarregado de dados não aceitar o adiamento, o prazo de 5 anos mudar, ou o sistema receber registros com data anterior ao lançamento.
- **Próximo passo:** Garantir que os registros já nasçam com a marca usada para achá-los depois.
- **Instruções:** Só execute se TASK-200 e DEC-03 estiverem fechadas nas versões atuais e se o encarregado de dados tiver aceitado o adiamento por escrito; sem isso, vale o plano original. Mova a TASK-200 para depois do primeiro deploy, com prazo final de 4 anos após a data dele. Não corte a tarefa nem reutilize o ID; mantenha descrição, 4 horas, critério de aceite e dependências, inclusive a da TASK-99. Mantenha no lançamento o índice gsi-auditoria-expurgo e a gravação das chaves dele: sem isso, os registros antigos não serão encontrados depois. O TC-468 e o passo 3 do TC-316 passam a ser executados junto com esta tarefa; os passos 1 e 2 do TC-316 ficam na TASK-210. No primeiro deploy, não dê ao papel dos roteiros a permissão de apagar itens da tabela auditoria; ela entra com esta tarefa. Se a TASK-206 chamar este roteiro, o passo é pulado enquanto ele não existir, com aviso na saída. Pronto quando a tarefa está fora do primeiro deploy, com data limite registrada.
- **Depende de:** DEC-03
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#41); Wagner ainda não votou.

#### TASK-201: Manter antes do lançamento o roteiro que registra pedidos de titulares não atendidos

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o roteiro que registra pedidos de titulares que não podem ser atendidos. Um pedido pode chegar no primeiro dia. Se as notas ainda estiverem no prazo de guarda, o pedido precisa ficar registrado no sistema com canal e data. O guia de atendimento a pedidos depende deste roteiro. O registro manual paralelo que o pedido de adiar sugere não tem aval do encarregado de dados.
- **O que se perde:** Gasto até 4 horas do desenvolvedor antes do lançamento, num roteiro mais simples que os outros.
- **Rever se:** Revejo se a decisão geral sobre limpeza de dados mudar ou se o esforço real ficar muito acima de 4 horas.
- **Próximo passo:** O desenvolvedor confirma que este roteiro cobre o pedido recusado por nota no prazo e mede o esforço.
- **Instruções:** Só execute se esta decisão estiver aprovada lá. Mantenha a TASK-201 no plano de lançamento, com 4 horas. Não remova as dependências de TASK-156, TASK-210 e TASK-227. Pronto quando a tarefa segue no plano de lançamento com as dependências intactas.
- **Aprovação:** Ichiro aprovou (#20); Wagner ainda não votou.

#### TASK-202: Manter o roteiro que entrega ao cliente os dados dele, completo e sem esperar outra decisão

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido não aprovar e manter a tarefa como está, sem depender da decisão sobre limpeza de dados antigos. Uma consulta simples não cumpre a regra de atendimento ao cliente que pede seus dados: o que entra no arquivo, o registro antes da entrega, a entrega protegida e o prazo de 15 dias. A ligação com a limpeza não aparece em nenhum documento. O roteiro de atendimento já depende desta tarefa como está.
- **O que se perde:** Perde-se uma economia de até 2 horas, que era só estimada e não foi medida.
- **Rever se:** Quando mudarem os dados guardados, os fornecedores ou a regra de atendimento, com aval do encarregado de dados.
- **Próximo passo:** Manter a tarefa no plano com o texto, as horas e o critério de aceite atuais, sem a condição ligada à limpeza.
- **Instruções:** Só execute se TASK-202 estiver fechada com esta versão; não espere nenhuma outra decisão. Não reduza escopo nem horas. Mantenha a tarefa como está no backlog da etapa 09, no repositório do ERP (docs/specs/09-task-breakdown/draft_task_backlog.md): mesma descrição, tamanho M (até 4 h), mesmo critério de aceite e mesmas dependências. Se alguma condição ligada à DEC-03 ou texto de escopo menor já tiver sido aplicado, retire. Pronto quando a tarefa no backlog estiver igual à versão original e sem condição ligada à DEC-03.
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

#### TASK-203: Manter antes do lançamento o roteiro de troca de emergência da chave que protege dados pessoais

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter antes do lançamento o roteiro de troca de emergência da chave que protege os dados pessoais. A decisão geral de segurança manteve o nível atual e só cortou trabalho repetido. Esta tarefa não está entre os cortes. A justificativa do adiamento fala de outro assunto. Sem um roteiro testado, uma troca feita às pressas pode duplicar registros de clientes.
- **O que se perde:** Gasto até 4 horas do único desenvolvedor antes do lançamento.
- **Rever se:** a regra de segurança aceitar um roteiro mais simples, com o sistema parado, ou se a decisão geral liberar esta tarefa por escrito.
- **Próximo passo:** Manter a tarefa no plano, antes do lançamento.
- **Instruções:** Mantenha a TASK-203 no plano antes do lançamento, com 4 horas e com a prioridade e as dependências atuais, inclusive como pré-requisito de TASK-210 e TASK-227. Não altere critérios de aceite, testes nem rastreabilidade ligados a ela. Anote, sem corrigir aqui, que o caso de teste TC-469 aparece ligado a dois roteiros diferentes e precisa de correção à parte. Pronto quando o backlog mostra a TASK-203 antes do lançamento, com 4 horas e as mesmas dependências.
- **Aprovação:** Ichiro aprovou (#26); Wagner ainda não votou.

#### TASK-204: Manter a carga de dados com cópia de segurança antes e trava contra repetir a mesma carga

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido não aprovar e manter a tarefa como está. Ela não é só carregar 3 regras: é o mecanismo que roda cargas de dados com segurança. Ele faz uma cópia de segurança antes, limita o que a carga pode alterar e impede rodar a mesma carga duas vezes. A limpeza antes de entrar em uso roda essa carga de novo. As tarefas da cópia e do limite não foram cortadas por nenhuma decisão.
- **O que se perde:** Perde-se uma economia de até 3 horas, que era só estimada e não foi medida.
- **Rever se:** Quando houver mais de uma pessoa fazendo entregas, entregas toda semana, ou se a cópia de segurança antes das cargas sair do plano.
- **Próximo passo:** Manter a tarefa no plano com o texto, as horas, o critério de aceite e as ligações atuais.
- **Instruções:** Se DECISOES.md registrar a retirada de TASK-177 ou TASK-183, pare e avise, sem editar. Não reduza escopo nem horas. Mantenha a tarefa como está no backlog da etapa 09, no repositório do ERP (docs/specs/09-task-breakdown/draft_task_backlog.md): mesmo título, mesma descrição, tamanho M (até 4 h), mesmo critério de aceite e as dependências TASK-177, 183, 184 e 194. Se algum texto de escopo menor já tiver sido aplicado, restaure o original. Pronto quando a tarefa no backlog estiver igual à versão original, com as quatro dependências.
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

#### TASK-205: Manter a limpeza dos dados de teste antes da carga real, só com a trava de produção ativa

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a limpeza dos dados de teste antes de carregar as notas reais, mas sempre atrás da trava de produção. O texto antigo mandava tirar essa trava e falava de outro assunto. A limpeza apaga tabelas e arquivos inteiros. Sem a trava, um engano de ambiente pode apagar dados reais. Se a trava for cortada em outra decisão, esta limpeza espera até existir outra trava aprovada.
- **O que se perde:** A limpeza pode atrasar se a trava de produção não estiver pronta ou for cortada.
- **Rever se:** os testes passarem a rodar num ambiente separado, sem tocar o sistema final.
- **Próximo passo:** Fazer a limpeza só depois que a trava de produção, que decidi manter, estiver pronta.
- **Instruções:** Só execute se TASK-205 estiver fechada, se a pausa da implementação das DEC-08, DEC-09 e DEC-10 tiver acabado e se a trava comum de produção (TASK-244) estiver mantida e pronta. Se TASK-244 foi cortada, não execute: pare e peça uma trava substituta aprovada, com mudança explícita do critério de aceite da TASK-205 e da TASK-225. Siga a ficha da TASK-205: abortar se o ambiente ou a autorização registrada não conferirem, esvaziar as tabelas e arquivos previstos, conferir que ficaram vazios e reaplicar as regras de vencimento e o item de controle. A execução real acontece pela TASK-225, depois dos testes e antes da carga do histórico. Pronto quando a trava passa e o critério de aceite da ficha passa.
- **Depende de:** TASK-244
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

#### TASK-206: Manter o roteiro automático que confere o banco após uma restauração, feito junto com o manual

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa. Ela cria um roteiro automático que, depois de restaurar o banco, confere se não há notas duplicadas nem histórico faltando. O manual de restauração só descreve esse roteiro, não o substitui. A conferência final antes de liberar o sistema exige que ele rode sem erro. Trocar isso por passos à mão, feitos por uma pessoa só durante uma emergência, aumenta a chance de erro.
- **O que se perde:** Gasto até 4 horas de desenvolvimento que poderiam ir para outra tarefa.
- **Rever se:** Quando o banco ou o volume de notas mudarem a ponto de mudar o jeito de restaurar.
- **Próximo passo:** Fazer o roteiro automático junto com o manual de restauração, num só passo, sem mexer na conferência final.
- **Instruções:** Mantenha a TASK-206 no backlog da etapa 09 como está, com até 4 h e prioridade Alta. Não retire a dependência de TASK-230 e TASK-224, e não altere TC-626 nem TC-627. Se possível, implemente a TASK-206 junto com o runbook da TASK-230. Pronto quando 'bash scripts/pos-restauracao.sh --simular' terminar com exit 0 e o critério da TASK-224 continuar valendo.
- **Aprovação:** Ichiro aprovou (#21); Wagner ainda não votou.

### QA Backend

#### TASK-207: Manter a base dos testes de integração com o escopo e as 8 horas atuais

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a base dos testes como está, com 8 horas. Ela é a fundação de 15 outras tarefas de teste. O parecer manda cortar partes, mas não diz quais. Também não mostra de onde vem a economia de 2 horas. Cortar sem saber o que sai pode obrigar as tarefas seguintes a refazer o que faltou, e isso custa mais que 2 horas.
- **O que se perde:** Deixo de economizar até 2 horas agora, numa estimativa que não tem conta por trás.
- **Rever se:** Quando alguém listar o que sairia da base e mostrar que nenhuma tarefa seguinte precisa disso.
- **Próximo passo:** Seguir com a tarefa como está no plano e só reabrir o tema com uma lista concreta do que sairia.
- **Instruções:** Não altere a TASK-207: escopo, horas (8) e critério de aceite ficam como estão no backlog da etapa 09. Confirme que ela continua reaproveitando o módulo de tabelas da TASK-175, sem cópia própria. Pronto quando a TASK-207 no backlog estiver igual à versão atual.
- **Aprovação:** Ichiro aprovou (#26); Wagner ainda não votou.

#### TASK-108: Teste de contrato da API

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido manter esta tarefa, com até 4 horas. Ela cria uma conferência automática de que cada resposta do sistema segue a descrição técnica combinada. Sete outras tarefas de teste dependem dela, então ela é a base do resto. A correção dos endereços na lista de tarefas já está em outra decisão geral, e a implementação só começa depois que os pareceres fecharem.
- **O que se perde:** Gasto até 4 horas, mais o trabalho de manter a conferência sempre que a descrição técnica do sistema mudar.
- **Rever se:** manter a conferência der mais trabalho do que os erros que ela encontra, ou se a nova baixa em lote mudar a descrição técnica.
- **Próximo passo:** Confirmar que a descrição técnica já segue a nova baixa em lote antes de rodar a conferência completa.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Evita divergência entre tela, API e documento. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#24); Wagner ainda não votou.

#### TASK-110: Manter os roteiros de teste com a conferência automática de cada caso previsto, em 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter os roteiros de teste completos, com 4 horas. O corte tiraria a conferência automática que avisa quando um teste previsto não rodou. Essa conferência vem de uma regra do padrão interno e é exigida para fechar a fase. Ela serve a seis fases do projeto, não só a esta. Sem ela, um teste esquecido passa sem aviso, ou alguém confere na mão, o que custa mais que as 2 horas poupadas.
- **O que se perde:** Deixo de economizar 2 horas nesta tarefa.
- **Rever se:** surgir outro jeito automático de avisar quando um teste previsto não rodou.
- **Próximo passo:** Seguir com a tarefa como está no plano, sem mudar o texto nem as horas.
- **Instruções:** Não altere a TASK-110: os dois roteiros, a conferência de cada caso de teste pelo número, as horas (4) e o critério de aceite ficam como estão no backlog da etapa 09. Pronto quando a TASK-110 no backlog estiver igual à versão atual.
- **Aprovação:** Ichiro aprovou (#25); Wagner ainda não votou.

#### TASK-111: Manter os dados de teste com as 3 contas, as 8 notas e as 8 horas atuais

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter os dados de teste como estão, com 8 horas. O parecer pede poucas contas e notas, mas o plano já tem só 3 contas e 8 notas. Cada conta mostra uma situação diferente que os testes precisam. A tarefa também inclui proteções e conferências desses dados, e o parecer não diz como tudo caberia em 3 horas. Cortar mais pode obrigar as outras tarefas a criar seus próprios dados.
- **O que se perde:** Deixo de economizar 5 horas que, pelo que conferi, não têm de onde sair sem perder algo.
- **Rever se:** alguém mostrar um item dos dados de teste que nenhuma tarefa usa.
- **Próximo passo:** Seguir com a tarefa como está no plano, sem mudar o texto nem as horas.
- **Instruções:** Não altere a TASK-111: itens do seed, horas (8) e critério de aceite ficam como estão no backlog da etapa 09. Pronto quando a TASK-111 no backlog estiver igual à versão atual.
- **Aprovação:** Ichiro aprovou (#25); Wagner ainda não votou.

#### TASK-112: Cortar a tarefa separada de testes das regras de negócio, porque os casos já estão em outras tarefas

**Cortar**, versão 2, 4 → 0 h.

- **Justificativa:** Decido cortar esta tarefa. Antes eu a mantive com a ressalva de escolher um único dono para os casos repetidos. Fiz essa comparação: os cinco testes já estão em outras tarefas, e o teste dos feriados também. O que sai é a tarefa separada, não os testes.
- **O que se perde:** Nenhum teste. Sai só o tempo reservado para repetir os mesmos casos.
- **Rever se:** Um dos cinco testes perder o dono, ou um erro de vencimento escapar para a usuária.
- **Próximo passo:** Conferir os donos dos cinco casos e só então remover a tarefa.
- **Instruções:** Só execute se TASK-112 e TASK-211 estiverem fechadas nas versões atuais. Antes de remover, confirme no backlog da etapa 09 que TC-082 e TC-083 seguem no aceite da TASK-113, que TC-470, TC-471 e TC-472 seguem no aceite da TASK-211 e que o teste dos feriados de 2026 e 2027 segue no aceite da TASK-97. Se algum faltar, pare e pergunte. Depois, remova a TASK-112 e risque o ID, sem reutilizá-lo. Tire a TASK-112 da lista de dependentes das outras tarefas, inclusive da TASK-99, e ajuste a rastreabilidade. A cobertura mínima de 60% continua valendo para toda tarefa com código. Horas: de 4 para 0. Pronto quando os cinco casos têm um único dono e nada cita a TASK-112.
- **Depende de:** TASK-211
- **Aprovação:** Ichiro aprovou (#37); Wagner ainda não votou.

#### TASK-113: Manter os testes de entrada no sistema e de sessão, com até 8 horas

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter os testes de entrada no sistema e de sessão, com até 8 horas, porque é a área mais sensível e os dados são financeiros. Corrigi o texto porque o anterior manda retirar a ligação com a tarefa que registra sessões desconhecidas e, ao mesmo tempo, exige um caso de teste que depende dela. Mantenho a ligação enquanto essa tarefa estiver no plano. Se ela sair, o caso sai junto.
- **O que se perde:** Gasto até 8 horas, e alguns casos seguem repetidos com os testes do próprio login até alguém escolher um dono.
- **Rever se:** o grupo adotar um login corporativo único, ou se a tarefa que registra sessões desconhecidas sair do plano.
- **Próximo passo:** Manter a ligação com a tarefa que registra sessões desconhecidas, que também decidi manter.
- **Instruções:** Comece só depois que o parecer de TASK-113 estiver votado e o backlog da etapa 09 estiver alinhado à DEC-06 (rotas de autenticação em /api/auth/ sem versão). Execute TASK-113 com o escopo do backlog: acesso de E1 a E4 e E20 a E23, autorização, sessão e limites de uso. Mantenha a dependência de TASK-192 enquanto ela estiver no plano. Se DECISOES.md registrar a saída de TASK-192, retire essa dependência e retire TC-414 do critério de aceite desta tarefa. Pronto quando a suíte de acesso passa com todos os casos que ficaram no critério de aceite.
- **Aprovação:** Ichiro aprovou (#25); Wagner ainda não votou.

#### TASK-114: Escrever os testes de registro, edição e pagamento junto com o código e usar esta tarefa só para conferir

**Simplificar**, versão 3, 8 → 2 h.

- **Justificativa:** Decido escrever estes testes junto com o código, em vez de deixá-los para uma fase depois. Comparei caso a caso: os 67 testes já são exigidos nas cinco tarefas que criam essas funções. Sem os testes, elas nem poderiam ser dadas por prontas. Aqui fica a conferência final, com todos rodando juntos.
- **O que se perde:** A folga de 6 horas, que pode voltar em parte para as tarefas de desenvolvimento.
- **Rever se:** Um defeito escapar para a usuária, ou as tarefas de desenvolvimento estourarem as horas por causa dos testes.
- **Próximo passo:** Colocar a base de testes antes dessas tarefas na ordem do plano.
- **Instruções:** Só execute se TASK-114 estiver fechada com esta versão e se o backlog da etapa 09 estiver alinhado à DEC-02 e à DEC-06. Os casos do aceite atual da TASK-114 passam a ser escritos em TASK-97, 98, 102, 104 e 105, que já os exigem; o comando de aceite de cada uma precisa rodar esses arquivos de teste. A base de testes (TASK-207, TASK-110, TASK-108 e TASK-111) passa a vir antes de TASK-97, 98, 100, 101, 102, 104, 105, 106 e 107 na ordem do plano; só a ordem muda, com escopo, horas e aceite das quatro iguais. Se as horas das tarefas de desenvolvimento não previam escrever esses testes, meça a diferença e avise os decisores antes de executar. Na TASK-114, rode a suíte de notas inteira, confira cada caso pelo número e escreva só o que faltar. Os casos de contrato seguem na TASK-108. Mantenha as dependências de TASK-87 e TASK-99 enquanto elas estiverem no plano. Horas: de 8 para 2. Pronto quando todos os casos do aceite atual passam juntos e cada um tem um único dono.
- **Depende de:** DEC-02, DEC-06
- **Aprovação:** Ichiro aprovou (#37); Wagner ainda não votou.

#### TASK-115: Escrever os testes de importação e de PDF junto com o código e usar esta tarefa só para conferir

**Simplificar**, versão 4, 8 → 2 h.

- **Justificativa:** Decido escrever estes testes junto com o código. Comparei caso a caso: os 29 já são exigidos nas tarefas de importação e de envio do PDF. Aqui fica a conferência final. A parte da verificação de vírus continua ligada à TASK-38: só sai se ela sair, com o aceite de quem responde pelos dados e pela arquitetura.
- **O que se perde:** A folga de horas desta tarefa, que pode voltar em parte para as tarefas de desenvolvimento.
- **Rever se:** A TASK-38 mudar, outra pessoa passar a enviar arquivos, ou um defeito de importação escapar para a usuária.
- **Próximo passo:** Colocar a base de testes antes das tarefas de importação e de PDF.
- **Instruções:** Os casos do aceite atual da TASK-115 passam a ser escritos em TASK-100 e TASK-101, que já os exigem; o comando de aceite de cada uma precisa rodar esses arquivos de teste. A base de testes (TASK-207, TASK-110, TASK-108 e TASK-111) passa a vir antes de TASK-97, 98, 100, 101, 102, 104, 105, 106 e 107 na ordem do plano; só a ordem muda, com escopo, horas e aceite das quatro iguais. Se as horas das tarefas de desenvolvimento não previam escrever esses testes, meça a diferença e avise os decisores antes de executar. Na TASK-115, rode a suíte de importação e PDF inteira, confira cada caso pelo número e escreva só o que faltar. Só retire os casos da varredura de PDFs se a TASK-38 estiver fechada e com as condições cumpridas, inclusive o aceite do pacote interno; nesse caso, inclua o download de um PDF válido sem varredura. Mantenha sempre os de importação, tipo pelo conteúdo, tamanho e entrega como anexo. Os casos de contrato seguem na TASK-108. Horas: de 8 para 2. Pronto quando todos os casos que ficam passam juntos e cada um tem um único dono.
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#37); Wagner ainda não votou.

#### TASK-116: Escrever os testes de consulta e histórico junto com o código e deixar aqui a conferência e cinco casos

**Simplificar**, versão 2, 4 → 2 h.

- **Justificativa:** Decido escrever a maior parte destes testes junto com o código. Antes eu mantive a tarefa com a ressalva de escolher um único dono para os casos repetidos. Fiz a comparação: 23 dos 28 já são exigidos nas tarefas de consulta e de detalhe. Os cinco da busca por cliente e serviço ficam aqui, porque aquela tarefa já conta com esta.
- **O que se perde:** A folga de 2 horas, que pode voltar em parte para as tarefas de desenvolvimento.
- **Rever se:** Um defeito de consulta escapar para a usuária, ou as horas das tarefas de consulta estourarem por causa dos testes.
- **Próximo passo:** Colocar a base de testes antes das tarefas de consulta.
- **Instruções:** TC-163 a TC-167, TC-169 a TC-178, TC-312 a TC-315, TC-332, TC-455, TC-456 e TC-457 passam a ser escritos em TASK-106 e TASK-107, que já os exigem; o comando de aceite de cada uma precisa rodar esses arquivos de teste. TC-168, TC-311, TC-453, TC-454 e TC-459 são escritos na TASK-116. A base de testes (TASK-207, TASK-110, TASK-108 e TASK-111) passa a vir antes de TASK-97, 98, 100, 101, 102, 104, 105, 106 e 107 na ordem do plano; só a ordem muda, com escopo, horas e aceite das quatro iguais. Se as horas das tarefas de desenvolvimento não previam escrever esses testes, meça a diferença e avise os decisores antes de executar. Na TASK-116, rode também a suíte de consulta inteira, confira cada caso pelo número e escreva o que faltar. Mantenha os casos de download do PDF só como anexo. Os casos de contrato seguem na TASK-108. Horas: de 4 para 2. Pronto quando os 28 casos passam juntos e cada um tem um único dono.
- **Aprovação:** Ichiro aprovou (#37); Wagner ainda não votou.

#### TASK-117: Manter as tabelas de erro completas e a ligação com a proteção contra registro em dobro

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter as tabelas de erro completas, com 4 horas, e a ligação com a proteção contra registro em dobro. O parecer tira essa ligação sem pôr isso como condição, e uma decisão geral já manteve essa proteção. Ele também não diz o que é uma amostra por tipo de erro. Assim, podem ficar sem teste a ordem dos erros e o limite de tentativas, que faz parte do nível de segurança atual.
- **O que se perde:** Deixo de economizar 2 horas, numa estimativa que não tem conta por trás.
- **Rever se:** a proteção contra registro em dobro sair por decisão fechada, ou se alguém listar quais casos de erro são repetidos.
- **Próximo passo:** Manter a tarefa e corrigir no plano a referência de dois testes que aponta para a tarefa errada.
- **Instruções:** Mantenha a TASK-117 com escopo, horas (4) e critério de aceite atuais do backlog da etapa 09 (TC-198 a TC-213, TC-215, TC-216 e TC-217) e mantenha a dependência da TASK-87. Se DECISOES.md registrar decisão fechada que retira a TASK-87, retire só essa ligação. No critério da TASK-87, troque 'TC-185, TC-189 (via TASK-117)' pela tarefa de contrato que de fato cobre E7 e E11 no grupo da TASK-108, depois de conferir qual é. Sugestão de execução: escreva a TASK-117 como uma suíte única guiada por tabela de casos. Faça a edição dentro da regra de mudança do planejamento que estiver valendo em DECISOES.md. Pronto quando a TASK-117 estiver igual à versão atual e o critério da TASK-87 apontar para a tarefa certa.
- **Aprovação:** Ichiro aprovou (#25); Wagner ainda não votou.

#### TASK-118: Manter o teste dos eventos internos que gravam o histórico das notas e o prazo de guarda

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o teste dos eventos internos. O parecer diz que essa peça sai do sistema, mas ela continua no plano. É ela que grava o histórico de cada nota e reconta o prazo de guarda dos dados. Este teste é o único que confere 20 casos desse comportamento. Cortar não tiraria um teste repetido. Tiraria o único.
- **O que se perde:** Não economizo as 4 horas desta tarefa agora.
- **Rever se:** uma decisão tirar os eventos internos do sistema, ou se outro teste passar a conferir os mesmos 20 casos.
- **Próximo passo:** Manter a tarefa no plano, com as mesmas horas e dependências.
- **Instruções:** TASK-118 fica no backlog da etapa 09 com 4 horas, o mesmo aceite (TC-221 a TC-240) e as mesmas dependências, incluindo a ligação com TASK-121 e com o aceite de TASK-66. Não remova nada. Pronto quando DECISOES.md registra TASK-118 como mantida e o backlog, as dependências e a matriz de rastreabilidade seguem sem mudança.
- **Aprovação:** Ichiro aprovou (#25); Wagner ainda não votou.

#### TASK-208: Manter completos os testes de gravação e busca de dados, com 8 horas

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter esta tarefa inteira, com 8 horas. Ela confere se cada nota é gravada uma vez só, se cada mudança deixa registro de quem fez e se as buscas trazem os dados certos. Outras tarefas contam com ela para provar esses pontos. O corte proposto não dizia o que deixaria de ser testado, e as buscas ficariam sem conferência.
- **O que se perde:** Deixo de economizar 4 horas do desenvolvedor agora.
- **Rever se:** Quando houver uma lista de cada teste cortado, com prova de que outro já o cobre, ou quando mudar a forma de guardar ou buscar dados.
- **Próximo passo:** Manter a tarefa como está, com o aviso de revisão ampliado.
- **Instruções:** No backlog da etapa 09, não reduza o escopo nem as horas da TASK-208: mantenha 8 horas e todos os casos de teste atuais. Troque o gatilho de revisão para: mudança de esquema, índice, transação, volume, ou defeito em consulta ou gravação. Pronto quando a ficha mantém escopo, horas e casos atuais e traz o novo gatilho.
- **Aprovação:** Ichiro aprovou (#26); Wagner ainda não votou.

#### TASK-209: Testar falhas de todos os serviços externos em uso, sem a parte do alarme que saiu, com 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter os testes de falha de todos os serviços externos que o sistema usa, com 4 horas. O corte deixaria sem teste os serviços que guardam arquivos, chaves e senhas, registram eventos e mandam avisos. Esses serviços continuam no sistema. Só sai o que conferia o alarme de falha, porque esse alarme já saiu do plano em outra decisão.
- **O que se perde:** Deixo de economizar 2 horas do desenvolvedor.
- **Rever se:** Quando um desses serviços sair do sistema, ou quando outra tarefa passar a testar suas falhas.
- **Próximo passo:** Tirar da tarefa só a ligação com o alarme que saiu.
- **Instruções:** Só execute se TASK-209 estiver fechada com esta versão e DEC-01 também, com a saída da TASK-91. No backlog da etapa 09, retire da TASK-209 só os casos ligados à TASK-91 (TC-250 e TC-251) e a dependência dela; se a TASK-91 for mantida, conserve tudo. Mantenha todos os outros testes de falha, a matriz de respostas por endpoint e as 4 horas. Pronto quando a ficha reflete só essa retirada.
- **Depende de:** DEC-01, TASK-91
- **Aprovação:** Ichiro aprovou (#26); Wagner ainda não votou.

#### TASK-210: Testar os roteiros de dados pessoais que entram no lançamento e deixar os outros testes com os dois adiados

**Manter**, versão 3, 8 h.

- **Justificativa:** Mantenho estes testes no lançamento. Só separo os que dependem dos dois roteiros adiados, porque não dá para testar o que ainda não existe. Eles serão feitos junto com os roteiros, e nenhum some do plano.
- **O que se perde:** Nada. Alguns testes mudam de data.
- **Rever se:** O adiamento dos dois roteiros não for aceito, outro roteiro sair do plano, ou mudar a regra de guarda de dados.
- **Próximo passo:** Marcar quais testes ficam com cada roteiro adiado.
- **Instruções:** Se a DEC-03 estiver fechada e com o aceite do encarregado de dados, teste no lançamento os roteiros TX-11, 12, 13, 16, 17 e 18 e a retenção: TC-316 (passos 1 e 2), TC-317, 318, 320, 321, 467, 469, 474 e 475. TC-319 e TC-468, mais o passo 3 do TC-316, são executados com as TASK-199 e TASK-200, na mesma suíte. As dependências dessas duas tarefas deixam de bloquear o primeiro deploy. Sem o aceite, mantenha a ficha original, com TX-11 a TX-18 e todos os casos. Conserve as ligações com TASK-99, 198, 201, 202 e 203. Horas: 8. Pronto quando os casos do lançamento passam e os adiados têm dono e data limite.
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#41); Wagner ainda não votou.

#### TASK-211: Testar a baixa em envios de até 49 notas (ou 48) e manter todos os testes de falhas e envios repetidos

**Manter**, versão 4, 8 h.

- **Justificativa:** Decido corrigir a minha versão anterior. Ela reescrevia a tarefa só para a baixa em lote e deixava de fora 36 testes que não são de lote. Trinta deles não estão em nenhuma outra tarefa, e seis fazem parte dos testes mínimos do nível de segurança que mantivemos. Eles voltam, junto com a baixa no novo limite. Por isso a tarefa volta para até 8 horas.
- **O que se perde:** As 4 horas que a versão anterior dizia economizar.
- **Rever se:** O limite ou a forma de gravar mudar, o volume passar de umas 300 notas por mês, ou a baixa de 200 notas demorar demais na tela.
- **Próximo passo:** Confirmar se o limite é 49 ou 48 e reescrever só a parte da baixa.
- **Instruções:** Só execute se TASK-211, DEC-02 e DEC-04 estiverem fechadas e as especificações já descreverem a baixa numa gravação única. Parte 1, baixa em lote (TC-134 a TC-141, TC-308, TC-309 e TC-447): reescreva para o limite da DEC-02, 49 notas e recusa de 50; se a checagem de conta ativa entrar na gravação, 48 e recusa de 49. Cubra tudo ou nada, trilha de cada nota, repetição com a mesma chave, corrida na mesma nota, 200 notas em 5 envios contra a meta de 1 segundo do RF-96 e falha no meio. A divisão na tela é testada na TASK-135 e na TASK-140. Retire TC-448 a TC-450 e a ligação com a TASK-188 só se ela sair. Parte 2, sem corte: mantenha TC-322 a TC-331, TC-435 a TC-446, TC-451, TC-452, TC-458, TC-460 a TC-466, TC-470 a TC-472 e TC-476. Onde um deles citar blocos ou reversão de lote, ajuste só essa parte. Se uma decisão fechada tirar do sistema a função que um caso confere, retire só esse caso. Horas: até 8. Pronto quando as duas partes estão no aceite e nenhum caso ficou sem dono.
- **Depende de:** DEC-02, DEC-04
- **Aprovação:** Ichiro aprovou (#37); Wagner ainda não votou.

#### TASK-212: Tirar os 28 testes repetidos de mudança de situação e manter os 20 que só existem aqui

**Simplificar**, versão 3, 8 → 4 h.

- **Justificativa:** Decido tirar 28 testes repetidos. Antes eu mantive a tarefa inteira porque faltava prova de repetição. Agora comparei caso a caso, e esses 28 repetem o que outros testes já conferem. Simulei a retirada na lista de cobertura, e nada ficou descoberto. Os 20 que só existem aqui continuam, e o nível de segurança não muda.
- **O que se perde:** A segunda conferência das mesmas mudanças de situação.
- **Rever se:** As situações possíveis de uma nota mudarem, ou um dos testes que cobrem os repetidos sair do plano.
- **Próximo passo:** Atualizar a lista de cobertura junto com a retirada dos casos.
- **Instruções:** Retire do aceite, cada um já conferido pelo caso entre parênteses: TC-333 (092), 334 (094), 335 (109), 336 (126 e 127), 337 (134), 338 (142), 339 (148), 340 e 342 (310), 343 (119), 346 a 350 (473), 351 e 352 (110 e 111), 353 (112, 113 e 117), 354 (107, 108, 114, 115 e 224), 356 e 359 (232), 358 (233 e 317), 361 (235 e 317), 362 (234), 364 (321 e 622), 365 (236 e 321), 366 e 367 (237 e 320). Antes, confirme que cada caso entre parênteses segue no plano; se algum saiu, conserve o da TASK-212. Mantenha TC-341, 344, 345, 355, 357, 360, 363, 473, 535 e TC-493 a TC-503. Na etapa 08, risque os IDs retirados, sem reutilizá-los, e aponte a matriz de cobertura para os casos que ficam. Se algum padrão exigir um caso próprio por transição, pare e pergunte. Horas: de 8 para 4. Pronto quando nenhuma linha da matriz fica sem caso e os 20 passam.
- **Aprovação:** Ichiro aprovou (#37); Wagner ainda não votou.

#### TASK-121: Manter a verificação de segurança do acesso e da privacidade dos registros, com 4 horas e as mesmas ligações

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a verificação de segurança do acesso e da privacidade como está, com 4 horas. Ela já tem só os dois testes que a proposta chamava de escopo menor, então nada sairia de fato. A proposta supunha baixar o nível de segurança, mas a decisão geral mantém o nível atual. Ela também não corta esta tarefa.
- **O que se perde:** Deixo de ganhar até 2 horas na estimativa, e não há prova de que essa economia existiria.
- **Rever se:** a decisão geral sobre o nível de segurança mudar.
- **Próximo passo:** Manter a tarefa como está e ajustar só a ligação com o teste de antivírus, se ele sair.
- **Instruções:** Não altere a TASK-121 no backlog da etapa 09: mantenha os dois testes atuais, a estimativa M (até 4 h) e as dependências, incluindo TASK-118, 233 e 234. A ligação com a TASK-235 sai só quando o corte dela fechar e valer; até lá, conserve. Pronto quando DECISOES.md mostrar a decisão e a TASK-121 continuar igual no backlog.
- **Aprovação:** Ichiro aprovou (#25); Wagner ainda não votou.

#### TASK-233: Manter o teste que confere a troca segura de segredos do sistema

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o teste de troca de segredos. O parecer depende de uma decisão geral que mantém o nível de segurança atual e não manda cortar este teste. Ele também fala de uma troca automática que não existe: a troca já é manual. O teste confere que, numa troca, o segredo antigo vale por pouco tempo e depois é recusado. Isso importa justamente numa troca de emergência.
- **O que se perde:** Não economizo as 4 horas desta tarefa agora.
- **Rever se:** uma decisão tirar do sistema a janela de troca de segredos, ou se outra tarefa passar a conferi-la por inteiro.
- **Próximo passo:** Manter a tarefa no plano, com as mesmas horas e as três dependências.
- **Instruções:** TASK-233 fica no backlog da etapa 09 com 4 horas, o mesmo aceite (TC-569) e as mesmas dependências: ela segue antes de TASK-121, TASK-151 e TASK-218. Não remova nada. Pronto quando DECISOES.md registra TASK-233 como mantida e o backlog, as dependências e a matriz de rastreabilidade seguem sem mudança.
- **Aprovação:** Ichiro aprovou (#26); Wagner ainda não votou.

#### TASK-234: Manter a checagem de permissões em contas antes de o sistema ir ao ar

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter a checagem de permissões em contas. O parecer depende de uma decisão geral que mantém a segurança atual e não manda cortar isso. Não achei nenhum documento que tire os acessos que esta tarefa confere. A conferência parecida que existe só roda com o sistema já no ar. Esta tarefa confere antes, e custa só 2 horas.
- **O que se perde:** Não economizo as 2 horas desta tarefa agora.
- **Rever se:** os acessos testados saírem do sistema, ou se a conferência em produção passar a cobri-los.
- **Próximo passo:** Manter a tarefa no plano, com as mesmas horas e dependências.
- **Instruções:** TASK-234 fica no backlog da etapa 09 com 2 horas, o mesmo conteúdo e as mesmas dependências, incluindo a ligação com TASK-121. Não remova nada. Pronto quando DECISOES.md registra TASK-234 como mantida e o backlog, as dependências e a matriz de rastreabilidade seguem sem mudança.
- **Aprovação:** Ichiro aprovou (#27); Wagner ainda não votou.

#### TASK-235: Cortar o teste de download com antivírus, junto com a verificação de vírus

**Cortar**, versão 3, 4 → 0 h.

- **Justificativa:** Decido cortar este teste junto com a verificação de vírus, que já decidi tirar na TASK-38. Ele só confere se o download espera essa verificação. Sem ela, não há o que testar. O computador da usuária tem antivírus ativo. A mudança só vale depois do aceite de quem responde pelos dados e pela arquitetura. Até lá, o teste continua no plano.
- **O que se perde:** Nada além do que a TASK-38 já descreve.
- **Rever se:** a TASK-38 mudar, ou se a verificação de vírus voltar ao plano.
- **Próximo passo:** Tirar o teste no mesmo passo da TASK-38.
- **Instruções:** Só execute se TASK-235 e TASK-38 estiverem fechadas e se as condições da TASK-38 estiverem cumpridas, inclusive o aceite do pacote interno. Sem isso, mantenha a tarefa como está, com 4 horas. Antes de remover, confira que a TASK-115 ou a TASK-116 cobre o download de um PDF válido e a entrega só como anexo. Remova a TASK-235 e risque o ID, sem reutilizá-lo. Retire a dependência dela na TASK-121. Horas: de 4 para 0. Pronto quando nenhuma tarefa, teste ou documento a cita como obrigatória.
- **Depende de:** TASK-38
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#28); Wagner ainda não votou.

#### TASK-122: Manter a conferência automática após cada subida de versão com as 12 verificações atuais

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a conferência automática após cada subida de versão, com as 12 verificações atuais e 4 horas. Qualquer falha nessa conferência faz o sistema voltar sozinho à versão anterior. A proposta tirava parte das verificações de proteção e de funcionamento, e isso enfraquece esse aviso. A economia de até 2 horas não tem prova, porque o trabalho maior é montar a conferência, não cada item dela.
- **O que se perde:** Deixo de ganhar até 2 horas, se elas existirem de verdade.
- **Rever se:** uma estimativa separada mostrar que os itens extras custam muitas horas, ou se outra etapa passar a conferir esses itens.
- **Próximo passo:** Corrigir o endereço da verificação de saúde, como na TASK-65, e manter o resto.
- **Instruções:** No backlog da etapa 09, mude na TASK-122 só o endereço e o formato da verificação de saúde, como decidido na TASK-65. No resto, mantenha SMK-01 a SMK-12, o limite de 30 s com 3 tentativas, a saída sem dado pessoal, a estimativa M (até 4 h) e a ligação com TASK-55, TASK-123 e TASK-144. Pronto quando DECISOES.md mostrar a decisão e a TASK-122 tiver só essa mudança no backlog.
- **Aprovação:** Ichiro aprovou (#25); Wagner ainda não votou.

#### TASK-123: Manter o roteiro de subida local do sistema como tarefa própria, na fase de testes do servidor, com 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter como tarefa própria o roteiro para subir o sistema na máquina local, na fase de testes do servidor, com 4 horas. Juntá-lo ao roteiro de preparação da máquina, que é a primeira tarefa do projeto, obrigaria a escrever o passo a passo antes de o sistema existir. Quatro tarefas dependem deste roteiro, e a proposta não dizia o que muda nelas nem nas horas da outra tarefa.
- **O que se perde:** Deixo de ganhar até 2 horas, e o projeto segue com dois roteiros em vez de um.
- **Rever se:** o padrão interno deixar de exigir o formato atual do roteiro e as tarefas que dependem dele não precisarem desse formato.
- **Próximo passo:** Manter a tarefa e ajustar só a ligação com a TASK-124, que decidi cortar.
- **Instruções:** Não altere a TASK-123 nem a TASK-14 no backlog da etapa 09: mantenha a TASK-123 na fase QA Backend, com os mesmos artefatos, o mesmo aceite, a estimativa M (até 4 h), as dependências de TASK-14, 111 e 122 e as ligações com TASK-59, 137 e 155. A ligação com a TASK-124 sai quando o corte dela fechar. Pronto quando DECISOES.md mostrar a decisão e as duas tarefas continuarem iguais no backlog.
- **Aprovação:** Ichiro aprovou (#25); Wagner ainda não votou.

#### TASK-124: Cortar a rodada extra de testes por chamadas, após provar que cada caso já tem outro teste

**Cortar**, versão 2, 4 → 0 h.

- **Justificativa:** Decido cortar a rodada extra de testes por chamadas, mas só depois de três passos. Na amostra que conferi, os casos já têm outro teste, então a repetição parece real. Mas o parecer esquece duas tarefas que esperam por esta e um arquivo de entrega que ficaria abandonado. Antes do corte, confiro todos os casos, solto as duas tarefas e dou destino ao arquivo. Caso sem outro teste muda de tarefa antes.
- **O que se perde:** Perco uma rodada pronta de chamadas para conferir o sistema à mão.
- **Rever se:** um defeito escapar para a usuária num caso que só essa rodada pegaria.
- **Próximo passo:** Cruzar todos os casos da rodada com os outros testes antes de mexer no plano.
- **Instruções:** Só execute se esta decisão sobre TASK-124 estiver fechada. 1) Cruze todos os casos da coleção de chamadas de teste da etapa 08 com a matriz de rastreabilidade. Se algum caso tiver TASK-124 como única verificação, mova-o para uma tarefa de integração ativa; se não for possível, pare e relate. 2) Veja o que TASK-59 e TASK-144 esperam de TASK-124 e retire essas dependências; se alguma precisar da coleção validada, pare e relate. 3) Tire TASK-124 da linha de DoD de execução registrada e marque a coleção como arquivada no handoff da etapa 08. 4) Remova a tarefa do backlog e risque o ID, sem reutilizá-lo. Horas: de 4 para 0. Faça as mudanças nos documentos seguindo o plano de implementação da DEC-10. Pronto quando nenhuma tarefa ativa depende de TASK-124, todo caso da coleção tem outra verificação e nenhum documento a cita como obrigatória.
- **Aprovação:** Ichiro aprovou (#26); Wagner ainda não votou.

### Frontend

#### TASK-125: Estrutura das telas

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido manter a estrutura das telas como está, com até 4 horas. É a base que todas as outras telas usam. Feita uma vez e de forma simples, evita que cada tela resolva o mesmo problema de um jeito diferente. A tarefa já inclui uma proteção da página contra código estranho, e o critério de pronto é claro. O teste em vários navegadores não faz parte dela: fica em outra tarefa.
- **O que se perde:** Gasto até 4 horas antes de existir qualquer tela útil para a usuária.
- **Rever se:** a decisão sobre navegadores mudar o que esta base precisa entregar, ou se o esforço passar muito das 4 horas.
- **Próximo passo:** Executar a tarefa quando a pausa geral da implementação for liberada.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Base da interface. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#24); Wagner ainda não votou.

#### TASK-126: Fazer a ligação das telas com o servidor mantendo a proteção contra envio em dobro

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa com a proteção contra envio em dobro. O texto pede para fazer sem essa proteção e, ao mesmo tempo, passar no teste original, que exige a proteção. As duas coisas não cabem juntas. A decisão geral sobre o tema manteve a proteção, e o servidor recusa importação e baixa em lote sem ela.
- **O que se perde:** Nenhum esforço a mais: continua até 4 horas. Só se perde a ideia de simplificar tirando a proteção.
- **Rever se:** uma decisão futura tirar a proteção contra envio em dobro do servidor, da especificação e dos testes ao mesmo tempo.
- **Próximo passo:** Executar a tarefa como está no plano quando a pausa geral for liberada.
- **Instruções:** Só execute depois que esta decisão estiver registrada como fechada e a pausa geral da implementação estiver liberada. Execute a TASK-126 como está no backlog da etapa 09, no repositório do ERP, incluindo a geração da chave de repetição antes da importação e da baixa em lote. Use o padrão de endereços definido na DEC-06. Pronto quando o critério de aceite original passa, inclusive: a importação sem chave não é enviada pelo cliente.
- **Aprovação:** Ichiro aprovou (#26); Wagner ainda não votou.

#### TASK-127: Mensagens e acessibilidade

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido manter mensagens e acessibilidade como estão, com até 4 horas. A tarefa cria um lugar único para as mensagens de erro e sucesso e as ferramentas para usar o sistema pelo teclado e com bom contraste. O documento de requisitos exige isso por regra interna, e a decisão geral manteve o nível de exigência atual. Cortar exigiria um desvio formal, e não sei se a regra permite.
- **O que se perde:** Até 4 horas nesta tarefa, e um pouco de trabalho a mais em cada tela para seguir as regras de acessibilidade.
- **Rever se:** a regra interna permitir desvio formal e a usuária não tiver necessidade de acessibilidade.
- **Próximo passo:** Executar como está no plano, quando a pausa geral for liberada.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Exigido no PRD. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#24); Wagner ainda não votou.

#### TASK-128: Tela de login

**Manter**, versão 1, 8 h.

- **Justificativa:** Decido manter a tela de login como está, com até 8 horas. Os dados são financeiros e o sistema fica na internet. A decisão geral manteve o nível de segurança atual, com senha e segundo fator. Sem esta tela, ninguém entra. Servidor, especificação e testes já foram escritos para este login.
- **O que se perde:** Até 8 horas de um único desenvolvedor numa tela usada por uma pessoa.
- **Rever se:** surgir um plano real, com prazo, de login único para toda a empresa.
- **Próximo passo:** Executar depois da base das telas e da ligação com o servidor, quando a pausa geral for liberada.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Acesso ao sistema. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#24); Wagner ainda não votou.

#### TASK-213: Tela de primeiro acesso

**Manter**, versão 1, 8 h.

- **Justificativa:** Decido manter a tela de primeiro acesso como está, com até 8 horas. É nela que a usuária cria a própria senha e liga o código do celular, sem depender de outra pessoa. O documento de requisitos exige esse caminho no nível de segurança atual, que a decisão geral manteve. Ela também gera os códigos de reserva e protege o link de convite. É cara para um uso raro, mas não sei se a regra aceita algo mais simples.
- **O que se perde:** Até 8 horas numa tela usada uma vez na implantação e de novo só numa troca de celular.
- **Rever se:** a regra interna aceitar um cadastro inicial mais simples como desvio formal.
- **Próximo passo:** Executar como está no plano, quando a pausa geral for liberada.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: A usuária define a senha e o autenticador. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#24); Wagner ainda não votou.

#### TASK-214: Manter a tela para a usuária trocar a senha e gerar códigos de reserva sem depender do desenvolvedor

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tela da conta, mas com outra justificativa. A entrada no sistema já pede senha e uma segunda verificação, e isso é feito em outra tarefa. Esta tela serve para a usuária trocar a própria senha e gerar novos códigos de reserva sem depender do desenvolvedor. Isso pesa porque a equipe é uma pessoa só. A tarefa também passa a citar a troca de senha, que estava fora da referência.
- **O que se perde:** Até 4 horas de trabalho e a manutenção de duas telas, que talvez pudessem ser trocadas por um procedimento feito pelo desenvolvedor.
- **Rever se:** o grupo adotar um login único para todos os sistemas.
- **Próximo passo:** Conferir se os testes previstos cobrem a troca de senha.
- **Instruções:** Só execute se TASK-214 e DEC-06 estiverem fechadas e a implementação estiver liberada pela DEC-10. Construa as telas 'Alterar senha' e 'Códigos de recuperação', ambas com reautenticação; os códigos novos aparecem uma única vez. Na referência de origem da tarefa, cite UC-23 (troca de senha) e UC-24 (códigos de recuperação), além de E21, E22 e AM-43. Use as rotas de autenticação no padrão da DEC-06. Confira se TC-486 a TC-490 cobrem a troca de senha; se não cobrirem, avise os decisores em vez de inventar casos. Horas: 4. Pronto quando 'npx vitest run web/src/telas/conta' passa com TC-486 a TC-490 (via TASK-216).
- **Depende de:** DEC-06
- **Aprovação:** Ichiro aprovou (#33); Wagner ainda não votou.

#### TASK-129: Tela de regra de vencimento

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido aprovar a tela de regras de vencimento. O requisito do produto pede essa tela como obrigatória. O registro e a importação de notas usam essas regras para calcular o vencimento sozinhos. Com a tela, a usuária ajusta uma regra sem pedir ao desenvolvedor. O esforço é de até 4 horas. As decisões gerais sobre a ordem do trabalho continuam valendo para esta tarefa.
- **O que se perde:** Até 4 horas e a manutenção de uma tela que pode ser pouco usada, se as regras quase nunca mudarem.
- **Rever se:** a usuária mostrar que as regras das três empresas quase nunca mudam, ou que trabalha de outro jeito.
- **Próximo passo:** Executar quando as decisões gerais sobre a ordem do trabalho estiverem fechadas.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Função de negócio. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#30); Wagner ainda não votou.

#### TASK-130: Formulário de nota

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido aprovar o formulário de nota. É por ele que a usuária lança cada nota no sistema, e isso é o centro da troca da planilha. O formulário também protege contra textos maliciosos digitados nos campos. O esforço é de até 4 horas. As decisões gerais sobre a ordem do trabalho continuam valendo para esta tarefa.
- **O que se perde:** Até 4 horas de trabalho, mais os testes que acompanham a tela.
- **Rever se:** a usuária mostrar no uso real que não lança notas uma a uma.
- **Próximo passo:** Executar quando as decisões gerais sobre a ordem do trabalho e o padrão de endereços internos estiverem fechados.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Função de negócio. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#30); Wagner ainda não votou.

#### TASK-131: Tela de importação

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido aprovar a tela de importação. O requisito do produto pede essa tela como obrigatória: a usuária envia todo mês a planilha que ela já gera hoje, sem digitar nota por nota. A mesma tela serve para trazer as notas antigas antes de o sistema entrar em uso. O esforço é de até 4 horas.
- **O que se perde:** Até 4 horas de trabalho, mais os testes que acompanham a tela.
- **Rever se:** a usuária parar de gerar a planilha, ou se o formato dela mudar.
- **Próximo passo:** Executar quando as decisões gerais sobre a ordem do trabalho e o padrão de endereços internos estiverem fechados.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Função de negócio. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#30); Wagner ainda não votou.

#### TASK-132: Tela de consulta

**Manter**, versão 1, 4 h.

- **Justificativa:** Decido aprovar a tela de consulta. Nela a usuária procura notas, filtra e vê quanto está em aberto, que é o que ela hoje faz na planilha. A busca por nome de cliente não aparece no endereço da página, o que protege os dados. As duas formas de consulta seguem o que já foi decidido. O esforço é de até 4 horas.
- **O que se perde:** Até 4 horas, mais duas tarefas de testes ligadas a esta tela.
- **Rever se:** a usuária mostrar no uso real que consulta as notas de outro jeito.
- **Próximo passo:** Executar quando as decisões gerais sobre a ordem do trabalho e o padrão de endereços internos estiverem fechados.
- **Instruções:** Execute a tarefa como está no backlog, com esta observação: Função de negócio. Pronto quando o critério de aceite original passa. O texto completo da tarefa está no backlog da etapa 09, no GitLab.
- **Aprovação:** Ichiro aprovou (#30); Wagner ainda não votou.

#### TASK-133: Manter a tela de detalhe da nota, com envio e download do arquivo

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter a tela de detalhe da nota. Pagar, cancelar e editar uma nota começam nela, e o requisito do produto pede o envio e o download do arquivo. O texto anterior mandava começar logo e não dizia o que fazer com a verificação de vírus, que decidi tirar em outra tarefa. Agora o envio segue essa decisão. A tela continua recusando arquivo que não é PDF.
- **O que se perde:** A tela não começa logo após este voto. Ela espera a pausa do plano.
- **Rever se:** a decisão sobre a verificação de vírus mudar, ou se a usuária mostrar no uso real que trabalha de outro jeito.
- **Próximo passo:** Incluir a tela no plano de implementação, junto com a mudança da TASK-38.
- **Instruções:** Só execute se TASK-133 estiver fechada, depois da pausa de DEC-08, DEC-09 e DEC-10 e das tarefas de que ela depende. Use o texto da TASK-133 no backlog da etapa 09: detalhe, avisos, histórico, download (E17 a E19) e envio de PDF (E9, E10), com as rotas da DEC-06. No envio, se a TASK-38 estiver fechada e com as condições cumpridas, inclusive o aceite do pacote interno, retire a espera pela varredura, a mensagem de verificação em andamento e a de arquivo reprovado nela, com o TC-381. Se não, mantenha o envio como está no backlog. Nos dois casos, mantenha a recusa de arquivo que não é PDF ou passa do tamanho, e a entrega só como anexo. Horas: 8. Pronto quando 'npx vitest run web/src/telas/detalhe' passar e um PDF válido puder ser enviado e baixado.
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

#### TASK-134: Manter as ações de pagar, desfazer pagamento feito por engano e cancelar uma nota por vez

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter as ações de pagar, desfazer um pagamento feito por engano e cancelar, uma nota por vez. Elas são usadas todo mês, mesmo em pouca quantidade. Mas o texto antigo mandava começar logo, sem esperar a pausa já decidida para ajustar o plano. Ele também não deixava claro que o pagamento de muitas notas de uma vez é outra tarefa. Esta decisão não resolve o pagamento mensal em grupo.
- **O que se perde:** As ações não começam logo após este voto. Elas esperam a pausa do plano e as tarefas que vêm antes.
- **Rever se:** a usuária mostrar no uso real que não paga, corrige ou cancela notas uma a uma.
- **Próximo passo:** Conferir no registro de decisões se a pausa do plano já acabou antes de marcar o início da tarefa.
- **Instruções:** Não comece enquanto valer a pausa de DEC-08, DEC-09 e DEC-10, nem antes de fecharem as tarefas que vêm antes pela ordem das fases e pelas dependências, inclusive TASK-133. Use o texto de TASK-134 no backlog da etapa 09 do repositório do projeto (docs/specs/09-task-breakdown/draft_task_backlog.md), na versão consolidada. Faça só as ações de uma nota por vez (E11, E13, E14). Não mexa na baixa em lote, que é a TASK-135. Pronto quando 'npx vitest run web/src/telas/status' passar.
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

#### TASK-135: Tela de baixa: selecionar até 200 notas, confirmar uma vez e enviar em partes de até 49

**Simplificar**, versão 2, 4 h.

- **Justificativa:** Decido manter a seleção de até 200 notas com uma única confirmação, como pede o requisito do produto, e deixar a tela dividir em partes de 49, ou 48. É o que cabe numa gravação só. A tela mostra o andamento e, se algo falhar, diz o que faltou. A tarefa continua na faixa de até 4 horas.
- **O que se perde:** O tudo ou nada vale para cada parte, e não para a seleção inteira.
- **Rever se:** o volume passar de umas 300 notas por mês, ou a baixa de 200 notas demorar demais na tela.
- **Próximo passo:** Confirmar se o limite por parte fica em 49 ou 48.
- **Instruções:** Só execute se TASK-135 e DEC-02 estiverem fechadas. Reescreva a TASK-135 no backlog da etapa 09: seleção de até 200 notas, com uma data e uma confirmação; a tela divide em envios do tamanho fixado na DEC-02, lido de uma configuração única compartilhada com o servidor; um envio por vez, cada um com a própria chave contra envio repetido; andamento visível; parada na primeira falha, com a lista do que entrou e do que faltou e o botão para repetir só o que faltou; sem resposta do servidor, repetir a mesma parte com a mesma chave; tratamento de envio em andamento (409) e de chave repetida com outro conteúdo (422); sem estado de lote interrompido. Mantenha a estimativa M. Na mesma mudança, atualize TC-491, as mensagens do UC-10, o limite da E12 e a BR-32, e sinalize TASK-140, 143 e 216 para revisão. Pronto quando descrição, estimativa, critério de aceite e testes ligados refletem só esse escopo.
- **Depende de:** DEC-02
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

#### TASK-136: Manter a tela de edição da nota, com as regras que protegem os dados

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tela de edição da nota. Ela serve para completar dados que faltaram depois da importação e para corrigir o valor pago depois do pagamento em grupo. Mas o texto antigo mandava começar logo, sem esperar a pausa já decidida para ajustar o plano. O requisito do produto permite corrigir os dados da nota, então não limito os campos. As regras que protegem os dados continuam valendo.
- **O que se perde:** A tela não começa logo após este voto. Ela espera a pausa do plano e as tarefas que vêm antes.
- **Rever se:** a usuária mostrar que corrige só poucos campos, ou se as regras de proteção não couberem no teto de 4 horas.
- **Próximo passo:** Incluir a tela no plano de implementação, depois da tela de detalhe da nota.
- **Instruções:** Não comece enquanto valer a pausa de DEC-08, DEC-09 e DEC-10, nem antes de fecharem as tarefas que vêm antes pela ordem das fases e pelas dependências, inclusive TASK-133. Use o texto de TASK-136 no backlog da etapa 09 do repositório do projeto (docs/specs/09-task-breakdown/draft_task_backlog.md), na versão consolidada. Implemente E15 com conferência de versão (409), FE-60 e FE-93. Pronto quando 'npx vitest run web/src/telas/edicao' passar.
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

### QA Frontend

#### TASK-137: Preparar os testes de tela em um só tipo de navegador, com a base comum inteira

**Simplificar**, versão 2, 8 → 6 h.

- **Justificativa:** Decido rodar os testes de tela só no tipo de navegador que a usuária usa, como já decidi na regra geral sobre navegadores. O texto anterior cortava mais do que isso: não guardava a checagem de entrar no sistema e baixar arquivos. Também reduzia as horas pela metade, sem medir quanto vem dos navegadores extras. Esta tarefa é a base de todas as outras da fase, então a parte comum fica inteira.
- **O que se perde:** A garantia automática de funcionar em outros três navegadores.
- **Rever se:** a usuária trocar de computador ou de navegador, ou se o sistema ganhar mais usuários.
- **Próximo passo:** Ajustar a tarefa junto com a mudança da regra geral sobre navegadores.
- **Instruções:** Só execute se TASK-137 e DEC-05 estiverem fechadas. Reescreva a TASK-137 no backlog da etapa 09: Playwright só com o projeto chromium, a 1280 px de largura, sem msedge, firefox e webkit. Mantenha sem corte a base comum: subir a pilha local, login pelo helper e relatório. No TC-636, retire a comparação entre navegadores e mantenha as checagens do cookie de sessão e do download do PDF como anexo. A conferência manual no navegador real da usuária está na DEC-05; não a repita aqui. Atualize a matriz de rastreabilidade. Horas: de 8 para cerca de 6, a confirmar. Pronto quando descrição, horas, critério de aceite e TC-636 citarem só o chromium e 'npx playwright test e2e/smoke.spec.ts' passar nele.
- **Depende de:** DEC-05
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

#### TASK-138: Testar na tela a entrada no sistema e o vencimento, no navegador definido pelas decisões gerais

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o teste automático da entrada no sistema e do vencimento, mas não do jeito que está escrito. A lista de tarefas ainda manda testar em quatro navegadores, o que contraria a decisão já tomada sobre navegadores. O critério de pronto aponta para arquivos com nomes que não batem com os casos. E o teste de entrada confere se a sessão está protegida, uma falha que a usuária nunca perceberia sozinha.
- **O que se perde:** Perde-se o teste automático em quatro navegadores e um pouco de tempo para acertar a tarefa antes de começar.
- **Rever se:** um defeito de entrada ou de sessão escapar, ou se a usuária trocar de navegador ou de computador.
- **Próximo passo:** Conferir se a decisão sobre navegadores já fechou e acertar a tarefa na lista antes de executá-la.
- **Instruções:** Só execute quando DEC-05 e DEC-06 estiverem fechadas e a implementação estiver liberada pelas regras de DEC-08 a DEC-10. Execute TASK-138 com os casos TC-368 a TC-372 no conjunto de navegadores definido em DEC-05, não nos quatro herdados da TASK-137. Use rotas no padrão de DEC-06. Ajuste o filtro do critério de aceite para os nomes de arquivo previstos nos casos. Não remova as checagens de proteção da sessão do TC-368. Pronto quando os 5 casos passam nesse conjunto de navegadores.
- **Depende de:** DEC-05, DEC-06
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

#### TASK-139: Testar na tela o registro, a importação, o arquivo da nota e a edição, sem o caso da verificação de vírus

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter o teste automático de registro, importação, arquivo da nota e edição. Sai só o caso da verificação de vírus, porque decidi tirar essa verificação em outra tarefa. O texto anterior também mandava testar em quatro navegadores e tinha um critério de pronto com nomes de arquivo errados. É a maior tarefa do bloco, então precisa estar certa antes de começar.
- **O que se perde:** O teste de tela do arquivo reprovado na verificação de vírus e os outros três navegadores.
- **Rever se:** a decisão sobre a verificação de vírus mudar, ou se um defeito de registro ou importação escapar.
- **Próximo passo:** Ajustar a tarefa junto com a TASK-38 e a regra geral sobre navegadores.
- **Instruções:** Só execute quando TASK-139, DEC-04, DEC-05 e DEC-06 estiverem fechadas e a implementação estiver liberada pela DEC-10. Execute TASK-139 com TC-373 a TC-380, TC-390 e TC-391, só no navegador da DEC-05. Se a TASK-38 estiver fechada e com as condições cumpridas, inclusive o aceite do pacote interno, retire o TC-381 e, no TC-380, a varredura simulada e a mensagem de espera. Se não, mantenha os dois como estão. Mantenha a recusa de arquivo que não é PDF. Use as rotas da DEC-06 e a chave de repetição da DEC-04. Antes de escrever cada caso, confira se um teste de API, contrato ou unidade já cobre a mesma regra e mantenha na tela só o que depende da tela. Ajuste o filtro do critério de aceite para os nomes de arquivo previstos. Pronto quando os casos mantidos passam, dentro de 8 horas.
- **Depende de:** DEC-04, DEC-05, DEC-06
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

#### TASK-140: Testar na tela pagamento, baixa em lote com o novo limite e cancelamento, sem desfazimento automático

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o teste automático de pagamento, baixa em lote e cancelamento, mas com a regra de lote que já foi decidida. O texto original mandava testar lotes de até 200 notas em pedaços, com desfazimento automático se um pedaço falhasse. Agora a tela divide a seleção em envios menores, cada um tudo ou nada, sem desfazimento. Testar a regra antiga seria gastar tempo com algo que vai sumir. Também saem os quatro navegadores.
- **O que se perde:** Sai o teste do desfazimento automático de lotes grandes, que deixa de existir, e saem os quatro navegadores.
- **Rever se:** o limite do lote mudar de novo, ou se um erro de pagamento ou cancelamento escapar para a usuária.
- **Próximo passo:** Confirmar o limite final do lote e acertar os casos na lista.
- **Instruções:** Só execute quando DEC-02, DEC-04, DEC-05 e DEC-06 estiverem fechadas e a implementação estiver liberada pelas regras de DEC-08 a DEC-10. Execute TASK-140 com os casos TC-382 a TC-389 reescritos pela regra de DEC-02: seleção de até 200 notas, dividida pela tela em envios de até 49 (48 se a checagem de conta ativa entrar na baixa), com tudo ou nada em cada envio. Retire qualquer caso que teste a reversão automática de blocos. Mantenha os casos do UC-11: a volta de paga para emitida, feita pela usuária para corrigir um engano, continua existindo. Mantenha a chave de repetição conforme DEC-04. O limite do lote fica nos testes de API e contrato; na tela, confira uma seleção que gere dois envios, no caminho normal e com falha no segundo. Rode no conjunto de navegadores de DEC-05, não nos quatro da TASK-137. Ajuste o filtro do critério de aceite para os nomes de arquivo previstos. Pronto quando os casos ajustados passam.
- **Depende de:** DEC-02, DEC-04, DEC-05, DEC-06
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

#### TASK-141: Testar na tela consulta, filtros e detalhe da nota, no navegador e nos endereços definidos pelas decisões

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o teste automático da consulta, dos filtros e do detalhe da nota, mas alinhado às decisões gerais. O texto original mandava testar em quatro navegadores e tinha um critério de pronto com nomes de arquivo errados. Também não conferia se o teste usa os endereços internos e as formas de consulta já decididas. A consulta é como a usuária acha suas notas todo dia, então o teste vale, mas não com regras velhas.
- **O que se perde:** Saem os quatro navegadores e se gasta um pouco de tempo para acertar a tarefa antes de começar.
- **Rever se:** um erro de consulta escapar, ou se o teste quebrar com frequência por mudanças pequenas de tela.
- **Próximo passo:** Conferir as decisões fechadas e quais formas de consulta cada caso usa, e acertar a tarefa na lista.
- **Instruções:** Só execute quando DEC-04, DEC-05 e DEC-06 estiverem fechadas e a implementação estiver liberada pelas regras de DEC-08 a DEC-10. Execute TASK-141 com TC-392 a TC-397 no conjunto de navegadores de DEC-05, não nos quatro da TASK-137. Confira qual forma de consulta cada caso usa e siga DEC-04. Use rotas no padrão de DEC-06. Na tela, cubra o caminho principal; combinações de filtros ficam nos testes de API e contrato. Ajuste o filtro do critério de aceite para os nomes de arquivo previstos. Pronto quando os 6 casos passam.
- **Depende de:** DEC-04, DEC-05, DEC-06
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

#### TASK-216: Manter o teste de tela de conta e primeiro acesso completo

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter inteiro o teste de conta e primeiro acesso. O corte tiraria da tela a entrada com código de recuperação, a sessão que expira, o aviso de falha ao dar baixa em várias notas e a busca por cliente. Não há prova de que outro teste de tela cubra isso. Com uma só usuária, um erro na recuperação de conta trava todo o trabalho. A tarefa não atrasa o fim da fase, então o ganho de prazo seria pequeno.
- **O que se perde:** As cerca de 4 horas de esforço que o corte prometia economizar.
- **Rever se:** Quando houver prova de que outro teste de tela já cobre algum desses casos. Aí só esse caso sai.
- **Próximo passo:** Conferir quais desses casos já passam pela tela em outra tarefa e tirar só os repetidos, como a saída do sistema.
- **Instruções:** Mantenha a TASK-216 no backlog da etapa 09 com TC-478 a TC-492 e 8 horas. Se a DEC-02 estiver fechada, reescreva o TC-491: a tela divide a seleção em envios, para na primeira falha e mostra o que entrou e o que faltou; sai a espera pela reversão automática. Só retire um TC se outra tarefa de QA Frontend já o executar na tela, como o logout coberto pela TASK-138. Nesse caso, registre na matriz de rastreabilidade qual tarefa passa a cobrir o TC. Pronto quando a descrição, o critério de aceite e a matriz estiverem coerentes entre si.
- **Aprovação:** Ichiro aprovou (#33); Wagner ainda não votou.

#### TASK-217: Manter o teste de tela de conta desativada dentro do teste de login, com 2 horas

**Simplificar**, versão 3, 4 → 2 h.

- **Justificativa:** Decido manter o teste e reduzir só as horas. Ele é o único que confere a tela de quem teve a conta desativada. Como é um caso só, dentro de um teste que já está previsto, 4 horas é demais. Reservo 2.
- **O que se perde:** Metade da folga de tempo desta tarefa. O teste continua igual.
- **Rever se:** Aparecer outro teste de tela que já confira esse caso, ou o tempo real passar de 2 horas.
- **Próximo passo:** Escrever o caso junto com os testes de login.
- **Instruções:** Confira se o texto da TASK-217 no backlog da etapa 09, no GitLab, bate com o rascunho local; se divergir, pare e avise. Escreva o cenário do TC-637 dentro de e2e/uc01-login.spec.ts, como o TC-637 prevê, e não num arquivo separado; corrija a ficha para esse arquivo. Use a conta de teste de conta desativada já prevista no seed. Aceite: a tela fica no login, mostra a mesma mensagem no mesmo lugar do caso de senha errada (AM-02), não há cookie de sessão nem dados em localStorage ou sessionStorage, e nenhuma sessão é criada. Mantenha os vínculos com TASK-128, TASK-144, a matriz de cobertura e a rastreabilidade. Horas: de 4 para 2. Pronto quando o TC-637 passa.
- **Aprovação:** Ichiro aprovou (#37); Wagner ainda não votou.

#### TASK-142: Manter completa a verificação de segurança e privacidade das telas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter como está a tarefa de segurança das telas. A decisão geral manteve o nível de segurança atual e não pôs esta tarefa na lista de cortes. O próprio texto dizia para rever o corte nesse caso. Além disso, o corte tiraria o teste do aviso de privacidade, embora o texto prometa manter a privacidade. Não achei nenhuma parte do sistema que tenha saído para justificar o corte.
- **O que se perde:** Cerca de 2 horas de esforço, fora do caminho que define o fim da fase.
- **Rever se:** o nível de segurança do projeto baixar, ou se a tela do aviso de privacidade sair do sistema.
- **Próximo passo:** Nenhuma mudança na tarefa. Só registrar a decisão no arquivo de decisões.
- **Instruções:** Mantenha a TASK-142 no backlog da etapa 09 sem mudança: TC-558 e TC-631, 4 horas, aceite com e2e/seguranca verde. Não altere as referências à TASK-142 em outras tarefas nem no documento 3. Pronto quando DECISOES.md registrar esta decisão e o backlog seguir igual.
- **Aprovação:** Ichiro aprovou (#31); Wagner ainda não votou.

#### TASK-143: Manter completa a verificação automática de acessibilidade das telas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter como está o teste de acessibilidade. O texto dizia passar o teste manual para a entrega, mas esta tarefa não tem teste manual. Tudo nela já roda sozinho, inclusive usar o sistema só pelo teclado. O documento de requisitos pede que isso seja verificado de forma automática. O ganho seria de no máximo 2 horas e não encurtava o fim da fase.
- **O que se perde:** Cerca de 2 horas de esforço, fora do caminho que define o fim da fase.
- **Rever se:** o documento de requisitos mudar a exigência de acessibilidade, ou se surgir uma proposta que diga o que cortar.
- **Próximo passo:** Nenhuma mudança na tarefa. Só registrar a decisão no arquivo de decisões.
- **Instruções:** Mantenha a TASK-143 no backlog da etapa 09 sem mudança: TC-635 completo, 4 horas, aceite com e2e/acessibilidade verde. Pronto quando DECISOES.md registrar esta decisão e o backlog seguir igual.
- **Aprovação:** Ichiro aprovou (#32); Wagner ainda não votou.

#### TASK-144: Manter a tarefa que roda os testes rápidos de tela, até conferir o que depende dela

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido não aprovar o corte e manter a tarefa por enquanto. O parecer diz que ela só repete testes automáticos, mas ela também completa e roda os testes rápidos de tela e confirma o teste de conta desativada. Duas outras tarefas dependem dela, e o parecer só cita uma. Pode haver motivo para dispensar o roteiro escrito, porque o nível de testes do projeto não o exige, mas isso precisa de conferência e de um parecer próprio.
- **O que se perde:** Não se ganham agora as até 4 horas do corte, e a fase de testes de tela segue com essa tarefa no fim.
- **Rever se:** Quando se souber o que as duas tarefas dependentes usam dela e quais passos o roteiro tem além dos testes automáticos.
- **Próximo passo:** Conferir a lista oficial de tarefas e registrar o que cada tarefa dependente precisa desta, antes de qualquer novo pedido de corte.
- **Instruções:** Mantenha a TASK-144 no backlog da etapa 09, com 4 h e as dependências da TASK-59 e da TASK-147. Conteúdo: executar o runbook de testes de UI local e registrar a execução, completar os SMK de frontend do smoke local com todas as linhas ok e confirmar a TASK-217. Na parte de navegadores, siga a DEC-05. Só proponha novo corte depois de listar os passos do runbook além do P04 e os SMK previstos, e de registrar o que a TASK-59 e a TASK-147 usam desta tarefa. Pronto quando a execução de testes-ui/local estiver 'concluida' e o smoke local passar.
- **Aprovação:** Ichiro aprovou (#32); Wagner ainda não votou.

### QA Segurança

#### TASK-220: Manter a conferência completa dos testes de segurança, com 8 horas

**Manter**, versão 2, 8 h.

- **Justificativa:** Decido manter como está, com 8 horas, a tarefa que confere se os testes de segurança rodam sempre. A regra geral já decidida mantém o nível de segurança atual e só corta o que é repetido. Esta tarefa não está entre os cortes. Ela confere cerca de 33 testes, e só 6 deles são feitos por outra tarefa. Ninguém listou o que sairia. Reduzir às cegas pode apagar provas de login, da proteção das páginas e de uma proteção criada em outra tarefa.
- **O que se perde:** Perde-se uma economia estimada de até 5 horas. Esse número é o teto de uma faixa, não uma medição.
- **Rever se:** o nível de segurança for rebaixado ou se alguém mostrar, teste por teste, o que outra tarefa já cobre.
- **Próximo passo:** Registrar a decisão no plano de implementação, sem mudar a tarefa.
- **Instruções:** Mantenha a TASK-220 no backlog da etapa 09. Ficam como estão a descrição, a estimativa G, a prioridade, os TCs do aceite e as dependências, inclusive TASK-52 e TASK-245. Se um TC da lista conferir um alarme ou uma rotina retirados por decisão fechada, ajuste só essa parte dele. Registre a decisão no plano de implementação da DEC-10, com a referência à decisão. Pronto quando o registro existir e a tarefa estiver sem mudanças.
- **Aprovação:** Ichiro aprovou (#33); Wagner ainda não votou.

#### TASK-145: Manter o roteiro de testes no sistema real, com autorização, limpeza e volta atrás

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o roteiro de testes no sistema real, com as mesmas horas. O corte dependia de uma decisão geral que não o sustenta: ela mantém o nível de segurança atual e deixa este roteiro no plano. Ele é o único que cobre autorização, horário, limpeza e volta atrás de cada teste no sistema real. Sete tarefas ativas dependem dele.
- **O que se perde:** Não economizo as até 4 horas que o corte prometia.
- **Rever se:** o nível de segurança do projeto baixar, ou se outro documento passar a cobrir limpeza e volta atrás dos testes.
- **Próximo passo:** Seguir com a tarefa como está no plano.
- **Instruções:** Mantenha TASK-145 no backlog da etapa 09 com escopo, estimativa (M, até 4 h) e dependências atuais. Ela segue como pré-requisito de TASK-59, 150, 151, 152, 218, 219 e 224. Não remova vínculos nem menções a ela em testes ou documentos. Pronto quando o backlog e DECISOES.md mostrarem TASK-145 ativa, sem mudança de escopo.
- **Aprovação:** Ichiro aprovou (#35); Wagner ainda não votou.

#### TASK-146: Manter a preparação da varredura do sistema no computador local, com 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter como está, com 4 horas, a preparação da varredura que testa o sistema em funcionamento. Ela já é só um roteiro para rodar no computador local, e o documento de requisitos aceita isso. A varredura em si fica em outra tarefa. O pedido de reduzir não diz o que sairia. Então ou a economia é só no papel, ou o trabalho passa para outra tarefa. A regra geral mantém o nível de segurança atual e não lista esta tarefa entre os cortes.
- **O que se perde:** Perde-se uma economia estimada de até 2 horas. Esse número é o teto de uma faixa, não uma medição.
- **Rever se:** o nível de segurança for rebaixado ou se alguém apontar uma parte da preparação que seja mesmo dispensável.
- **Próximo passo:** Registrar a decisão no plano de implementação, sem mudar a tarefa.
- **Instruções:** Só execute se a decisão sobre TASK-146 estiver fechada. Não altere a TASK-146 em docs/specs/09-task-breakdown/draft_task_backlog.md. Ficam como estão a descrição, a estimativa M, a prioridade, o critério de aceite e as ligações com TASK-59 e TASK-147. Registre a decisão no plano de implementação da DEC-10, com a referência à decisão. Pronto quando o registro existir e a tarefa estiver sem mudanças.
- **Aprovação:** Ichiro aprovou (#32); Wagner ainda não votou.

#### TASK-147: Rodar o teste de ataque simulado, tratar falhas graves e repetir o teste na versão que vai ao ar

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa do teste de ataque simulado, com as mesmas 4 horas, mas com outro texto. O texto antigo manda rodar o teste uma vez só. O plano do projeto pede duas rodadas: uma na fase de testes de segurança e outra na versão que vai ao ar. O texto antigo também fala de um risco que não existe mais, porque o nível de segurança foi mantido. E manda tirar uma tarefa anterior que não foi cortada.
- **O que se perde:** Não se perde proteção. O custo é revisar o texto e confirmar ou criar a tarefa da segunda rodada do teste.
- **Rever se:** a segunda rodada já estiver coberta em outra etapa, ou se a correção de falhas graves passar do tempo previsto.
- **Próximo passo:** Confirmar onde fica a segunda rodada do teste e o estado das tarefas anteriores no arquivo de decisões.
- **Instruções:** Execute a tarefa como está no backlog da etapa 09: rode a varredura autenticada da API e a varredura básica da interface na pilha local (TC-543 e TC-544) e trate os achados de nível alto ou crítico. Alertas médios ficam registrados com prazo de correção. Mantenha as dependências TASK-144 e TASK-146, salvo se DECISOES.md registrar que alguma saiu. Pronto quando o critério de aceite original passa. Se a correção de achados altos ou críticos passar das 4 horas, pare, registre uma tarefa de correção separada e deixe o Go bloqueado até o teste passar. Esta tarefa não substitui a rodada na versão candidata exigida pelo PRD. Se não houver tarefa para essa rodada, avise os decisores, sem criá-la por conta própria.
- **Aprovação:** Ichiro aprovou (#32); Wagner ainda não votou.

#### TASK-148: Manter a bateria de testes de acessos para todos os perfis que existirem no sistema

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a bateria de testes de acessos, com as mesmas horas. O corte supunha que os perfis testados tinham saído, mas eles seguem no plano. A decisão geral mantém o nível de segurança atual e não corta esta tarefa. A ferramenta que esta bateria entrega também é usada por outra tarefa ativa. Com uma pessoa só no desenvolvimento, conferir acessos à mão falha fácil.
- **O que se perde:** Não economizo as até 4 horas que o corte prometia.
- **Rever se:** perfis de acesso saírem de fato do plano, ou se o nível de segurança baixar. Aí a bateria encolhe junto.
- **Próximo passo:** Seguir com a tarefa como está no plano.
- **Instruções:** Mantenha TASK-148 no backlog da etapa 09 com estimativa M (até 4 h). Ela segue como pré-requisito de TASK-218, e sua ferramenta segue usada no critério de aceite de TASK-59. Se um perfil sair do backlog por decisão fechada, retire só o teste desse perfil. Pronto quando TASK-148 estiver ativa e testar todos os perfis que existem no backlog.
- **Aprovação:** Ichiro aprovou (#35); Wagner ainda não votou.

#### TASK-149: Manter a ferramenta que testa o disparo real de cada alarme do sistema

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a ferramenta que testa os alarmes, com as mesmas horas. O corte falava em 5 alarmes, número que não achei em nenhum documento: o plano ainda tem dezenas. Duas tarefas ativas de teste usam essa ferramenta. O teste manual previsto só confere se o aviso chega, não se o alarme dispara numa falha real. A decisão geral mantém o nível de segurança atual e não corta esta tarefa.
- **O que se perde:** Não economizo as até 4 horas que o corte prometia.
- **Rever se:** o total de alarmes cair a ponto de o teste à mão sair mais barato que manter a ferramenta.
- **Próximo passo:** Seguir com a tarefa como está no plano.
- **Instruções:** Mantenha TASK-149 no backlog da etapa 09 com estimativa M (até 4 h). Ela segue como pré-requisito de TASK-221, 222 e 223 e segue cobrindo, com TASK-179, a lista fechada da role de teste de alarmes. Se um alarme sair do backlog por decisão fechada, retire-o só da lista testada. Pronto quando TASK-149 estiver ativa e sua lista bater com os alarmes ativos no backlog.
- **Aprovação:** Ichiro aprovou (#35); Wagner ainda não votou.

#### TASK-150: Manter completo o teste da porta de entrada do sistema no ar, com 4 horas

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o teste da entrada do sistema como está, com 4 horas. A proposta supunha baixar o nível de segurança, mas a decisão geral manteve o nível atual. Os seis testes cobrem coisas diferentes e não se repetem em outra tarefa. Um deles, o limite de tentativas na entrada, é exigido no nível atual. As tarefas de que este teste depende, como o roteiro de teste e a trava de autorização para testar com o sistema no ar, continuam no plano.
- **O que se perde:** Deixo de economizar 2 horas de trabalho, uma única vez, antes de o sistema ir ao ar.
- **Rever se:** o nível de segurança baixar por decisão registrada, ou se uma conferência achar teste repetido nesta tarefa.
- **Próximo passo:** Seguir com a tarefa como está no plano.
- **Instruções:** Não altere a TASK-150 no backlog da etapa 09. Ela segue com os casos TC-542, TC-548, TC-552, TC-553, TC-554 e TC-557, tamanho M (4h), e com todas as dependências atuais, inclusive TASK-25, TASK-59, TASK-145 e TASK-244. Pronto quando DECISOES.md mostrar TASK-150 mantida sem mudança de escopo.
- **Aprovação:** Ichiro aprovou (#32); Wagner ainda não votou.

#### TASK-151: Manter o teste de troca de emergência dos segredos no sistema real

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o teste de troca de emergência dos segredos, com as mesmas horas. O corte se apoiava numa troca automática que o plano não tem e numa mudança de chaves que nenhum documento mostra. A decisão geral mantém o nível de segurança atual e não corta este teste. Ele prova que o sistema aguenta uma troca de segredo às pressas, que é o que importa num vazamento.
- **O que se perde:** Não economizo as até 4 horas que o corte prometia.
- **Rever se:** a forma de trocar segredos mudar de fato no plano, ou se outra tarefa ativa passar a fazer este teste no sistema real.
- **Próximo passo:** Definir quem executa os dois testes de segredo que os documentos atribuem a tarefas diferentes.
- **Instruções:** Mantenha TASK-151 no backlog da etapa 09 com escopo e estimativa M (até 4 h). Ela segue dependendo de TASK-145 e sendo pré-requisito de TASK-225. Não altere TASK-218 nem TASK-233 por esta decisão. O dono de TC-568 e TC-569 em produção será definido à parte. Pronto quando TASK-151 estiver ativa, sem mudança de escopo.
- **Aprovação:** Ichiro aprovou (#35); Wagner ainda não votou.

#### TASK-152: Conferir no sistema em uso que os registros não guardam dado pessoal, com todas as travas de segurança

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter a conferência de que os registros do sistema não guardam dado pessoal, com as mesmas 2 horas e todas as travas de segurança. O texto antigo manda tirar tarefas que protegem o ambiente real. Uma delas é exigida pelo próprio critério de pronto. Nenhuma foi cortada pela decisão geral. O texto também fala de um risco que não existe mais, porque o nível de segurança foi mantido.
- **O que se perde:** Não se perde proteção. O custo é só acertar o texto da tarefa.
- **Rever se:** o arquivo de decisões mostrar que alguma tarefa anterior saiu, ou se o texto oficial da tarefa for diferente do que li.
- **Próximo passo:** Conferir o estado das tarefas anteriores no arquivo de decisões antes de executar.
- **Instruções:** Execute a tarefa como está no backlog da etapa 09, sem mudança de escopo. Mantenha todas as dependências: TASK-25, TASK-43, TASK-46, TASK-63, TASK-145 e TASK-244. A TASK-225 continua dependendo desta. Não execute sem a trava comum de produção (TASK-244) passando, como exige a pré-condição do critério de aceite. Siga o roteiro de testes em produção (TASK-145) para autorização, janela e limpeza, e confirme que a nota de teste foi removida. Se DECISOES.md mostrar que alguma dependência saiu, pare e peça decisão humana. Pronto quando o critério de aceite original passa para TC-617 e TC-618.
- **Aprovação:** Ichiro aprovou (#32); Wagner ainda não votou.

#### TASK-153: Cortar a revisão de privacidade separada e juntá-la à aprovação do encarregado de dados

**Cortar**, versão 3, 2 → 0 h.

- **Justificativa:** Decido cortar a tarefa separada, não a revisão. Os dois testes dela já rodam a cada mudança no programa, em outra tarefa. A leitura por uma pessoa fica junto da aprovação do encarregado de dados, que já é obrigatória para liberar o sistema.
- **O que se perde:** Uma segunda parada para conferir a mesma lista.
- **Rever se:** Mudarem os dados pessoais guardados ou os serviços externos, ou a aprovação do encarregado sair do plano.
- **Próximo passo:** Incluir a revisão na tarefa da aprovação antes de remover esta.
- **Instruções:** Só execute se TASK-153 e TASK-231 estiverem fechadas nas versões atuais. Antes de remover, confirme que TC-575 e TC-633 seguem no aceite da TASK-220 e que a TASK-231 inclui a revisão humana do resultado. Se algo faltar, pare e pergunte. Remova a TASK-153 do backlog da etapa 09 e risque o ID, sem reutilizá-lo. Na TASK-225, troque a dependência da TASK-153 pela da TASK-231, que já existe. A menção à TASK-153 na decisão da TASK-245 sai com este corte; as outras dependências dela não mudam. Ajuste a rastreabilidade de TC-575 e TC-633. Horas: de 2 para 0. Pronto quando os dois testes têm dono ativo, a revisão está na TASK-231 e nada cita a TASK-153.
- **Depende de:** TASK-231
- **Aprovação:** Ichiro aprovou (#38); Wagner ainda não votou.

#### TASK-218: Manter completo o teste de permissões e chaves e incluir a leitura final das permissões

**Manter**, versão 3, 8 h.

- **Justificativa:** Mantenho o teste inteiro, porque ele prova que nenhuma conta passa do que pode fazer. Trago para cá uma leitura que estava na conferência final e olhava as mesmas permissões. Assim ela é feita uma vez só.
- **O que se perde:** Nada. Um teste muda de tarefa.
- **Rever se:** O nível de segurança mudar por decisão registrada, ou a decisão da TASK-38 mudar.
- **Próximo passo:** Incluir o teste que vem da conferência final.
- **Instruções:** Mantenha TC-559, 560, 561, 562, 563, 565 e 574 e todas as dependências atuais: TASK-24, 145, 148, 178, 233, 244 e 245. Se a TASK-226 estiver fechada na versão que tira o TC-272, execute-o aqui, junto com TC-559 e TC-562, sem repetir a mesma simulação. Use o script da TASK-148 onde ele servir. TC-565 e TC-563 continuam donos das conferências do bucket de PDFs e da retenção da trilha. Se a TASK-38 estiver fechada e com as condições cumpridas, inclusive o aceite do pacote interno, retire do TC-565 os passos da varredura e da etiqueta dela, e do TC-562 a permissão dada à varredura. No TC-574, confira só os alarmes de leitura que continuam ativos depois da DEC-01. O vínculo do TC-569 entre TASK-233, 218 e 151 é contraditório no backlog: avise os decisores, sem corrigir sozinho. Horas: 8. Pronto quando os oito casos passam e a ficha cita só o que continua no plano.
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#38); Wagner ainda não votou.

#### TASK-219: Teste de entrada e prazos de guarda: tirar repetições e reunir aqui as leituras da proteção de entrada

**Simplificar**, versão 3, 4 h.

- **Justificativa:** Mantenho as 4 horas e reúno aqui todas as leituras da proteção de entrada. Hoje a mesma regra é lida em três testes, de duas tarefas. Lendo uma vez só, nada deixa de ser conferido. As outras repetições que eu já tinha tirado continuam de fora.
- **O que se perde:** As leituras repetidas da mesma configuração.
- **Rever se:** A medição mostrar que a tarefa cabe em até 2 horas, ou o nível de segurança mudar por decisão registrada.
- **Próximo passo:** Ajustar esta tarefa junto com a conferência final.
- **Instruções:** Siga o plano de implementação da DEC-10. Mantenha TC-555, 621, 624 e 632, 4 h e todas as dependências atuais, inclusive TASK-145 e 244. Se a TASK-226 estiver fechada na versão que tira o TC-477 e a leitura em produção do TC-220, execute-os aqui com o TC-555, lendo a regra de limite uma só vez; mantenha do TC-477 as conferências de segundo fator, certificado e membros da conta. A parte local do TC-220 continua onde está. Na etapa 08: em TC-621, marque o passo 3 como coberto por TC-565 passo 1; em TC-624, marque o passo 1 como coberto por TC-563 passo 2 e o passo 2 como coberto por TC-565. Deixe a conferência de PITR e TTL só em TC-624 e tire-a de TC-621. Na descrição, não cite restauração; ela fica com TC-626 e TC-627. Pronto quando os passos repetidos aparecem como cobertos em outro caso e os seis casos seguem no critério de aceite.
- **Aprovação:** Ichiro aprovou (#39); Wagner ainda não votou.

#### TASK-221: Testar no sistema real só os alarmes da aplicação que continuam no plano

**Simplificar**, versão 2, 8 → 5 h.

- **Justificativa:** Decido encolher o teste dos alarmes da aplicação, em vez de cortá-lo. A decisão geral de segurança tira só os alarmes repetidos. Os outros continuam no sistema e precisam de um teste real antes de ir ao ar. Outras tarefas contam com esse teste para se dar por prontas. Estimo 5 horas, em proporção ao número de alarmes que ficam.
- **O que se perde:** O teste dos alarmes que saem. A economia de cerca de 3 horas já estava na conta da decisão geral.
- **Rever se:** Quando a lista final de alarmes fechar, ou se um alarme falhar sem ser percebido.
- **Próximo passo:** Confirmar a lista final de alarmes e ajustar a tarefa junto com a TASK-48.
- **Instruções:** Só execute se TASK-221 e DEC-01 estiverem fechadas e se o pacote interno citado na DEC-01, fora deste repositório, tiver o aceite de quem responde pelos dados e pela arquitetura; peça a Ichiro. Na TASK-221, mantenha o teste em produção com o script da TASK-149 para cada alarme da aplicação que continua na TASK-48. Retire só os testes dos alarmes que saem pela lista do pacote interno. Se a TASK-176 estiver fechada com o corte, retire também o disparo real do alarme ligado à rotina que ela remove, inclusive no Go/No-Go. Mantenha as dependências de TASK-48, TASK-149 e TASK-244 e o vínculo com a TASK-225. Horas: de 8 para cerca de 5, a confirmar. Pronto quando cada alarme ativo tem caso de teste e nenhum alarme retirado segue citado na tarefa.
- **Depende de:** DEC-01
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#35); Wagner ainda não votou.

#### TASK-222: Manter o teste de todos os alarmes de auditoria, inclusive o dos lembretes automáticos, com 8 horas

**Manter**, versão 3, 8 h.

- **Justificativa:** Mantenho o teste completo. Na versão anterior, tirei a prova de um alarme que achei ligado só à rotina de desfazer baixas. Ele também vigia os lembretes automáticos, que ficam no plano, então o teste dele volta.
- **O que se perde:** Nada. O teste volta ao plano.
- **Rever se:** Alarmes das TASK-30, 31, 47, 181 ou 182 forem cortados, ou outra tarefa assumir estes testes.
- **Próximo passo:** Conferir a lista de alarmes junto com a tarefa que os cria.
- **Instruções:** Mantenha a TASK-222 no backlog da etapa 09 com 8 h, prioridade Alta e os testes TC-595 a TC-612 dos alarmes das TASK-30, 31, 47, 181 e 182. No TC-612, se a TASK-176 estiver fechada com o corte, confira só os quatro lembretes da TASK-41 e tire a citação à rotina cortada. Mantenha a dependência da TASK-225 em relação à TASK-222 e a trava da TASK-244. Registre em pp-resultados.md as premissas que a TASK-160 aponta para cá. Leve para o plano de implementação da DEC-10: o texto da TASK-225 não cita a TASK-222, embora a tabela de dependências cite. Pronto quando cada alarme que continua no plano tem teste aqui e os critérios das TASK-30, 181 e 182 continuam apontando para ela.
- **Aprovação:** Ichiro aprovou (#40); Wagner ainda não votou.

#### TASK-223: Testar todos os alarmes que continuarem ligados e a entrega protegida dos avisos antes de ir ao ar

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o teste de todos os alarmes que continuam ligados, e não só de 5. Hoje o plano testa cerca de 27 alarmes e também confere se os avisos chegam de forma protegida. O parecer não diz quais seriam os 5. A regra geral de segurança só permite cortar o que é repetido. O teste é automático e leva poucos minutos a mais para cada alarme extra, então a economia de 3 horas não está provada.
- **O que se perde:** Perde-se uma economia de até 3 horas, que o parecer não comprovou.
- **Rever se:** Quando a lista de alarmes ligados mudar, ou após o primeiro mês de uso, na revisão dos limites com o uso real.
- **Próximo passo:** Confirmar quantos alarmes sobraram após o corte geral e ajustar a tarefa junto com as outras mudanças do planejamento.
- **Instruções:** Só execute se TASK-223 estiver fechada, e aplique a mudança seguindo o plano de implementação da DEC-10. Confira antes o texto atual da TASK-223 no backlog da etapa 09. Mantenha no aceite o TC-613 e o TC-614. Ajuste a lista do TC-613 para exatamente os alarmes nativos que continuam ativos após a DEC-01, incluindo o que sobrou da TASK-180. Nenhum alarme ativo pode ficar fora. Mantenha as dependências do plano: TASK-45, TASK-47, TASK-149, TASK-179, TASK-180 e TASK-244. Retire uma delas só se DECISOES.md a marcar como cortada, e nesse caso registre o que a substitui. Mantenha o gate de produção (TASK-244) como pré-condição. Horas: 4. Reestime só se a lista de alarmes cair de forma relevante. Pronto quando a lista do TC-613 bate com os alarmes ativos, o TC-614 segue no aceite e as dependências batem com DECISOES.md.
- **Aprovação:** Ichiro aprovou (#34); Wagner ainda não votou.

#### TASK-224: Manter o teste real de recuperação da cópia de segurança antes de o sistema entrar no ar

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o teste real de recuperação da cópia de segurança, com 4 horas e texto novo. Uma cópia só vale se já foi recuperada uma vez, e é melhor descobrir uma falha antes de haver dados reais. O texto antigo justificava o teste com notas duplicadas e mudanças sem autor, que não são o assunto da tarefa. Ele também mandava soltar a conferência que o próprio teste precisa rodar.
- **O que se perde:** Nenhuma proteção se perde. O teste usa uma tabela pequena e não prova o comportamento com o volume real.
- **Rever se:** Quando mudarem o banco de dados, a forma de cópia de segurança ou o acesso de emergência.
- **Próximo passo:** Conferir se a conferência pós-recuperação ainda cobre alarmes já cortados e registrar esta decisão no arquivo de decisões.
- **Instruções:** Só comece quando esta decisão estiver votada ali e a pausa da implementação (DEC-08 e DEC-09) tiver terminado. Confira se a ficha da TASK-224 no backlog da etapa 09 do repositório do ERP é igual à do GitLab; se divergir, pare e avise. Execute a TASK-224 como está na ficha. Não altere dependências: TASK-145, TASK-162, TASK-175, TASK-206, TASK-230 e TASK-244 continuam como pré-requisitos. Se a conferência da TASK-206 ainda tratar de alarmes cortados na DEC-01, não edite; registre o ponto para o plano de implementação da DEC-10. Pronto quando o critério de aceite original passa: TC-626 e TC-627, recuperação em menos de 24 horas, conferência com saída 0 e cópia temporária removida.
- **Aprovação:** Ichiro aprovou (#34); Wagner ainda não votou.

#### TASK-225: Manter a limpeza dos dados de teste antes de carregar as notas reais, como última etapa dos testes

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter a limpeza dos dados de teste antes de carregar as notas reais, com 2 horas e texto novo. O plano de lançamento exige sistema vazio antes do primeiro dado real. A limpeza tem de vir depois de todos os testes que deixam dados para trás. O texto antigo falava de entrega de versões, outro assunto, e mandava soltar ligações, até uma que outra decisão já manteve. Isso podia deixar sobra de teste entre as notas reais.
- **O que se perde:** Nenhuma proteção se perde. A limpeza segue esperando muitas etapas e travas, o que custa um pouco de tempo.
- **Rever se:** Quando mudar o plano de lançamento, entrar ou sair um teste que deixa dados, ou mudar a data da carga das notas antigas.
- **Próximo passo:** Definir quem autoriza a limpeza e registrar esta decisão no arquivo de decisões.
- **Instruções:** Só comece quando esta decisão estiver votada ali e a pausa da implementação (DEC-08 e DEC-09) tiver terminado. Confira se a ficha da TASK-225 no backlog da etapa 09 do repositório do ERP é igual à do GitLab; se divergir, pare e avise. Execute a TASK-225 como está na ficha. Não altere dependências: as 15 tarefas da ficha continuam como pré-requisitos, incluindo a TASK-221 na versão reduzida pela DEC-01 e a TASK-244. Não comece sem a autorização registrada do responsável técnico. Antes de rodar, confirme que as regras de vencimento reaplicadas não afetam as notas antigas da carga do histórico; se houver dúvida, pare e pergunte. Qualquer ajuste de dependência vai para o plano de implementação da DEC-10. Pronto quando o critério de aceite original passa: TC-573 e contagem de itens de teste igual a 0. A carga do histórico só começa depois.
- **Aprovação:** Ichiro aprovou (#34); Wagner ainda não votou.

#### TASK-226: Fazer a conferência final sem repetir leituras que outras duas tarefas já fazem

**Simplificar**, versão 3, 8 → 6 h.

- **Justificativa:** Decido tirar daqui três testes que outras duas tarefas já fazem. O plano dizia duas coisas ao mesmo tempo: uma ficha mandava rodá-los aqui e outra mandava rodá-los lá. Escolho um dono só. A liberação continua exigindo que todos passem.
- **O que se perde:** A repetição das mesmas leituras no fim.
- **Rever se:** A decisão da TASK-38 mudar, ou uma proteção conferida aqui for retirada.
- **Próximo passo:** Ajustar as três tarefas juntas.
- **Instruções:** Só execute se TASK-226, TASK-218 e TASK-219 estiverem fechadas nas versões atuais. Passe a execução do TC-272 para a TASK-218, como a ficha da TASK-34 já diz, e a do TC-477 e da leitura em produção do TC-220 para a TASK-219, como a ficha da TASK-173 já diz. Mantenha aqui TC-218, 219, 249, 506, 511 e 566. O Go/No-Go continua exigindo o resultado de todos, inclusive dos que mudaram de tarefa. Se a TASK-38 estiver fechada e com as condições cumpridas, inclusive o aceite do pacote interno, retire o TC-594, troque o TC-566 por um caso que confira só a recusa de arquivo de outro tipo e a entrega como anexo, e tire do TC-249 a etiqueta da varredura e o arquivo de teste. Se não, mantenha os três. Mantenha as dependências de TASK-150, 160, 174, 218, 219 e 244. Horas: de 8 para 6. Pronto quando cada caso tem um único dono e todos os resultados estão no Go/No-Go.
- **Depende de:** TASK-218, TASK-219
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#38); Wagner ainda não votou.

#### TASK-160: Conferir no sistema no ar só o que nenhuma outra tarefa prova, com 2 horas

**Simplificar**, versão 3, 4 → 2 h.

- **Justificativa:** Decido reduzir esta tarefa ao que só ela faz. Antes escrevi que nenhuma outra tarefa fazia essas provas. Comparando uma a uma, vi que isso só vale para duas. As outras já são provadas em testes que continuam no plano. Nenhuma prova some: cada uma fica com o lugar anotado.
- **O que se perde:** A segunda conferência das mesmas coisas no sistema no ar.
- **Rever se:** Um dos testes que assumem uma prova sair do plano, ou uma delas falhar.
- **Próximo passo:** Montar a lista de onde cada prova acontece.
- **Instruções:** Mantenha a TASK-160 com prioridade Bloqueante, como primeira da Fase 3, a trava da TASK-244 e a dependência das TASK-225 e 226 em relação a ela. Execute aqui só a PP-23 e a PP-25. Para as outras, registre data e destino em pp-resultados.md: PP-18 em TC-219; PP-22 na TASK-224; PP-37 nas TASK-166 e 42; PP-24 e PP-41 em TC-563; PP-47 a PP-49, PP-51, PP-60 e PP-61 nos disparos da TASK-222; PP-27, 28, 42, 45, 53, 56 e 57 em TC-542, TC-559, TC-560 e TC-562; PP-50 na TASK-163. Se um destino não provar a premissa, ela volta para esta tarefa. PP-06 e PP-12 só saem se a TASK-38 estiver fechada e com as condições cumpridas, inclusive o aceite do pacote interno. Horas: de 4 para 2. Pronto quando as duas provas passam, cada outra premissa tem destino e o Go/No-Go exige o resultado de todas.
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#38); Wagner ainda não votou.

### Documentação

#### TASK-246: Fazer o inventário de dados pessoais e fornecedores, conferido contra o programa

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o inventário de dados pessoais, com 4 horas. Ele mostra quais dados o sistema guarda, por quanto tempo e quem mais os recebe, e isso ajuda a responder rápido a um vazamento. O texto anterior mandava soltar a tarefa que limita para onde o sistema se conecta. A conferência automática do inventário precisa dela, e ela continua no plano. Então essa ligação fica.
- **O que se perde:** Até 4 horas de trabalho.
- **Rever se:** mudarem os dados guardados ou os fornecedores.
- **Próximo passo:** Confirmar se a empresa já tem um inventário geral onde este sistema possa entrar como anexo curto.
- **Instruções:** Execute a TASK-246 como está no backlog da etapa 09: registrar cada dado pessoal tratado e cada fornecedor, com a avaliação, conferido contra o código. Mantenha as dependências de TASK-110, TASK-173 e TASK-245. A da TASK-171 sai se o corte dela estiver fechado; o serviço de senhas vazadas continua no inventário, porque o sistema ainda o consulta. Horas: 4. Pronto quando TC-633 e TC-575 passam na verificação de segurança do CI e o arquivo do inventário existe em docs/privacidade/.
- **Aprovação:** Ichiro aprovou (#34); Wagner ainda não votou.

#### TASK-154: Cortar a tarefa separada do mapa de contas técnicas, que já está na especificação e no roteiro

**Cortar**, versão 3, 2 → 0 h.

- **Justificativa:** Decido cortar esta tarefa. Antes eu a mantive porque achei que ninguém mais cobria o mapa. Comparando, vi que ele já está na especificação e que o roteiro já mostra a conta de cada passo. Um trecho escrito à mão no roteiro seria apagado, porque ele é gerado por programa.
- **O que se perde:** A cópia do mapa dentro do roteiro local. O mapa original continua.
- **Rever se:** O roteiro local deixar de mostrar a conta de cada passo, ou o mapa sair da especificação.
- **Próximo passo:** Conferir o roteiro novo da TASK-14 e remover a tarefa.
- **Instruções:** Remova a TASK-154 do backlog da etapa 09 e risque o ID, sem reutilizá-lo. A matriz identidade x passo continua na especificação da etapa 05, em um só lugar. O bloco de perfis continua nas TASK-14 e TASK-21, sem mudar escopo nem horas delas. Tire a TASK-154 da lista de dependentes das TASK-14, 21 e 22 e ajuste a rastreabilidade. Se algum padrão exigir a matriz inteira dentro do roteiro local, pare e pergunte. Horas: de 2 para 0. Pronto quando o roteiro gerado pela TASK-14 mostra a identidade de cada passo e nada cita a TASK-154.
- **Aprovação:** Ichiro aprovou (#38); Wagner ainda não votou.

#### TASK-155: Cortar a tarefa de indicar a conta técnica em cada passo, porque o gerador de roteiros já faz isso

**Cortar**, versão 3, 2 → 0 h.

- **Justificativa:** Decido cortar esta tarefa. Antes eu a mantive porque os roteiros precisam dizer qual conta executa cada passo. Comparei com o gerador de roteiros do projeto e vi que ele já faz isso sozinho e ainda recusa conta errada. A informação continua nos roteiros; só sai o trabalho repetido.
- **O que se perde:** Nada do conteúdo. Sai o tempo reservado para escrever o que já sai pronto.
- **Rever se:** Um roteiro sair sem a conta técnica de cada passo, ou o projeto deixar de usar o gerador.
- **Próximo passo:** Gerar um roteiro e confirmar a informação antes de remover a tarefa.
- **Instruções:** Antes de remover, gere de novo um roteiro com o estado.py e confirme que cada passo mostra a identidade; se não mostrar, pare e pergunte. Remova a TASK-155 do backlog da etapa 09 e risque o ID, sem reutilizá-lo. Na TASK-59, tire a dependência da TASK-155 e mantenha as das TASK-58, 123 e 159, que geram os roteiros usados por ela. As menções à TASK-155 nas decisões da TASK-50 e da TASK-159 saem com este corte; o resto delas não muda. Todo roteiro novo deve ser gerado pelo estado.py. Horas: de 2 para 0. Pronto quando nenhum runbook.md fica sem a identidade de cada passo e nada cita a TASK-155.
- **Aprovação:** Ichiro aprovou (#38); Wagner ainda não votou.

#### TASK-156: Manter completo o roteiro de atendimento a pedidos de clientes sobre seus dados

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido não aprovar o encurtamento e manter completo o roteiro de atendimento a pedidos de clientes sobre seus dados. A regra interna manda responder em 15 dias, entregar uma cópia dos dados, tornar os dados anônimos quando o prazo de guarda vence e registrar todo pedido, mesmo o não atendido. O texto curto ficava só com a consulta. A decisão geral sobre limpeza de dados mantém essas rotinas. Vazamento é tratado em outro roteiro.
- **O que se perde:** Deixo de poupar até 2 horas estimadas de escrita, num projeto com um só desenvolvedor.
- **Rever se:** a regra interna mudar o atendimento a clientes, ou se anonimizar e registrar pedidos saírem do plano com aval do encarregado.
- **Próximo passo:** Conferir o texto oficial da tarefa e manter nele o prazo de 15 dias, a cópia dos dados, a anonimização e o registro.
- **Instruções:** Mantenha a descrição e o critério de aceite atuais: roteiro com TX-13, TX-16 e TX-17, prazo de 15 dias, responsável e registro de cada atendimento, com os testes TC-628 a TC-630 e TC-632 citados. Mantenha as dependências de TASK-14, TASK-198, TASK-201 e TASK-202. Não inclua resposta a vazamento: isso é da TASK-157. Se TASK-198 ou TASK-201 aparecerem como cortadas em DECISOES.md, não altere a tarefa e registre a divergência para nova votação. Horas: 4. Pronto quando a tarefa no backlog da etapa 09 segue com esse escopo e cita esta decisão.
- **Aprovação:** Ichiro aprovou (#32); Wagner ainda não votou.

#### TASK-157: Fazer o guia de resposta a vazamento de dados, com o bloqueio de acessos já emitidos escrito nele

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter o guia de resposta a vazamento de dados, porque o prazo para avisar é curto. O texto anterior soltava a tarefa separada que explicava como bloquear acessos já emitidos, sem dizer onde esse passo ficaria. Agora ele fica escrito e testado neste guia. As horas continuam em 4, porque a descrição da tarefa já citava esse passo.
- **O que se perde:** Nada do plano atual. O guia só fica um pouco maior.
- **Rever se:** a empresa tiver um plano geral de incidentes, ou se mudarem os dados guardados ou os fornecedores.
- **Próximo passo:** Escrever o passo de bloqueio neste guia antes de retirar a tarefa separada.
- **Instruções:** Execute a TASK-157 do backlog da etapa 09: contenção, avaliação e comunicação. Escreva no próprio runbook o passo a passo da Q-NS-35 (negar sessões já emitidas da função comprometida), que a descrição da tarefa já cita, e simule esse passo na mesma execução. Se a TASK-228 estiver fechada com o corte, retire a dependência dela só depois de esse passo estar escrito; se não, mantenha. Mantenha a TASK-14. Horas: 4. Se passar disso, avise os decisores. Pronto quando a execução registrada por 'estado.py runbook' estiver 'concluida', com esse passo incluído.
- **Aprovação:** Ichiro aprovou (#33); Wagner ainda não votou.

#### TASK-227: Manter o guia das rotinas do administrador e anotar nele o prazo dos dois roteiros adiados

**Manter**, versão 3, 4 h.

- **Justificativa:** Mantenho o guia completo para tudo o que existe no lançamento. Os dois roteiros adiados ficam anotados com data limite, e a limpeza anual lembra de conferir. Assim o adiamento não depende da memória de ninguém.
- **O que se perde:** Nada. O guia recebe os dois roteiros quando eles forem feitos.
- **Rever se:** O adiamento dos dois roteiros não for aceito, a limpeza anual sair do plano, ou outra pessoa assumir a operação.
- **Próximo passo:** Escrever o passo que confere a data limite na rotina anual.
- **Instruções:** Se a DEC-03 estiver fechada e com o aceite do encarregado de dados, escreva o guia com TX-11, 12, 13, 16, 17 e 18. Para TX-14 e TX-15, inclua na rotina anual um passo que confere a data limite: 4 anos após o primeiro deploy. Mantenha na rotina anual a conferência do número de contas ativas (esperado: 1), que a etapa 06 descreve junto do TX-14. Sem o aceite, escreva o guia com TX-11 a TX-18. Mantenha o mês da rotina anual, o backup prévio, --confirmar ‹N›, a data de referência não futura e as dependências de TASK-14, 177, 179, 196, 197, 198, 201, 202 e 203. As dependências de TASK-199 e TASK-200 deixam de bloquear o primeiro deploy; quando elas forem feitas, complete o guia. Horas: 4. Pronto quando o guia roda com --simular e traz a data limite.
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#41); Wagner ainda não votou.

#### TASK-228: Juntar ao roteiro de incidente o passo de cortar acessos de conta comprometida, com teste simulado

**Cortar**, versão 2, 2 → 0 h.

- **Justificativa:** Decido cortar esta tarefa separada. Mas o corte só acontece depois que o passo de cortar os acessos de uma conta técnica comprometida estiver escrito e testado no roteiro de incidente. A decisão geral sobre segurança já trata esta tarefa como repetida. O roteiro de incidente já prevê essa contenção. Sem essa conferência, um passo de emergência poderia se perder.
- **O que se perde:** Perco um roteiro separado para esse passo. Ele passa a existir só dentro do roteiro de incidente.
- **Rever se:** o teste simulado falhar ou se outra pessoa assumir a operação.
- **Próximo passo:** Incluir o passo e o teste simulado no roteiro de incidente e, só depois, retirar esta tarefa.
- **Instruções:** Só execute se TASK-228, TASK-157 e DEC-01 estiverem fechadas e se o pacote interno citado na DEC-01, fora deste repositório, tiver o aceite de quem responde pelos dados e pela arquitetura; peça a Ichiro. Antes de remover: (1) confirme que a ficha da TASK-157 traz o passo de negar sessões anteriores da role comprometida (Q-NS-35); (2) acrescente ao critério de aceite da TASK-157 uma execução simulada desse passo, registrada como 'concluida'; (3) retire a dependência da TASK-157 em relação à TASK-228 e atualize o caminho crítico da Fase 2; (4) mova para a TASK-157 a ligação de Q-NS-35 na matriz de rastreabilidade. Se a TASK-157 precisar de mais horas, registre o novo valor. Depois, remova a TASK-228 do backlog da etapa 09 e risque o ID, sem reutilizá-lo. Pronto quando nenhuma tarefa ativa depender da TASK-228, nenhum documento a citar como obrigatória e a TASK-157 cobrir o passo e a simulação.
- **Depende de:** DEC-01, TASK-157
- **Exige aceite por escrito** (regra 7).
- **Aprovação:** Ichiro aprovou (#34); Wagner ainda não votou.

#### TASK-229: Manter o roteiro de renovação e troca do certificado que protege a entrada do sistema

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter a tarefa. O motivo do corte diz que não haverá certificado a renovar. Mas o plano mantém esse certificado na entrada do sistema, como exigência antes de ir ao ar. A decisão geral sobre segurança manteve o nível atual e não cortou esta tarefa. O certificado vence, e o aviso de vencimento manda seguir este roteiro. Sem ele, a renovação e a troca de emergência ficariam no improviso.
- **O que se perde:** Deixo de economizar 2 horas no planejamento.
- **Rever se:** uma decisão aprovada retirar esse certificado da entrada do sistema.
- **Próximo passo:** Manter a tarefa no plano, com o escopo e as 2 horas atuais.
- **Instruções:** Mantenha a TASK-229 no backlog da etapa 09 com o escopo atual: runbook de rotação da CA própria e do certificado de cliente usado na origem, cobrindo renovação programada e troca por vazamento (Q-NS-38, AM-44). Inclua o passo de atualizar a data de vencimento usada pelo lembrete. Na Fase 0, faça só validate e plan com data de teste. A aplicação com a data real fica na etapa 11. Estimativa: 2 horas. Pronto quando o runbook cobrir renovação, troca emergencial e atualização do lembrete, e o critério de aceite da ficha passar.
- **Aprovação:** Ichiro aprovou (#34); Wagner ainda não votou.

#### TASK-230: Fazer um guia curto de restauração do banco que usa o roteiro automático de conferência

**Manter**, versão 2, 2 h.

- **Justificativa:** Decido manter o guia de restauração com 2 horas, sem absorver o roteiro automático que confere o banco depois de restaurar. Esse roteiro invalida senhas e sessões antigas, refaz apagamentos de dados pessoais e confere contagens. Feito à mão, sob pressão, um passo esquecido pode reativar acesso antigo ou trazer de volta dado já apagado. Nenhuma decisão corta esse roteiro. Então o guia só o chama, e o ensaio de restauração segue possível.
- **O que se perde:** Nada do plano atual. Só fica descartada a ideia de trocar o roteiro automático por passos manuais.
- **Rever se:** o banco ou o volume mudarem, ou se alguma decisão cortar o roteiro automático de conferência.
- **Próximo passo:** Fazer o guia junto com o roteiro automático de conferência.
- **Instruções:** Execute TASK-230 do backlog da etapa 09 como guia curto: restaurar para tabela temporária, rodar scripts/pos-restauracao.sh (entrega da TASK-206) e só então trocar o nome e apontar a aplicação, na ordem do TC-627 e conforme 06-data-modeling §2.8. Não copie a lógica do script para o runbook. Mantenha as dependências de TASK-14 e TASK-206 e o bloqueio sobre TASK-224. Pronto quando a execução registrada por 'estado.py runbook' estiver 'concluida'. Se DECISOES.md registrar corte da TASK-206, pare e peça nova decisão.
- **Aprovação:** Ichiro aprovou (#34); Wagner ainda não votou.

#### TASK-231: Manter a base legal do fornecedor de rede e juntar aqui a revisão da lista de dados pessoais

**Manter**, versão 3, 2 h.

- **Justificativa:** Mantenho a tarefa, porque sem a base legal e a aprovação registradas o sistema não pode ser liberado. Acrescento a revisão da lista de dados pessoais. O encarregado já precisa aprovar aqui, então ele vê as duas coisas de uma vez.
- **O que se perde:** Nada. A revisão muda de lugar.
- **Rever se:** A base legal passar para outro documento aceito pela checagem de liberação, ou mudar o fornecedor.
- **Próximo passo:** Combinar com o encarregado de dados a data da aprovação.
- **Instruções:** Mantenha a descrição e o critério de aceite atuais: passos do lembrete de auditoria do fornecedor de rede e registro da base legal e da aprovação do encarregado no arquivo lido pela checagem de liberação (TASK-54). Mantenha as dependências de TASK-41, TASK-54 e TASK-173 e o bloqueio da TASK-225. Se a TASK-153 estiver fechada com o corte, acrescente: revisão humana do inventário de dados pessoais e dos destinos de rede, com TC-575 e TC-633 verdes na TASK-220, e o relatório arquivado com nome e data. Acrescente então as dependências de TASK-220 e TASK-246. Horas: 2. Pronto quando o arquivo traz a base legal, a aprovação e o resultado da revisão.
- **Aprovação:** Ichiro aprovou (#38); Wagner ainda não votou.

#### TASK-159: Manter um roteiro curto para investigar falhas no ambiente local

**Manter**, versão 2, 4 h.

- **Justificativa:** Decido manter a tarefa. O motivo do corte diz que o registro de eventos do sistema já basta. Mas não achei nenhum guia que mostre onde abrir o painel e qual consulta usar numa falha. Duas outras tarefas dependem desta, e ela fecha a sequência obrigatória da primeira fase. Cortar travaria essas tarefas e deixaria o plano sem nenhum roteiro de investigação de falhas.
- **O que se perde:** Deixo de economizar 4 horas no planejamento.
- **Rever se:** surgir outro guia testado para investigar falhas e as tarefas que dependem desta passarem a usar esse guia.
- **Próximo passo:** Manter a tarefa como está, com as 4 horas previstas, e escrever um roteiro curto.
- **Instruções:** Mantenha a TASK-159 no backlog da etapa 09 com o escopo atual: gerar docs/runbooks/debug/local/passos.yaml e runbook.md com o painel e as consultas salvas da TASK-50. Mantenha as dependências: a TASK-155 e a TASK-59 dependem da TASK-159, que fecha o caminho crítico da Fase 0. Escreva um roteiro curto: onde abrir o painel, qual consulta usar e como seguir um pedido pelo identificador de correlação. Não crie aqui o roteiro de produção, que é assunto separado. Estimativa: 4 horas. Pronto quando a execução estiver registrada como 'concluida'.
- **Aprovação:** Ichiro aprovou (#33); Wagner ainda não votou.
