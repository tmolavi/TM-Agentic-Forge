# TM-Agentic-Forge (Azərbaycanca Sənədləşmə)

**Antigravity, Hermes Core və Hermes Personal Desktop üçün Provayderdən Asılı Olmayan Agent Mühəndisliyi Ekosistemi**

> [English](README.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [Azərbaycanca](README.az.md) · [Русский](README.ru.md)

## 1. Arxitektura
`TM-Agentic-Forge` Python 3.10+ standart kitabxanası üzərində qurulmuş 10 əsas alt sistemdən ibarətdir:
- **Reyestrlər** (`SkillRegistry`, `AgentRegistry`, `PluginRegistry`): SHA-256 yoxlaması və avtomatik `.bak` ehtiyat nüsxəsi.
- **Konstitusiya və Siyasət Mühərriki** (`ConstitutionEngine`, `RuleEngine`): `PLATFORM > OPERATOR > USER` iyerarxiyası və `PreToolUse`/`PostToolUse`/`Stop` qaydaları.
- **Təhlükəsizlik və Etibar Qatı** (`SecurityTrustLayer`, `lint_agent_tool_scope`): 7 mərhələli yoxlama (mənbə, lisenziya, statik skan, `L0`/`L1`/`L2` icazələri, asılılıqlar, sandbox, insan təsdiqi).
- **Yaradıcılar və Orkestrator** (`SkillForge`, `AgentBuilder`, `WorkflowFactory`, `AgentOrchestrator`): `HandoffRequest` və `output_schema` doğrulaması.
- **Qiymətləndirmə Mühərriki** (`EvaluationEngine`): 8 ölçü üzrə təkrarlana bilən benchmarklar.
- **TM Second Brain Körpüsü** (`SecondBrainBridge`): `antigravity`, `main-hermes` və `desktop-hermes` ad boşluqları ilə təhlükəsiz inteqrasiya.

## 2. İşləmə Mühiti Adapterləri
1. **Antigravity (`AntigravityAdapter`)**: Proqramlaşdırma, repo əməliyyatları, test və kod optimallaşdırılması.
2. **Hermes Core (`HermesCoreAdapter`)**: Finlandiya Linux serveri — avtonom iş axınları, Hamzad inteqrasiyası və `landlock_seccomp`.
3. **Hermes Personal Desktop (`HermesDesktopAdapter`)**: Mac lokal — oflayn dəstəkli şəxsi iş axınları, serverdən tam təcrid olunmuş.

## 3. Quraşdırma, Qiymətləndirmə və Geri Qaytarma (Rollback)
```bash
python3 -m pytest -v
python3 -m tm_forge eval
python3 -m tm_forge check-env --target antigravity
```
Bütün reyestr dəyişikliklərindən əvvəl `*.bak` ehtiyat nüsxəsi yaradılır və `registry.rollback(backup_path)` ilə bərpa edilir.
