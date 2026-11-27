# TM-Agentic-Forge (Türkçe Dokümantasyon)

**Antigravity, Hermes Core ve Hermes Personal Desktop için Sağlayıcıdan Bağımsız Ajan Mühendisliği Ekosistemi**

> [English](README.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [Azərbaycanca](README.az.md) · [Русский](README.ru.md)

## 1. Mimari
`TM-Agentic-Forge`, sıfır harici bağımlılıkla (Python 3.10+ stdlib) geliştirilmiş 10 temel alt sistemden oluşur:
- **Kayıt Defterleri** (`SkillRegistry`, `AgentRegistry`, `PluginRegistry`): SHA-256 doğrulama ve otomatik `.bak` yedekleme.
- **Anayasa ve Politika Motoru** (`ConstitutionEngine`, `RuleEngine`): `PLATFORM > OPERATOR > USER` hiyerarşisi ve `PreToolUse`/`PostToolUse`/`Stop` kuralları.
- **Güvenlik ve Güven Katmanı** (`SecurityTrustLayer`, `lint_agent_tool_scope`): 7 aşamalı doğrulama (kaynak, lisans, statik tarama, `L0`/`L1`/`L2` izin analizi, bağımlılık kontrolü, sandbox, insan onayı).
- **Üreticiler ve Orkestratör** (`SkillForge`, `AgentBuilder`, `WorkflowFactory`, `AgentOrchestrator`): `HandoffRequest` ve `output_schema` doğrulaması.
- **Değerlendirme Motoru** (`EvaluationEngine`): 8 boyutta tekrarlanabilir test setleri.
- **TM Second Brain Köprüsü** (`SecondBrainBridge`): Mevcut hafıza altyapısını kopyalamadan izole ad alanları (`antigravity`, `main-hermes`, `desktop-hermes`) üzerinden bağlanır.

## 2. Çalışma Zamanı Adaptörleri
1. **Antigravity (`AntigravityAdapter`)**: Kod geliştirme, repo operasyonları, test ve optimizasyon.
2. **Hermes Core (`HermesCoreAdapter`)**: Finlandiya Linux sunucusu — otonom iş akışları, Hamzad entegrasyonu, zamanlanmış görevler ve `landlock_seccomp`.
3. **Hermes Personal Desktop (`HermesDesktopAdapter`)**: Mac yerel — çevrimdışı destekli kişisel iş akışları, üretim sunucusundan tamamen izole.

## 3. Kurulum, Değerlendirme ve Geri Alma (Rollback)
```bash
python3 -m pytest -v
python3 -m tm_forge eval
python3 -m tm_forge check-env --target hermes-desktop --host macos
```
Her kayıt güncellemesinden önce `*.bak` yedeği alınır; `registry.rollback(backup_path)` ile güvenli geri dönüş sağlanır.

## 4. API ve CLI
`tm_forge eval`, `tm_forge check-env`, `tm_forge vet-skill` komutları ve `tm_forge/contracts.py` protokolleri.

## 5. İlgili TM Ekosistem Depoları, Yetenekler ve Makaleler (Molavi.pro & Inten)
- **Ekosistem Depoları:** [molavi-agentic-os](https://github.com/tmolavi/molavi-agentic-os) · [tm-second-brain](https://github.com/tmolavi/tm-second-brain) · [mcp-agent-skills-hub](https://github.com/tmolavi/mcp-agent-skills-hub) · [lean-agent-skills](https://github.com/tmolavi/lean-agent-skills) · [agent-project-discovery-skill](https://github.com/tmolavi/agent-project-discovery-skill) · [TM-Creative-Intelligence](https://github.com/tmolavi/TM-Creative-Intelligence)
- **Molavi.pro:** [Agent Skills Engineering Standards](https://molavi.pro/notes/agent-skills-engineering-standards-molavi-ecosystem) · [Antigravity & Hermes Architecture](https://molavi.pro/notes/multi-agent-creative-architecture-antigravity-hermes) · [TM Second Brain Guide](https://molavi.pro/notes/tm-second-brain-persistent-memory)
- **Inten:** [TM Second Brain Sales & Engineering Guide](https://inten.asia/blog/tm-second-brain-persistent-memory-en) · [Inten Digital Marketing](https://inten.asia/en)
