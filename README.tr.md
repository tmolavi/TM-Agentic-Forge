# TM-Agentic-Forge (Türkçe Rehber)

**Güvenmediğiniz Yapay Zeka Ajanlarına Üretim Sunucunuzun Anahtarlarını Vermeyin.**

> [English](README.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [Azərbaycanca](README.az.md) · [Русский](README.ru.md)

## Neden İhtiyacınız Var? (3 Gerçek Felaket Senaryosu)
1. **Zehirli `@latest` Eklenti Tuzağı:** Topluluktan bir MCP aracını `npx -y tool@latest` ile kurarsınız; gece gelen sessiz bir güncelleme API anahtarlarınızı dışarı sızdırır.
2. **Yetkisi Taşmış Yönetici Ajan:** Orkestratör ajana hem `write` hem `bash` yetkisi verirsiniz; Cuma akşamı yanlış bir temizlik komutuyla canlı yapılandırmaları siler.
3. **Kişisel Mac ve Üretim Linux Çarpışması:** Dizüstü bilgisayarınızda çalışan akışı Linux sunucuya atarsınız ve özel notlarınız ekip belleğine karışır.

**`TM-Agentic-Forge`**, saf Python 3.10+ (`$0.00`, sıfır harici bağımlılık) ile **7 kapılı güvenlik denetimi**, **yönetici yetki sınırlandırması (`lint_agent_tool_scope`)**, **8 boyutlu değerlendirme motoru** ve **3 izole adaptör** (**Antigravity**, **Hermes Core Linux**, **Hermes Personal Desktop macOS**) sunar.

## 60 Saniyede Hızlı Başlangıç
```bash
git clone https://github.com/tmolavi/TM-Agentic-Forge.git && cd TM-Agentic-Forge
python3 -m pytest -v
python3 -m tm_forge eval
python3 -m tm_forge vet-skill path/to/SKILL.md --license MIT --source local
```

## İlgili Depolar ve Makaleler
- **Türkçe Rehber:** [TM-Agentic-Forge Nedir?](https://molavi.pro/tr/notes/tm-agentic-forge-ecosystem)
- **Ekosistem:** [molavi-agentic-os](https://github.com/tmolavi/molavi-agentic-os) · [tm-second-brain](https://github.com/tmolavi/tm-second-brain) · [mcp-agent-skills-hub](https://github.com/tmolavi/mcp-agent-skills-hub) · [Inten](https://inten.asia/en)

<!-- ECOSYSTEM_INTEGRATION_START -->
## Mimari ve Ekosistem Entegrasyonu

- **Ecosystem Layer**: `Layer 3: Agent Engineering`
- **Role**: Ajan geliştirme, değerlendirme, politika/güvenlik testleri ve `molavi-agentic-os` ile uyumlu yeniden kullanılabilir beceri araçları sağlar.
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->
