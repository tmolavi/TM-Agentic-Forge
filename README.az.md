# TM-Agentic-Forge (Azərbaycanca Bələdçi)

**Yoxlanmamış Süni İntellekt Agentlərinə İstehsalat Serverinizin Açarlarını Verməyin.**

> [English](README.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [Azərbaycanca](README.az.md) · [Русский](README.ru.md)

## Niyə Buna Ehtiyacınız Var? (3 Real Fəlakət Ssenarisi)
1. **Zəhərli `@latest` Plugin Tələsi:** `npx -y tool@latest` ilə quraşdırılmış bir MCP eklentisi gecə yenilənib API açarlarınızı sızdıra bilər.
2. **Həddini Aşan Koordinator Agent:** Orkestratora `write` və `bash` icazəsi versəniz, bir səhv əmrlə canlı faylları silə bilər.
3. **Şəxsi Mac və Linux Server Toqquşması:** Şəxsi noutbukda sınaqdan keçirilmiş axın Linux serverdə çökə və ya şəxsi qeydləri sızdıra bilər.

**`TM-Agentic-Forge`** saf Python 3.10+ (`$0.00`) üzərində **7 mərhələli təhlükəsizlik**, **koordinator məhdudiyyəti**, **8 istiqamətli qiymətləndirmə** və **3 təcrid olunmuş adapter** (**Antigravity**, **Hermes Core Linux**, **Hermes Personal Desktop macOS**) təqdim edir.

## 60 Saniyəyə Başlayın
```bash
git clone https://github.com/tmolavi/TM-Agentic-Forge.git && cd TM-Agentic-Forge
python3 -m pytest -v
python3 -m tm_forge eval
```

## Əlaqəli Repolar və Məqalələr
- **Azərbaycanca Məqalə:** [TM-Agentic-Forge Nədir?](https://molavi.pro/az/notes/tm-agentic-forge-ecosystem)
- **Ekosistem:** [molavi-agentic-os](https://github.com/tmolavi/molavi-agentic-os) · [tm-second-brain](https://github.com/tmolavi/tm-second-brain) · [mcp-agent-skills-hub](https://github.com/tmolavi/mcp-agent-skills-hub) · [Inten](https://inten.asia/en)

<!-- ECOSYSTEM_INTEGRATION_START -->
## Memarlıq və Ekosistem İnteqrasiyası

- **Ecosystem Layer**: `Layer 3: Agent Engineering`
- **Role**: `molavi-agentic-os` ilə uyğun agent inkişafı, qiymətləndirmə, siyasət/təhlükəsizlik testləri və təkrar istifadə olunan bacarıq alətləri təqdim edir.
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->
