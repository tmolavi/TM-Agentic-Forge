# TM-Agentic-Forge (Документация на русском языке)

**Независимая от провайдера экосистема инженерии агентов для Antigravity, Hermes Core и Hermes Personal Desktop**

> [English](README.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [Azərbaycanca](README.az.md) · [Русский](README.ru.md)

## 1. Архитектура
`TM-Agentic-Forge` реализован на чистом Python 3.10+ (без внешних зависимостей) и включает 10 основных подсистем:
- **Реестры навыков, агентов и плагинов** (`SkillRegistry`, `AgentRegistry`, `PluginRegistry`) с контрольными суммами SHA-256 и автоматическим резервным копированием.
- **Конституция и движок политик** (`ConstitutionEngine`, `RuleEngine`): иерархия `PLATFORM > OPERATOR > USER` и правила `PreToolUse`/`PostToolUse`/`Stop`.
- **Слой безопасности и доверия** (`SecurityTrustLayer`, `lint_agent_tool_scope`): 7-этапная проверка (источник, лицензия, статический анализ, уровни `L0`/`L1`/`L2`, зависимости, песочница, подтверждение человеком).
- **Конструкторы и оркестратор** (`SkillForge`, `AgentBuilder`, `WorkflowFactory`, `AgentOrchestrator`) с делегированием `HandoffRequest` и проверкой `output_schema`.
- **Движок оценки** (`EvaluationEngine`): воспроизводимые бенчмарки по 8 критериям.
- **Интеграция с TM Second Brain** (`SecondBrainBridge`): строгое разделение пространств имён (`antigravity`, `main-hermes`, `desktop-hermes`).

## 2. Адаптеры среды выполнения
1. **Antigravity (`AntigravityAdapter`)**: разработка, операции с репозиторием, тестирование и оптимизация кода.
2. **Hermes Core (`HermesCoreAdapter`)**: сервер в Финляндии (Linux) — автономные рабочие процессы, интеграция с Hamzad, расписание и `landlock_seccomp`.
3. **Hermes Personal Desktop (`HermesDesktopAdapter`)**: локальный Mac — персональные и офлайн-инструменты, полная изоляция от продакшн-сервера.

## 3. Установка, тестирование и откат (Rollback)
```bash
python3 -m pytest -v
python3 -m tm_forge eval
python3 -m tm_forge check-env --target hermes-core --host linux
```
Перед каждым изменением реестра создаётся снимок `*.bak`; восстановление выполняется через `registry.rollback(backup_path)`.

## 4. Связанные репозитории, навыки и статьи (Molavi.pro и Inten)
- **Репозитории экосистемы:** [molavi-agentic-os](https://github.com/tmolavi/molavi-agentic-os) · [tm-second-brain](https://github.com/tmolavi/tm-second-brain) · [mcp-agent-skills-hub](https://github.com/tmolavi/mcp-agent-skills-hub) · [lean-agent-skills](https://github.com/tmolavi/lean-agent-skills) · [agent-project-discovery-skill](https://github.com/tmolavi/agent-project-discovery-skill) · [TM-Creative-Intelligence](https://github.com/tmolavi/TM-Creative-Intelligence)
- **Molavi.pro:** [Agent Skills Engineering Standards](https://molavi.pro/notes/agent-skills-engineering-standards-molavi-ecosystem) · [Antigravity & Hermes Architecture](https://molavi.pro/notes/multi-agent-creative-architecture-antigravity-hermes) · [TM Second Brain Guide](https://molavi.pro/notes/tm-second-brain-persistent-memory)
- **Inten:** [TM Second Brain Guide](https://inten.asia/blog/tm-second-brain-persistent-memory-en) · [Inten Digital Marketing](https://inten.asia/en)
