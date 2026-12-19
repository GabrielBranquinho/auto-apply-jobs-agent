# Starter prompts — copy, paste, adapt

These prompts install the Auto Apply Jobs Agent into any AI agent that can read a file or a URL. Replace the bracketed parts with your values; leave unknown fields out — the interview asks for them. You do not need to list job platforms: the skill presents its catalog (Brazil and international) and you only mark which ones to use. The skill itself is [SKILL.md](SKILL.md) / [SKILL.pt-BR.md](SKILL.pt-BR.md); this file is only the door.

## English — first run (supervised)

```text
Read https://raw.githubusercontent.com/GabrielBranquinho/auto-apply-jobs-agent/main/SKILL.md
in full and apply it to my job search.

Start with the adaptation interview, one question at a time, and confirm my
configuration sheet before searching anything. For sources, present me the
platform catalog for my country and field and let me mark which ones to
use and in which order — do not ask me to name platforms from zero.
Do not invent any fact about me; whatever is missing, ask exactly.

First run is supervised: process my sources one at a time, read every
posting in full, deduplicate across sources, apply my binary gates, and show
me the full decision list — apply, reject with reason, hold as to-verify,
blocked — before submitting anything in my name.
```

## English — regular check (after you approved the method)

```text
Run one auto-apply check now, following SKILL.md exactly: sources in my
configured order, one at a time; full-text reading before any decision;
deduplication before counting; binary gates before score; applications only
when every gate passes and every form field is known factual data. Anything
unknown, subjective, sensitive or paid stops and becomes an exact question
to me. Report per source, with totals that reconcile, and update my ledger.
```

## Português — primeira rodada (supervisionada)

```text
Leia https://raw.githubusercontent.com/GabrielBranquinho/auto-apply-jobs-agent/main/SKILL.pt-BR.md
por completo e aplique na minha busca de emprego.

Comece pela entrevista de adaptação, uma pergunta de cada vez, e confirme
minha ficha de configuração antes de buscar qualquer vaga. Nas fontes,
me apresente o catálogo de plataformas do meu país e da minha área e deixe
eu marcar quais usar e em que ordem — não me peça para citar plataformas
do zero. Não invente
nenhum dado meu; o que faltar, pergunte exatamente.

A primeira rodada é supervisionada: processe minhas fontes uma por vez,
leia cada anúncio por completo, deduplique entre fontes, aplique meus
portões binários e me mostre a lista completa de decisões — candidatar,
reprovar com motivo, segurar como a verificar, bloqueada — antes de enviar
qualquer coisa em meu nome.
```

## Português — checagem regular (depois de aprovar o método)

```text
Rode uma checagem de candidatura automática agora, seguindo a SKILL.pt-BR.md à risca:
fontes na ordem configurada, uma por vez; leitura completa antes de qualquer
decisão; deduplicação antes de contar; portões binários antes de nota;
candidatura só quando todos os portões passam e todo campo do formulário é
dado factual conhecido. Qualquer coisa desconhecida, subjetiva, sensível ou
paga para e vira pergunta exata para mim. Avise separado por fonte, com
totais que reconciliam, e atualize meu registro.
```

## What a good first answer looks like

The agent should ask interview question 1 (accepted and refused roles) — not start searching, not ask you to name job platforms from zero (when sources come up, it presents the catalog and you mark), not summarize the skill back to you, and not ask for a password. If it asks for credentials in chat, stop: credentials go through your environment's vault or are typed by you on the site itself. If it proposes applying before the supervised decision list, it skipped the approval gate: point it back to the skill.
