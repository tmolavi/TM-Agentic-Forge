# TM-Agentic-Forge (مستندات فارسی)

**اکوسیستم مهندسی عامل مستقل از ارائه‌دهنده برای Antigravity، Hermes Core و Hermes Personal Desktop**

> [English](README.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [Azərbaycanca](README.az.md) · [Русский](README.ru.md)

## ۱. معماری سیستم
`TM-Agentic-Forge` بدون وابستگی خارجی (Pure Python 3.10+) طراحی شده و از ۱۰ زیرسیستم اصلی تشکیل می‌شود:
- **ثبت مهارت، عامل و افزونه** (`SkillRegistry`, `AgentRegistry`, `PluginRegistry`) با پشتیبان‌گیری خودکار و بازگشت (Rollback).
- **موتور قانون اساسی و سیاست‌گذاری** (`ConstitutionEngine`, `RuleEngine`): سلسله‌مراتب `PLATFORM > OPERATOR > USER` و قوانین `PreToolUse`/`PostToolUse`/`Stop`.
- **لایه امنیت و اعتماد** (`SecurityTrustLayer`, `lint_agent_tool_scope`): بررسی ۷ مرحله‌ای منبع، مجوز، اسکن ایستا، سطح دسترسی (`L0`/`L1`/`L2`)، وابستگی‌های پین‌شده، سندباکس و تایید انسانی.
- **سازنده مهارت و عامل و کارخانه گردش کار** (`SkillForge`, `AgentBuilder`, `WorkflowFactory`).
- **هماهنگ‌کننده عامل‌ها** (`AgentOrchestrator`) با الگوی `HandoffRequest` و اعتبارسنجی `output_schema`.
- **موتور ارزیابی** (`EvaluationEngine`) در ۸ بُعد با مجموعه داده‌های تکرارپذیر.
- **پل حافظه `tm-second-brain`** (`SecondBrainBridge`): اتصال غیرمخرب با فضای نام مجزا (`antigravity`, `main-hermes`, `desktop-hermes`).

## ۲. آداپتورهای اجرایی (جداسازی کامل میزبان‌ها)
1. **Antigravity (`AntigravityAdapter`)**: توسعه، عملیات مخزن، تست و بهینه‌سازی کد (محدودیت `AGENTS.md` زیر ۲۲ کیلوبایت).
2. **Hermes Core (`HermesCoreAdapter`)**: سرور لینوکس فنلاند — گردش کارهای خودکار، همزاد (Hamzad)، زمان‌بندی و سندباکس `landlock_seccomp`.
3. **Hermes Personal Desktop (`HermesDesktopAdapter`)**: مک محلی (Mac) — ابزارهای آفلاین و شخصی، کاملاً ایزوله از سرور تولید فنلاند.

## ۳. نصب و اجرا
```bash
git clone https://github.com/tmolavi/TM-Agentic-Forge.git
cd TM-Agentic-Forge
python3 -m pytest -v
python3 -m tm_forge eval
python3 -m tm_forge check-env --target hermes-core --host linux
```

## ۴. بازیابی و بازگشت (Recovery & Rollback)
پیش از هر تغییر در رجیستری‌ها فایل پشتیبان `*.bak` ساخته می‌شود و با `registry.rollback(backup_path)` قابل بازگردانی است.

## ۵. مشخصات API و CLI
دستورات CLI: `tm_forge eval`، `tm_forge check-env` و `tm_forge vet-skill`. قراردادهای اصلی در `tm_forge/contracts.py` تعریف شده‌اند.

## ۶. مخازن مرتبط اکوسیستم، مهارت‌ها و مقالات (Molavi.pro و Inten)
- **مخازن و ابزارهای مهارت:** [molavi-agentic-os](https://github.com/tmolavi/molavi-agentic-os) · [tm-second-brain](https://github.com/tmolavi/tm-second-brain) · [mcp-agent-skills-hub](https://github.com/tmolavi/mcp-agent-skills-hub) · [lean-agent-skills](https://github.com/tmolavi/lean-agent-skills) · [agent-project-discovery-skill](https://github.com/tmolavi/agent-project-discovery-skill) · [TM-Creative-Intelligence](https://github.com/tmolavi/TM-Creative-Intelligence) · [hamzad-ai-gateway-resources](https://github.com/tmolavi/hamzad-ai-gateway-resources)
- **مقالات Molavi.pro:** [استانداردهای مهندسی مهارت‌های عامل](https://molavi.pro/notes/agent-skills-engineering-standards-molavi-ecosystem) · [معماری چندعاملی Antigravity و Hermes](https://molavi.pro/notes/multi-agent-creative-architecture-antigravity-hermes) · [حافظه ماندگار TM Second Brain](https://molavi.pro/notes/tm-second-brain-persistent-memory) · [کوریتر مخزن مهارت‌های MCP](https://molavi.pro/notes/mcp-agent-skills-hub-curation) · [مهارت‌های سبک و بهینه](https://molavi.pro/notes/lean-agent-skills-context-efficiency)
- **اینتن (Inten):** [راهنمای معماری حافظه در فروش و مهندسی هوش مصنوعی](https://inten.asia/blog/tm-second-brain-persistent-memory-en) · [آژانس دیجیتال مارکتینگ اینتن](https://inten.asia/en)
