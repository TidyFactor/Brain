<div align="center">

# 🧠 محرك تايدي فاكتور برين (`@tidyfactor/brain`)

**نظام التشغيل الإدراكي، تصنيف الذاكرة الرباعي ومحرك التبديل الذكي بين المشاريع v3.0.1 لمحرك Antigravity IDE**

[![npm version](https://img.shields.io/npm/v/@tidyfactor/brain.svg?style=flat-square&color=6366F1)](https://www.npmjs.com/package/@tidyfactor/brain)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-A855F7.svg?style=flat-square)](LICENSE)
[![Architecture: TidyFactor](https://img.shields.io/badge/Architecture-TidyFactor--Skill-EC4899.svg?style=flat-square)](https://tidyfactor.com)
[![Engine: Antigravity IDE](https://img.shields.io/badge/Engine-Antigravity--IDE-blue.svg?style=flat-square)](https://antigravity.google)
[![Protocol: MCP v2024-11-05](https://img.shields.io/badge/MCP-2024--11--05-00e599.svg?style=flat-square)](https://modelcontextprotocol.io)
[![Security: Tier 1](https://img.shields.io/badge/Trust-Card%20%26%20Benchmark-10b981.svg?style=flat-square)](BENCHMARK.md)

[ English ](README.md) • [ العربية ](README.ar.md) • [ فارسی ](README.fa.md) • [ Español ](README.es.md) • [ Português ](README.pt.md) • [ 简体中文 ](README.zh.md) • [ Deutsch ](README.de.md) • [ Français ](README.fr.md)

</div>

---

> ### ⚡ بيان المبادئ: الذاكرة السيادية وانعدام تشتت السياق
> تعاني مساعدات البرمجة التقليدية من طرفين متناقضين: إما **حشو ملايين الرموز (Tokens) وسجلات الشات الضخمة في كل موجه** مما يؤدي للهلوسة وتكاليف باهظة، أو **العمل في جزر منعزلة** وتناسي القرارات المعمارية التي تم اتخاذها في المستودعات الشقيقة.  
> يقدم **TidyFactor Brain** حلاً جذرياً بوصفه **نظام تشغيل إدراكي** يفصل الذاكرة طويلة المدى على القرص عن نافذة السياق العامل الفوري، مدعوماً بـ **تصنيف الذاكرة الرباعي**، ومحرك **التبديل الذكي بين مساحات العمل والمشاريع**، وخادم **Stdio MCP Server (JSON-RPC 2.0)** فائق السرعة مع استوديو مرئي متكامل.

---

## 🚀 التثبيت والبدء السريع

اختر طريقة التثبيت المناسبة لمشروعك:

### الخيار (أ): عبر TidyFactor CLI الرسمي (الموصى به)
التثبيت الفوري دون الحاجة لتثبيت الأداة عالمياً في بيئة عملك النشطة:
```bash
npx @tidyfactor/cli add brain
```
*أو في حال كانت الأداة مثبتة لديك عالمياً (`npm i -g @tidyfactor/cli`):*
```bash
tidyfactor add brain
```

### الخيار (ب): عبر معيار مهارات الوكلاء المفتوح (skills.sh)
التثبيت العالمي المتوافق مع كافة بيئات الوكلاء ومحررات الذكاء الاصطناعي (Antigravity, Cursor, Claude Code, Windsurf, Codex):
```bash
npx skills add tidyfactor/brain
```

### الخيار (ج): التثبيت المباشر الفردي عبر NPM
تشغيل مثبت المهارة المستقل مباشرة مع تجاوز الذاكرة المخبأة وضمان أحدث إصدار:
```bash
npx @tidyfactor/brain@latest
```

---

## 🏛️ هيكلية تصنيف الذاكرة الرباعية (4-Tier Memory Taxonomy)

```text
~/.gemini/knowledge/
├── global/                     # المستوى 1: المعايير الهندسية الشاملة (SemVer، الأمان، قواعد الحوكمة)
├── tech/                       # المستوى 2: المعارف التقنية وقوالب الأطر البرمجية (PHP, Next.js, SQLite WAL)
└── projects/                   # المستوى 3: ذاكرة المشاريع والعملاء السيادية المعزولة
    ├── alwkala/                # وكالة الوكالة: كوبي رايتنج عربي، تحويلات مبيعات، هوية العملاء
    ├── skills-lab/             # مهارات المجتمع المفتوحة (12 مهارة رسمية)
    ├── skills-pro-pack/        # الحزم الاحترافية وDevOps وأتمتة الخوادم
    ├── cli/                    # محرك سطر الأوامر التوزيعي المظلي
    ├── baas/                   # قواعد الذاكرة المستقلة SQLite والفيكتورات المحسوبة مسبقاً
    └── website/                # الموقع الرسمي v3 ومنصة التوثيق
```

---

## 🛠️ أدوات خادم MCP التسعة (9 Production Tools)

| أداة خادم MCP | الوظيفة وقدرات التشغيل | المعاملات المدخلة | المخرجات ونوع الاستجابة |
| :--- | :--- | :--- | :--- |
| **`switch_project_context`** | التبديل الذكي بين المشاريع، وضبط الجدار الناري، وتحميل التقنيات وقواعد الحوكمة فورياً. | `project_id`, `workspace_path` | تقرير توجيه وسياق شامل |
| **`doctor`** | تشخيص شامل لصحة قاعدة الذاكرة SQLite، تصنيف KIs الرباعي، ومصفوفة المهارات. | *بدون معاملات* | تقرير تشخيصي بصيغة Markdown |
| **`search_knowledge_base`** | بحث هجين فوري مفلتر حسب المستوى الرباعي أو معرف المشروع مع فحص الحظر السلبي. | `query`, `scope`, `project_id`, `domain`, `top_k` | عناصر المعرفة المطابقة بدقة |
| **`get_skill_manifest`** | استرجاع بيان ومسار وقواعد أي مهارة مجتمعية أو احترافية من منظومة TidyFactor. | `skill_id` | بيان المهارة الشامل |
| **`generate_audio_overview`** | توليد سيناريو حوار صوتي ثنائي (Alex & Sam) بنمط NotebookLM لمراجعة الأنظمة. | `topic`, `style` | سيناريو حواري متكامل |
| **`extract_knowledge_item`** | استخراج وحفظ عناصر معرفة (KIs) مؤتمتة في مسارات التخزين الرباعية. | `id`, `title`, `scope`, `project_id`, `domain`, `negative_constraint` | تأكيد الاستخراج والمسار |
| **`recall_transcripts`** | التحري الجنائي في المحادثات التاريخية واسترجاع القرارات المعمارية السابقة. | `query`, `days`, `limit` | مقتطفات القرارات المصنفة |
| **`audit_storage_hygiene`** | فحص استهلاك القرص وحساب المساحة القابلة للاسترداد مع نمط المعاينة الآمن. | `days`, `dry_run`, `prune` | تقرير مساحة التخزين |
| **`check_contextual_firewall`** | كشف ومنع تلوث السياق بين وضع التطوير `[Dev Mode]` ووضع التسويق `[Marketing Mode]`. | `text`, `active_mode` | شهادة مطابقة الجدار الناري |

---

## 🖥️ الاستوديو المرئي للتحكم ولوحة المراقبة (`dashboard/`)

تحتوي الحزمة على استوديو مرئي متكامل يعمل بدون أي أدوات بناء إضافية عبر `dashboard/index.html`:
- **⚡ شريط التبديل السريع للمشاريع**: أزرار علوية فورية للانتقال السلس بين الـ 6 مشاريع.
- **🔄 قسم مخصص للتبديل بين المشاريع**: بطاقات المشاريع، مساراتها، والتقنيات النشطة.
- **📚 فلتر تصنيف الذاكرة الرباعي**: تصفح مرئي لمستويات `Global`، `Tech`، `Projects`.
- **🎮 مشغل اختبارات JSON-RPC 2.0**: لوحة تفاعلية لتشغيل الأدوات وتوليد المخططات الفورية.
- **📜 مفتش التحري الجنائي في المحادثات**: محرك بحث فوري في أرشيف جلسات البرمجة التاريخية.
- **🧹 رادار نظافة التخزين**: عداد حي للمساحة القابلة للتنظيف مع أزرار التحكم الآمن.
- **🛡️ بيئة اختبار الجدار الناري**: فحص النصوص وكشف الكلمات التسويقية في سياق الكود أو تسريب الكود للتسويق.

---

## 🧪 حزمة الاختبارات المؤتمتة (31 سيناريو اختبار)

```bash
# تشغيل حزمة الاختبارات الشاملة
python scripts/test_mcp_scenarios.py
```

---

## 📜 الترخيص
Apache-2.0 © [TidyFactor](https://tidyfactor.com).
