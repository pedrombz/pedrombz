<div align="center">

<!-- HERO BANNER -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img width="100%" alt="Pedro Davi Monteiro — Data Science, Data Engineering e Applied AI" src="./assets/hero-dark.svg" />
</picture>

<br /><br />

<!-- QUICK ACTIONS -->
<a href="mailto:pedrombz07@gmail.com">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/btn-email-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/btn-email-light.svg" />
    <img height="38" alt="Entrar em contato por e-mail" src="./assets/btn-email-dark.svg" />
  </picture>
</a>&nbsp;&nbsp;
<a href="#projetos-em-destaque">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/btn-projects-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/btn-projects-light.svg" />
    <img height="38" alt="Ver projetos em destaque" src="./assets/btn-projects-dark.svg" />
  </picture>
</a>&nbsp;&nbsp;
<a href="https://github.com/pedrombz?tab=repositories">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/btn-repos-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/btn-repos-light.svg" />
    <img height="38" alt="Ver repositórios públicos no GitHub" src="./assets/btn-repos-dark.svg" />
  </picture>
</a>

</div>

<br />

### Sobre mim

Graduando em **Ciência de Dados** em Fortaleza (CE), com foco na interseção entre **Engenharia de Dados, Analytics e IA Aplicada**. Minha trajetória prévia em suporte técnico e análise de dados moldou uma abordagem pragmática orientada a produção: contratos de dados claros, pipelines testáveis, automação resiliente e segurança desde o design.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pillar-data-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/pillar-data-light.svg" />
    <img width="272" alt="Engenharia de Dados e ETL" src="./assets/pillar-data-dark.svg" />
  </picture>&nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pillar-bi-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/pillar-bi-light.svg" />
    <img width="272" alt="BI e Ciência de Dados" src="./assets/pillar-bi-dark.svg" />
  </picture>&nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pillar-ai-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/pillar-ai-light.svg" />
    <img width="272" alt="IA Aplicada e Automação" src="./assets/pillar-ai-dark.svg" />
  </picture>
</p>

<br />

### Projetos em destaque

<p align="center">
  <a href="https://github.com/pedrombz/maestro">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/project-maestro-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/project-maestro-light.svg" />
      <img width="412" alt="Maestro — Orquestrador ETL em Python com painel Streamlit e agente Gemini" src="./assets/project-maestro-dark.svg" />
    </picture>
  </a>&nbsp;
  <a href="https://github.com/pedrombz/radar-vagas-dados">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/project-radar-vagas-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/project-radar-vagas-light.svg" />
      <img width="412" alt="RadarVagasDados — Bot autônomo no Telegram para monitoramento de vagas em Dados" src="./assets/project-radar-vagas-dark.svg" />
    </picture>
  </a>
  <br />
  <a href="https://github.com/pedrombz/analise-inscricoes-ifce">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/project-inscricoes-ifce-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/project-inscricoes-ifce-light.svg" />
      <img width="412" alt="Análise de Inscrições IFCE — Pipeline em Python com extração de PDF e conformidade LGPD" src="./assets/project-inscricoes-ifce-dark.svg" />
    </picture>
  </a>&nbsp;
  <a href="https://github.com/pedrombz/analise-vendas-power-bi">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/project-vendas-powerbi-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/project-vendas-powerbi-light.svg" />
      <img width="412" alt="Análise de Vendas — Fluxo end-to-end com Python, Pandas, Power BI e DAX" src="./assets/project-vendas-powerbi-dark.svg" />
    </picture>
  </a>
</p>

<details>
  <summary><strong>Detalhes arquiteturais, segurança &amp; laboratório privado</strong></summary>
  <br />

  - **[Maestro](https://github.com/pedrombz/maestro)** — Arquitetura em dois processos desacoplados (`engine.py` + painel Streamlit `app.py`) coordenados via **SQLite WAL**. Suporta 6 tipos de gatilho (`interval`, `cron`, `fixed`, `file/inbox`, `after`, `manual`), *hot-reload* em até 15 s, execução isolada em subprocessos, alertas Webhook/SMTP e um agente multiestágio via **Google Gemini** com revisão de baixa confiança.
  - **[RadarVagasDados](https://github.com/pedrombz/radar-vagas-dados)** — Coletores assíncronos (`httpx` + `asyncio.gather`) em APIs oficiais públicas (Greenhouse, Lever, Ashby, SmartRecruiters, Remotive, RemoteOK, Jobicy, GitHub BR e Adzuna), deduplicação por *fingerprint* SHA-256 em menos de 1 s, mini-CRM interativo no Telegram e auditoria de segurança (`hmac.compare_digest`, proteção SSRF, rate limiting e redação de segredos em `structlog`).
  - **[Análise de Inscrições — IFCE](https://github.com/pedrombz/analise-inscricoes-ifce)** — Extração de PDFs públicos com `PyMuPDF`, validação estrutural sem exposição de dados pessoais (**LGPD**), análise estatística reproduzível de 743 registros em 6 polos, gerador de PDF sintético para testes e neutralização de *CSV Formula Injection*.
  - **[Análise de Vendas — Python &amp; Power BI](https://github.com/pedrombz/analise-vendas-power-bi)** — ETL modular em Python/Pandas com validação de schema, cálculo de receita, lucro, margem e ticket médio, proteção contra *Excel Formula Injection* e dashboard executivo de 3 páginas com Power Query e DAX.
  - **Laboratório privado (em evolução):** estúdio multi-agente com **LangGraph + Nano Banana** para curadoria e revisão *Human-in-the-Loop* de conteúdo técnico no LinkedIn e radar dedicado de oportunidades em Jornalismo.

</details>

<br />

### Stack técnica

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-data-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/stack-data-light.svg" />
    <img width="412" alt="Engenharia de Dados e Bancos: Python, SQL, Pandas, Apache Airflow, SQLAlchemy, PostgreSQL, SQL Server, SQLite WAL" src="./assets/stack-data-dark.svg" />
  </picture>&nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-ai-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/stack-ai-light.svg" />
    <img width="412" alt="Ciência de Dados, IA e APIs: Google Gemini, LangGraph, NumPy, FastAPI, Streamlit, Pydantic v2, Jupyter, Kaggle" src="./assets/stack-ai-dark.svg" />
  </picture>
  <br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-bi-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/stack-bi-light.svg" />
    <img width="412" alt="Business Intelligence e Visualização: Power BI, DAX, Power Query, Matplotlib, DBeaver" src="./assets/stack-bi-dark.svg" />
  </picture>&nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-devops-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/stack-devops-light.svg" />
    <img width="412" alt="Qualidade, DevOps e Segurança: Git, GitHub Actions, Docker, Pytest, Ruff, Mypy, Dependabot, LGPD" src="./assets/stack-devops-dark.svg" />
  </picture>
</p>

<br />

<!-- ENGINEERING PRINCIPLES & FOOTER -->
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
    <img width="100%" alt="Princípios de engenharia: Código Testável, Contratos Claros, Segurança por Design e Observabilidade Real" src="./assets/footer-dark.svg" />
  </picture>
</div>
