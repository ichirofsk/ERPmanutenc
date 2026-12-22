# ERPmanutenc

Site e registro das decisões sobre o plano do ERP. Cada parecer traz a proposta, a defesa e um texto para agentes.

**Site:** https://ichirofsk.github.io/ERPmanutenc/ · **Registro oficial:** [DECISOES.md](DECISOES.md)

> Este repositório é público. Não escreva nomes de clientes, domínios, contas, valores ou detalhes de segurança. O detalhe fica no GitLab.

## Como uma decisão anda

1. Você abre o site e marca **Aprovar** ou **Não aprovar**. Escreva o porquê: ele é obrigatório para não aprovar. Se você aprovar sem escrever, o registro diz que você aceitou a defesa do parecer.
2. **Enviar pelo GitHub** abre uma issue já preenchida. Você só confirma. A conta que abre a issue prova quem decidiu.
3. A automação confere a conta, grava em `DECISOES.md`, responde na issue e a fecha.
4. Com os dois votos a favor, o parecer vai para **Aprovados**. Com um a favor e um contra, ele vai para **Divergências**, com os dois argumentos lado a lado. Com os dois contra, ele espera uma nova versão.
5. Uma nova versão, ou uma decisão nova, entra pelo próprio site e zera os votos daquele parecer.
6. A skill de cada um mostra o que mudou e, a cada parecer aprovado pelos dois, pergunta se vira merge request no ERP ou se fica só documentado.

## Como se sabe quem aprovou

- O site não pergunta quem você é. O voto é da conta do GitHub que envia.
- Quem conta é a conta do GitHub que abriu a issue. A automação lê esse dado do próprio GitHub e só aceita as contas de `config.json`.
- Cada voto no site tem o link "ver a prova", que abre a issue com o autor e o horário.
- Limite: quem tem permissão de escrita no repositório consegue editar `DECISOES.md` à mão. A mudança aparece no histórico do git, com autor, e não terá uma issue que a comprove.

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `DECISOES.md` | Cada decisão com a defesa e o porquê de cada pessoa, e o registro numerado, só com acréscimos. É a fonte oficial. |
| `pareceres.json` | Texto de cada parecer, com `para_agente`. |
| `config.json` | Quem pode decidir. |
| `scripts/estado.py` | Mostra o estado e o que mudou desde um número. |
| `scripts/registrar.py` | Usado pela automação para gravar as decisões. |
| `.claude/skills/` | Skills `erp-decisoes-ichiro` e `erp-decisoes-wagner`. |

Testes: `python3 -m unittest discover tests`
