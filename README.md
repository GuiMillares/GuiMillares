<a href="https://techmc.com.br">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="cabecalho/escuro.svg">
    <img src="cabecalho/claro.svg" width="100%" alt="Guilherme Millares, CEO da Castro Tech, em Diadema (SP). Sites, apps e streaming de rádio para negócios locais.">
  </picture>
</a>

Oi, eu sou o Guilherme, CEO da [Castro Tech](https://techmc.com.br), uma empresa pequena de tecnologia em Diadema. A gente faz o site, o app e o streaming de rádio de negócios locais, e mantém tudo isso no ar num servidor nosso.

Sou formado em Ciência da Computação. Antes da empresa, trabalhei com suporte técnico e num provedor de internet, mexendo com Mikrotik, Zabbix e Active Directory. Hoje uso o próprio servidor das rádios para estudar segurança.

## Tocando agora no meu servidor

<!-- radio:inicio -->
| Rádio | Tocando | |
| --- | --- | --- |
| Rádio Modelo (de teste) | Avenida, de Lia Campos | [Ouvir](https://radio.techmc.com.br/public/radio_modelo) |
| [PlayMídia FM](https://playmidiafm.com.br) | Fala de Mim pra Ele, de Bruno & Marrone | [Ouvir](https://radio.techmc.com.br/public/playmidia_fm) |

Lido em 08/12/2026 às 14h35, horário de Brasília.
<!-- radio:fim -->

A tabela sai da API do AzuraCast em radio.techmc.com.br. Um GitHub Action lê de hora em hora e atualiza esta página com o [script](scripts/atualizar.py) deste repositório.

## Feito pela Castro Tech

| Projeto | O que é |
| --- | --- |
| [PlayMídia FM](https://playmidiafm.com.br) | Site e streaming da rádio, com a grade de programas rodando no servidor. O app Android está a caminho. |
| [Bunka Diadema](https://bunkadiadema.com.br) | Site com o calendário do salão e o player da rádio. |
| [IS Locações](https://islocacoes.com.br) | Site de locação de som e painel de LED para eventos, com blog. |
| [S2 Festas](https://s2festas.com.br) | Site com blog de artigos publicados automaticamente. |
| [Pilates Amanda Rodriguess](https://pilatesamandarodriguess.com.br) | Site do estúdio de pilates. |
| [Synchro](https://synchrotime.com.br) | Sistema de agendamento online. |

## Segurança

[lab-soc-crowdsec](https://github.com/GuiMillares/lab-soc-crowdsec) usa o servidor das rádios como laboratório de SOC. O CrowdSec e o fail2ban bloqueiam, o Alloy e o Loki guardam os logs, o Grafana mostra tudo num painel e os ataques reais viram relatório, mapeados no MITRE ATT&CK. Num Hyper-V em casa, repito os ataques com o Kali contra um Ubuntu para ver o que cada ferramenta pega.

<!-- lab:inicio -->
Relatório mais recente: [Tipos de ataque na VPS: 19/11 a 06/12/2026](https://github.com/GuiMillares/lab-soc-crowdsec/blob/HEAD/relatorios/tipos-de-ataque-2026-11-19-a-12-06.md)

> Os ataques reais da VPS, classificados nos mesmos nove tipos do lab de ataques simulados.
<!-- lab:fim -->

## Projetos pessoais

- [Lastro](https://meulastro.vercel.app): painel de finanças pessoais em React e Flask, com login em dois fatores, cotação da B3 e metas. O código está em [projects-python](https://github.com/GuiMillares/projects-python).
- [vimore](https://github.com/GuiMillares/vimore): site da consultoria de tecnologia que fundei com dois sócios.
- [Diagnóstico de cibersegurança](https://guimillares.github.io/roadmap/): 42 perguntas em 8 áreas que montam um roteiro de estudo de 24 semanas.

## Com o que eu trabalho

Nos sites, TypeScript, React, Astro e Firebase. No app, Kotlin, Jetpack Compose e Media3. No servidor, Ubuntu, Docker, Caddy e AzuraCast, com Zabbix, Grafana, Loki, Prometheus, CrowdSec e fail2ban. Nos scripts, Python.

## Contato

[techmc.com.br](https://techmc.com.br), [LinkedIn](https://www.linkedin.com/in/guilherme-millares) ou comercial@techmc.com.br.

<sub>O cabeçalho é um SVG gerado pelo [cabecalho.py](scripts/cabecalho.py), com o logo e a fonte dentro do arquivo. Ele troca de cor com o tema do GitHub, como o site da Castro Tech.</sub>
