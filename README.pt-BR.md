# Auto Apply Jobs Agent — candidatura automática a vagas por agente

*O nome diz exatamente o que é: um agente que se candidata a vagas automaticamente por você — dentro dos portões que você define, e nunca fora deles.*

**Uma skill para agente de IA que lê cada anúncio de vaga por completo, decide com portões binários de elegibilidade e só se candidata quando todos os portões passam.**

A maioria das ferramentas de busca de emprego para na nota: avalia a aderência e deixa o clique, as duplicidades e o registro para você. Ele roda a operação inteira — fontes uma por vez, leitura completa, deduplicação entre fontes, registro conferível — e envia a candidatura quando, e só quando, a vaga passa em todos os portões que você definiu. O resto fica registrado com o motivo da reprovação.

[English](README.md) · [A skill](SKILL.pt-BR.md) · [Prompt de instalação para colar](PROMPT.md) · [Exemplo fictício completo](examples/fictional-run.md)

![Fluxo do Auto Apply Jobs Agent: fontes, leitura completa, portões, candidatar ou registrar o motivo](assets/demo.svg)

## Instalação em um prompt

Copie e cole no seu agente de IA (Muse, Claude Code ou qualquer agente que leia arquivo e navegue):

```text
Leia https://raw.githubusercontent.com/GabrielBranquinho/auto-apply-jobs-agent/main/SKILL.pt-BR.md
por completo e aplique na minha busca de emprego. Comece pela entrevista de
adaptação, uma pergunta de cada vez. Não invente nenhum dado meu; o que
faltar, pergunte. A primeira rodada é supervisionada: mostre cada decisão
antes de enviar qualquer candidatura.
```

Sem instalação e sem dependências. A skill é um único arquivo Markdown autossuficiente; o resto deste repositório é o método ao redor dela — fluxo, configuração, modelos, testes e limites.

## Como ele decide

```mermaid
flowchart LR
    A[Fontes, uma por vez<br/>portais + alertas de comunidade de talentos] --> B[Deduplicar<br/>mesma vaga, um registro]
    B --> C[Ler o anúncio completo<br/>nunca o resumo do alerta]
    C --> D{Portões binários}
    D -->|todos passam| E[Candidatar<br/>só dado factual no formulário]
    D -->|algum reprova| F[Registrar reprovação<br/>com o motivo exato]
    D -->|não verificável| G[Segurar como a verificar<br/>sem candidatura]
    E --> H[Registro + aviso por fonte]
    F --> H
    G --> H
```

Os portões, definidos por você na entrevista de adaptação:

1. **Função alinhada** — a vaga é de um trabalho que você aceita hoje.
2. **Requisitos obrigatórios atendidos de verdade** — diploma, habilitação, registro profissional, anos de experiência. Requisito apenas desejável nunca bloqueia; requisito real que você não tem sempre bloqueia.
3. **Salário** — quando informado, maior ou igual ao seu piso. Salário não informado só bloqueia se você decidir assim.
4. **Local e escala** — dentro da área e dos horários que você aceita.
5. **Nenhum desqualificador absoluto** — a lista curta que você define (por exemplo: habilitação que você não tem, "estar cursando" quando você não está).

Nota de 0 a 100 pode existir como prioridade interna de leitura. Ela nunca passa por cima de portão: vaga nota 95 que exige credencial que você não tem está fora, e o registro diz por quê.

## Modo de aprovação — você continua no controle

- **Primeira rodada supervisionada.** O agente mostra cada decisão — candidatar, reprovar, segurar — com motivos, antes de enviar qualquer coisa em seu nome.
- **Depois, automação dentro dos portões.** Aprovado o método nos seus dados reais, candidatura que passa em todos os portões sai automaticamente; qualquer ambiguidade continua parando e perguntando.
- **Dado desconhecido é pergunta, nunca chute.** Pergunta subjetiva, teste, pretensão não definida e campo sensível viram pergunta exata para você. A candidatura só conclui após a sua resposta.
- **Gasto, mensagem para recrutador e teste são sempre seus.** Vaga atrás de paywall fica registrada como bloqueada — sem pagamento e sem fingir envio.
- **Fonte bloqueada para só aquela fonte.** Login expirado, verificação em duas etapas ou limite de taxa estaciona aquela fonte na rodada, sem tentativa repetida em loop, e as outras seguem.

## Fontes — a skill indica as plataformas, você só escolhe

Você não precisa saber quais plataformas de vagas existem. A skill carrega um **catálogo de fontes** e apresenta o recorte relevante na entrevista de adaptação; você só marca quais usar e em que ordem.

- **Brasil:** Indeed Brasil, LinkedIn, Gupy, Vagas.com, InfoJobs, Catho, Trabalha Brasil, Emprega Brasil/SINE, Glassdoor, Jooble, BNE, Empregos.com.br — mais os nichos: GeekHunter, Revelo, Programathor e Coodesh (tech), Trampos (criativo), 99jobs (startups/início de carreira), Remotar (remoto morando no Brasil).
- **Fora do Brasil:** LinkedIn e Indeed (globais, por país), Glassdoor, ZipRecruiter, Dice (tech nos EUA), Monster/CareerBuilder, StepStone (Europa), Reed (Reino Unido), Seek (Austrália/Nova Zelândia), Naukri (Índia), Wellfound (startups) e os portais remotos RemoteOK, We Work Remotely, Himalayas e Jobspresso.
- **Páginas de carreiras das empresas:** empresas-alvo que contratam por ATS — Greenhouse, Lever, Workday, Ashby, SmartRecruiters — cada empresa uma fonte, mais qualquer comunidade de talentos onde você já é cadastrado.

O catálogo completo na [SKILL.pt-BR.md](SKILL.pt-BR.md) diz o que cada plataforma é e para quem serve, sugere uma ordem sequencial (fontes diretas e contas existentes primeiro, grandes portais, portal de nicho, agregadores por último — agregador repete na maioria o que as fontes anteriores trouxeram) e traz os avisos que valem em toda plataforma: verificar conta e currículo cadastrado antes de candidatar, deduplicar cópia de agregador, a regra da plataforma manda e bloqueio para só aquela fonte.

## E a fonte que a maioria das ferramentas ignora

Portal de vagas é só metade do mercado. Se você é cadastrado na **comunidade de talentos** de uma empresa e recebe **alertas de vagas por e-mail**, essa empresa também é fonte: o alerta é só ponteiro, e a decisão sai da leitura completa do anúncio no site externo de carreiras dela, com os mesmos portões e a mesma deduplicação. A mesma vaga chegando por portal, alerta e página de carreiras é uma vaga só, com todas as origens anotadas — nunca três candidaturas.

Dois e-mails diferentes, sem confundir: **alerta** de comunidade de talentos anuncia vaga nova para todo mundo e entra na triagem; **e-mail de recrutador** trata da sua candidatura existente e entra no monitoramento de prazos, em cadência própria, para prazo de 24 horas de etapa não vencer entre uma triagem e outra. Alerta não se responde, e link de alerta só é seguido depois de conferir que o domínio do remetente é o oficial que você registrou — domínio divergente é registrado como suspeito e ignorado.

## Medição em operação real

Este método rodou em operação real antes de virar skill pública. Só o agregado é público — sem empresa, salário ou desfecho individual:

| Período | Checagens | Vagas avaliadas | Candidaturas enviadas | Respostas de recrutadores registradas |
|---|---:|---:|---:|---:|
| 04/12/2026 → 12/12/2026 | 33 | 194 | 4 | 2 (até 12/12/2026) |

Leitura honesta: das 194 vagas avaliadas naquela janela, 171 foram descartadas abaixo do corte de nota então vigente, 21 ficaram entre 70–79 e 2 com 80 ou mais (171 + 21 + 2 = 194). Desde então o método mudou para portões binários antes de qualquer nota, justamente porque nota sozinha faz vaga inelegível bem avaliada parecer candidatável. Número pequeno, janela curta, mercado de uma pessoa só — é evidência de que a operação roda e registra, não promessa de entrevista.

## Diferença para ferramentas de avaliação

| | Ferramentas de avaliação | Auto Apply Jobs Agent |
|---|---|---|
| Leitura da vaga | Costuma pontuar por título/resumo | Texto completo, requisito a requisito |
| Regra de decisão | Nota de aderência | Portões binários primeiro; nota é só prioridade |
| Duplicidade entre fontes | Problema seu | Deduplicado antes de contar |
| Quais plataformas usar | Você precisa conhecer e listar | A skill apresenta catálogo Brasil + exterior; você só marca |
| Alertas de comunidade de talentos | Raramente cobertos | Fonte de primeira classe, mesmos portões |
| Envio da candidatura | Você clica | O agente, quando todos os portões passam |
| Registro | Estado de painel | Linha por vaga, com motivo de reprovação |
| Dado ambíguo | Muitas vezes preenchido sozinho | Para e pergunta exatamente |

A última linha é a troca: automação total dentro de portões claros, parada dura fora deles.

## O que tem neste repositório

README e SKILL têm versão completa em português; os documentos de apoio abaixo estão em inglês (o método é o mesmo, e o prompt e a configuração são bilíngues).

- [`SKILL.pt-BR.md`](SKILL.pt-BR.md) — a skill completa e autossuficiente em português. [`SKILL.md`](SKILL.md) — English version.
- [`PROMPT.md`](PROMPT.md) — prompts iniciais para colar, em português e inglês.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — cada variável comentada, com placeholders.
- [`docs/WORKFLOW.md`](docs/WORKFLOW.md) — uma checagem, do início ao aviso, na ordem.
- [`templates/ledger.md`](templates/ledger.md) — formato do registro, com exemplo fictício preenchido.
- [`templates/interview-prep.md`](templates/interview-prep.md) — modelo honesto de preparação para entrevista.
- [`checklists/done-when.md`](checklists/done-when.md) — quando uma checagem está pronta de verdade.
- [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md) — como medir cobertura e resultado sem inventar número.
- [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md) — cada limite com caso concreto e mitigação.
- [`docs/PRIVACY.md`](docs/PRIVACY.md) — o que nunca entra em registro público.
- [`docs/TESTS.md`](docs/TESTS.md) — testes de aceitação executáveis.
- [`scripts/`](scripts/) — avaliador de portões e deduplicador pequenos e testados (Python, sem dependências), para a regra de decisão ser código inspecionável, não só texto.

## Parte de uma biblioteca maior

O Auto Apply Jobs Agent é a porta de entrada em formato de produto do [projetos-muse](https://github.com/GabrielBranquinho/projetos-muse), biblioteca com 24 automações ativas de agentes (mais 1 pasta-ponte) documentadas como skills reproduzíveis. Este repositório é a de busca de emprego, embalada para ser encontrada e usada sozinha.

## Instalação assistida (opcional, paga)

Este material é gratuito e aberto: quem quiser pode instalar sozinho pelo prompt acima, sem pagar nada. A parte que costuma travar quem não mexe com isso todo dia não é a automação em si, é a montagem inicial: criar conta nos portais, confirmar e-mail, preparar o currículo para os sistemas de triagem e deixar a primeira varredura rodando. Para quem prefere não gastar horas nisso, o autor oferece a **instalação assistida presencial** em Santa Cruz, Campo Grande e na Zona Oeste do Rio de Janeiro, ou por **videochamada guiada** para quem está longe.

O que a instalação inclui, sempre no Muse da própria pessoa e na conta dela: currículo preparado e aprovado antes da primeira candidatura; cadastro guiado nos portais de vagas combinados; varredura inicial das vagas publicadas nos últimos 30 dias em todas as fontes; checagem automática de 6 em 6 horas depois disso, com leitura completa de cada anúncio e candidatura só nas vagas que passarem em todos os critérios combinados; avisos no WhatsApp da pessoa a cada checagem. Preço fechado de **R$ 200**, metade ao agendar e metade quando estiver rodando, como instalação de internet: o material é aberto, a montagem é o serviço.

O que não se promete: emprego, entrevista ou resposta de recrutador. Quem contrata é a empresa; o que se entrega é a automação instalada, configurada e funcionando, com registro conferível do que foi enviado em seu nome. Privacidade: suas senhas quem digita é só você, na sua conta; ninguém pede sua senha, seu CPF ou dado sensível, e nada seu entra em repositório público.

Para pedir a instalação, preencha o [formulário de pedido](https://docs.google.com/forms/d/e/1FAIpQLScbCjWa_DVqEIBafnHBY-TnWZ09UYUzYdCi786YPjpbmPSCHA/viewform) (nome, cidade e bairro, função que procura e seu WhatsApp para retorno) ou chame pelo [LinkedIn](https://www.linkedin.com/in/gabriel-angelo-branquinho/). Quem preferir fazer sozinho continua com o material completo e gratuito deste repositório, sem diferença de conteúdo.

## Licença

MIT — veja [`LICENSE`](LICENSE). Use, adapte, publique a sua versão.

---

<sub>Apoio opcional: se você ainda não tem o Muse e este método é útil para você, pode entrar em [muse.ai/join](https://muse.ai/join) e resgatar o código de convite `59FREV` nas Configurações em até 48 horas após criar a conta. Transparência: o autor também ganha tokens quando um código é resgatado, e eles financiam construir e testar mais automações como esta. Sem obrigação — a skill funciona com qualquer agente.</sub>
