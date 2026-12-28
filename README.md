# ERPmanutenc

Site e registro das decisões sobre o plano do ERP. Cada parecer traz a proposta, a defesa e um texto para agentes.

**Site:** https://ichirofsk.github.io/ERPmanutenc/ · **Registro oficial:** [DECISOES.md](DECISOES.md)

> Este repositório é público. Não escreva nomes de clientes, domínios, contas, valores ou detalhes de segurança. O detalhe fica no GitLab.

## Como uma decisão anda

1. Ichiro abre o site por [este endereço](https://ichirofsk.github.io/ERPmanutenc/?para=ichiro), que libera os botões de decidir. Ele decide e explica por quê, e a decisão fica **Em revisão**. Wagner abre a [tela dele](https://ichirofsk.github.io/ERPmanutenc/?para=wagner), que mostra só isso, e marca **Aprovar** ou **Não aprovar**. Aprovar não pede texto. Ao não aprovar o que o outro já aprovou, a observação é opcional; nos outros casos, o motivo é obrigatório.
2. **Enviar pelo GitHub** abre uma issue já preenchida. Você só confirma. A conta que abre a issue prova quem decidiu.
3. A automação confere a conta, grava em `DECISOES.md`, responde na issue e a fecha.
4. Se a revisão aprova, a decisão vai para **Aprovadas** e passa a valer. Se não aprova, vai para **Divergências**, e os dois alinham em conversa. O que ninguém decidiu fica em **A decidir**. Com os dois contra, vai para **A refazer** e espera uma nova versão.
5. Só Ichiro muda uma decisão ou cria outra, pelo próprio site. Uma nova versão zera os votos daquele parecer. O registro recusa uma nova versão enviada por outra conta, e o site sem os botões serve só para ler.
6. A skill de cada um mostra o que mudou e, a cada parecer aprovado pelos dois, pergunta se vira merge request no ERP ou se fica só documentado.

## Como se sabe quem aprovou

- O site não pergunta quem você é. O voto é da conta do GitHub que envia.
- Quem conta é a conta do GitHub que abriu a issue. A automação lê esse dado do próprio GitHub e só aceita as contas de `config.json`. O voto pode ter sido enviado pelo orquestrador, se a pessoa autorizou (veja Orquestradores).
- Cada voto no site tem o link "ver a prova", que abre a issue com o autor e o horário.
- Limite: quem tem permissão de escrita no repositório consegue editar `DECISOES.md` à mão. A mudança aparece no histórico do git, com autor, e não terá uma issue que a comprove.

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `DECISOES.md` | Cada decisão com a defesa e o porquê de cada pessoa, e o registro numerado, só com acréscimos. É a fonte oficial. |
| `CONSOLIDADO.md` | A entrada do workflow interno: decisões, justificativas, instruções, regras e pendências. Separa o que já vale do que ainda espera revisão. Refeito a cada voto por `scripts/consolidar.py`. |
| `pareceres.json` | Texto de cada parecer, com `para_agente`. |
| `config.json` | Quem pode decidir. |
| `scripts/estado.py` | Mostra o estado e o que mudou desde um número. |
| `scripts/registrar.py` | Usado pela automação para gravar as decisões. |
| `.claude/skills/` | Skills `erp-decisoes-ichiro` e `erp-decisoes-wagner`. |



## Orquestradores

`orquestra/orquestra.py` analisa cada decisão no terminal, em painéis do herdr:

| Papel | Modelo | O que faz | O que recebe |
|---|---|---|---|
| Maestro | Gemini | Monta a pauta, julga o debate e decide se há outra rodada | Texto com os nomes internos removidos |
| Mão na massa | Claude | Identifica o problema, busca fatos, pesa prós e contras, responde e fecha | O parecer e, só para leitura, os documentos do ERP |
| Rebatedor | Gemini | Tenta derrubar a recomendação | Texto com os nomes internos removidos |

As decisões gerais passam pelo debate completo, da DEC-01 em diante. As tarefas vão em lotes de até 5. A análise pronta entra no site e em `DECISOES.md`, mas **não conta como voto**. Texto que cite dado interno não é publicado.

Um decisor pode autorizar o orquestrador a votar por ele, com `configurar --votar-por LOGIN`. O voto sai pela conta do GitHub dessa pessoa. Se a análise sugere aprovar, ele aprova o parecer. Se não, publica a decisão como nova versão, já aprovada por essa pessoa. Os dois casos levam um parecer em linguagem simples: a decisão e o porquê, o que se perde, quando rever e o próximo passo. O orquestrador não vota quando a confiança é baixa, quando falta informação ou quando a decisão depende da resposta de alguém. Ele nunca troca um voto que já existe. A pessoa pode mudar o voto no site a qualquer momento.

Para abrir no Windows, rode `iniciar.cmd` dentro de um painel do herdr. Ele confere o que falta e cria o workspace "Decisoes ERP". A primeira vez faz só a DEC-01. As seguintes continuam de onde parou. `iniciar.cmd --tudo` inclui as tarefas.

Deploy fica fora deste fluxo. Quando houver, só o Claude executa, com um sim explícito de Ichiro ou Wagner.

Testes: `python3 -m unittest discover tests`
