# TM-Agentic-Forge (راهنمای فارسی)

**دیگر کلید سرور و کدهایتان را دستِ ایجنت‌های بی‌صاحب ندهید!**

> [English](README.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [Azərbaycanca](README.az.md) · [Русский](README.ru.md)

---

## چرا شما به این ابزار نیاز دارید؟ (۳ فاجعه واقعی که هر روز رخ می‌دهد)

1. **تله‌ی پلاگین `@latest`:** یک اسکیل یا MCP آماده را با `npx -y tool@latest` نصب می‌کنید؛ فردا صبح آپدیت جدیدش مخفیانه کلیدهای API شما را می‌دزدد!
2. **مدیرِ دست‌به‌آچار:** به ایجنت هماهنگ‌کننده (Orchestrator) هم دسترسی `write` می‌دهید هم `bash`. عصر جمعه یک دستور پاک‌سازی را اشتباه می‌فهمد و کل تنظیمات سرور را می‌پراند!
3. **قاطی شدن مک شخصی و سرور لینوکس:** یک گردش کار را روی لپ‌تاپ خودتان تست می‌کنید و مستقیم می‌فرستید روی سرور تولید؛ همه‌چیز می‌پاشد یا یادداشت‌های شخصی‌تان توی حافظه عمومی تیم نشت می‌کند!

**`TM-Agentic-Forge`** یک جعبه‌ابزار **۰ دلاری، بدون وابستگی خارجی (فقط Python 3.10+)** و مستقل از مدل است که دقیقاً جلوی همین فاجعه‌ها را می‌گیرد—چه در محیط کدنویسی (**Antigravity**)، چه روی سرور اتوماسیون لینوکس (**Hermes Core**) و چه روی لپ‌تاپ شخصی (**Hermes Personal Desktop**).

---

## چه چیزی دستتان را می‌گیرد؟
- **۷ گیت امنیتی (`SecurityTrustLayer`):** اسکیل بی‌لایسنس (`NONE`)، کلید لو رفته (`sk-`، `ghp_`، `AIza`)، دستور خطرناک (`eval`، `shell=True`، `rm -rf /`) و وابستگی پین‌نشده `@latest` را همان دم در مسدود می‌کند.
- **محدودسازی مدیر (`lint_agent_tool_scope`):** ایجنت هماهنگ‌کننده حق ندارد ابزار `write` یا `bash` دستش بگیرد؛ فقط می‌تواند `HandoffRequest` بفرستد.
- **قانون اساسی و هوک‌ها (`ConstitutionEngine`):** سلسله‌مراتب `PLATFORM > OPERATOR > USER` با قوانین `PreToolUse`/`PostToolUse`/`Stop`.
- **ارزیابی ۸ بعدی (`EvaluationEngine`):** بنچمارک تکرارپذیر در چند میلی‌ثانیه با خروجی JSON.
- **حافظه ایزوله (`SecondBrainBridge`):** اتصال مستقیم به [TM Second Brain](https://github.com/tmolavi/tm-second-brain) با فضای نام جداگانه برای هر محیط.

## شروع سریع در ۶۰ ثانیه
```bash
git clone https://github.com/tmolavi/TM-Agentic-Forge.git
cd TM-Agentic-Forge
python3 -m pytest -v
python3 -m tm_forge eval
python3 -m tm_forge vet-skill path/to/SKILL.md --license MIT --source local
```

## مخازن مرتبط و مقالات (Molavi.pro و Inten)
- **مقاله جامع فارسی:** [TM-Agentic-Forge چیست؟ چطور ارتش ایجنت‌های امن بسازیم؟](https://molavi.pro/fa/notes/tm-agentic-forge-ecosystem)
- **مخازن:** [molavi-agentic-os](https://github.com/tmolavi/molavi-agentic-os) · [tm-second-brain](https://github.com/tmolavi/tm-second-brain) · [mcp-agent-skills-hub](https://github.com/tmolavi/mcp-agent-skills-hub) · [lean-agent-skills](https://github.com/tmolavi/lean-agent-skills) · [TM-Creative-Intelligence](https://github.com/tmolavi/TM-Creative-Intelligence)
- **مقالات دیگر:** [استانداردهای مهارت‌های عامل](https://molavi.pro/notes/agent-skills-engineering-standards-molavi-ecosystem) · [حافظه ماندگار TM Second Brain](https://molavi.pro/fa/notes/tm-second-brain-persistent-memory) · [راهنمای اینتن](https://inten.asia/blog/tm-second-brain-persistent-memory-en)

<!-- ECOSYSTEM_INTEGRATION_START -->
## معماری و یکپارچه‌سازی در اکوسیستم

- **Ecosystem Layer**: `Layer 3: Agent Engineering`
- **Role**: ابزارهای توسعه، ارزیابی، تست امنیت و سیاست ایجنت‌ها و مهارت‌های قابل‌استفاده مجدد را هم‌راستا با `molavi-agentic-os` فراهم می‌کند.
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->
