[English](README.md) · **Português (Brasil)**

# Raoni Barbalho

**Engenheiro de IA aplicada · Arquiteto de soluções · Fundador da [HyperBoosters](https://hyperboosters.com/)**

Desenvolvo agentes de IA para o dia a dia das empresas. Uma pergunta orienta meu trabalho — como saber se o agente realmente concluiu a tarefa?

[Sobre mim](#sobre-mim) · [Projetos](#projetos) · [Ciclo de engenharia](#ciclo-de-engenharia) · [Guia](#guia-open-source) · [Stack](#stack) · [LinkedIn](https://www.linkedin.com/in/raoni-barbalho-9064b0a4/)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/profile-v2/hero.webp">
  <img src="assets/profile-v2/hero.gif" width="100%" alt="Laboratório de engenharia de Raoni com um núcleo de IA animado.">
</picture>

## Sobre mim

<img align="right" width="188" src="assets/inside-my-engineering.webp" alt="Raoni Barbalho · Inside My Engineering">

Moro em Montes Claros, MG. Sou formado em Engenharia Civil e comecei a trabalhar com TI em 2010. Tenho **mais de 16 anos em TI**, com experiência em infraestrutura, gestão de serviços e automação, incluindo **mais de 7 anos em ambientes regulados** na saúde e na indústria farmacêutica.

A validação de sistemas computadorizados me ensinou a definir quais evidências preciso reunir antes de colocar uma mudança em produção. Hoje aplico esse cuidado aos agentes, desde a escolha das ferramentas que podem usar até a conferência do que entregam.

<br clear="right">

## Projetos

- **[HyperBoosters](https://hyperboosters.com/) · Ravi** — Estou criando um assistente que consulta informações da empresa e coordena agentes especializados para atender clientes.
- **[AnotaMeu](https://anotameu.com/)** — Sistema para restaurantes acompanharem pedidos do atendimento à cozinha.
- **Content Factory** — Meu laboratório de produção de vídeos, do roteiro e da geração de voz à renderização e ao controle de qualidade.

## Ciclo de engenharia

| Etapa | O que verifico |
| --- | --- |
| 01 · **Definir** | Quais entregas comprovam que a tarefa foi concluída? |
| 02 · **Planejar** | Quais etapas dependem de outras ou exigem aprovação humana? |
| 03 · **Executar** | Quais ferramentas, permissões e limites de custo a tarefa exige? |
| 04 · **Verificar** | Os testes e as verificações independentes confirmam o resultado? |
| 05 · **Publicar** | Quem aprova a mudança e como podemos revertê-la? |
| 06 · **Monitorar** | Quais falhas em produção precisam virar testes de regressão? |

### Content Factory · 18/20 → 20/20

Pedi 20 clipes e recebi 18 arquivos utilizáveis. Comparei a pasta de saída com a lista de nomes esperados, preservei os 18 clipes válidos e gerei de novo apenas os dois que faltavam. Na segunda conferência, encontrei os 20.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/recovery-light-mobile.svg">
  <source media="(max-width: 600px)" srcset="assets/recovery-dark-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/recovery-light.svg">
  <img src="assets/recovery-dark.svg" width="100%" alt="18 clipes na primeira execução e mais dois na recuperação.">
</picture>

Essa verificação confirmou que **todos os arquivos estavam presentes**. A qualidade visual ainda precisava de uma revisão separada.

## Guia open source

*Em desenvolvimento* · Anotações dos meus experimentos com agentes.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still.webp">
  <img src="assets/duo.webp" width="100%" alt="Raoni acena enquanto Ravi digita em um teclado holográfico.">
</picture>

[Skills](#skills) · [Ferramentas open source](#ferramentas-open-source) · [Práticas testadas](#práticas-testadas)

### Skills

**Conferir um lote** · Entregue ao agente uma lista de nomes esperados e a pasta de saída. Peça que identifique arquivos ausentes ou vazios antes de gerar qualquer outro conteúdo.

```python
from pathlib import Path

folder = Path("clips")
expected = [folder / f"clip-{i:02}.mp4" for i in range(1, 21)]
retry = [p.name for p in expected if not p.is_file() or p.stat().st_size == 0]
print(retry)
```

### Ferramentas open source

O [HyperAgents](https://github.com/raonibarbalhox/agents-mcp) conecta clientes MCP a agentes especializados via OpenClaw. Para lotes de vídeo, o [ffprobe](https://ffmpeg.org/ffprobe.html) permite conferir duração e metadados das faixas antes da revisão visual.

### Práticas testadas

Preserve os arquivos válidos, refaça apenas os itens ausentes e repita a **verificação original no lote inteiro**. Se atingir o limite de tentativas, encaminhe a lista de pendências para revisão humana.

## Stack

| Área | Tecnologias |
| --- | --- |
| IA | MCP · OpenClaw · LangGraph · RAG · OpenRouter · Ollama |
| Software | Python · TypeScript · Next.js · React · Node.js |
| Dados | PostgreSQL · Supabase · Qdrant |
| Automação | Docker · GitHub Actions · n8n · Linux · WSL2 |
| Qualidade | Playwright · Vitest · Avaliação de LLMs · GxP · CSV/CSA · ITSM |
| Mídia | Remotion · Blender · FFmpeg |

## Contato

Estou aberto a oportunidades e parcerias em **IA aplicada, arquitetura de soluções e automação em ambientes regulados**.

[LinkedIn](https://www.linkedin.com/in/raoni-barbalho-9064b0a4/) · [HyperBoosters](https://hyperboosters.com/) · [Instagram](https://www.instagram.com/hyperboostersbr/) · [Repositórios públicos](https://github.com/raonibarbalhox?tab=repositories)
