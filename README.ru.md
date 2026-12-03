# TM-Agentic-Forge (Руководство на русском языке)

**Хватит отдавать ключи от продакшн-сервера непроверенным ИИ-агентам.**

> [English](README.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [Azərbaycanca](README.az.md) · [Русский](README.ru.md)

## Зачем вам это нужно? (3 реальных сценария катастрофы)
1. **Ловушка `@latest`-плагина:** Вы ставите MCP-инструмент через `npx -y tool@latest`, а ночное обновление крадёт ваши API-ключи.
2. **Агент-менеджер с лишними правами:** Вы даёте оркестратору `write` и `bash` — и в пятницу вечером он случайно удаляет рабочие конфиги.
3. **Столкновение личного Mac и Linux-сервера:** Локальный сценарий попадает на прод и смешивает личные заметки с общей базой знаний.

**`TM-Agentic-Forge`** — это инструментарий на чистом Python 3.10+ (`$0.00`, без внешних зависимостей) с **7-этапной проверкой безопасности**, **ограничением прав оркестратора (`lint_agent_tool_scope`)**, **оценкой по 8 критериям** и **3 изолированными адаптерами** (**Antigravity**, **Hermes Core Linux**, **Hermes Personal Desktop macOS**).

## Быстрый старт за 60 секунд
```bash
git clone https://github.com/tmolavi/TM-Agentic-Forge.git && cd TM-Agentic-Forge
python3 -m pytest -v
python3 -m tm_forge eval
python3 -m tm_forge vet-skill path/to/SKILL.md --license MIT --source local
```

## Связанные репозитории и статьи
- **Экосистема:** [molavi-agentic-os](https://github.com/tmolavi/molavi-agentic-os) · [tm-second-brain](https://github.com/tmolavi/tm-second-brain) · [mcp-agent-skills-hub](https://github.com/tmolavi/mcp-agent-skills-hub)
- **Статьи:** [TM-Agentic-Forge Guide (EN)](https://molavi.pro/notes/tm-agentic-forge-ecosystem) · [TM Second Brain Guide](https://molavi.pro/notes/tm-second-brain-persistent-memory) · [Inten](https://inten.asia/en)

<!-- ECOSYSTEM_INTEGRATION_START -->
## Архитектура и интеграция в экосистему

- **Ecosystem Layer**: `Layer 3: Agent Engineering`
- **Role**: Обеспечивает разработку агентов, оценку, тестирование безопасности/политик и инструменты навыков, совместимые с `molavi-agentic-os`.
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->
