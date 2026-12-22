<!-- last-verified: 2026-09-01 -->
# 🧪 سيناريوهات اختبار وتوثيق خادم الـ MCP (Model Context Protocol Test Scenarios v2.2.0)

> **الدليل الإجرائي الشامل وحزمة سيناريوهات الاختبار المؤتمتة لضمان جودة وتوافق خادم `tidyfactor-brain` مع معايير MCP (v2024-11-05).**

---

## 🎯 الهيكل العام لمصفوفة الاختبار (31 سيناريو عبر 10 مسارات)

```mermaid
graph TD
    Suite[حزمة اختبارات MCP v2.2.0] --> Track1[1. مواءمة البروتوكول وتهيئة الاتصال]
    Suite --> Track2[2. اكتشاف الأدوات ومطابقة المخططات]
    Suite --> Track3[3. التنفيذ الوظيفي والتشخيص]
    Suite --> Track4[4. تصنيف الذاكرة والبحث الرباعي]
    Suite --> Track5[5. التبديل الذكي بين مساحات العمل والمشاريع]
    Suite --> Track6[6. استرجاع بيانات المهارات وتوليد الحوار الصوتي]
    Suite --> Track7[7. استخراج عناصر المعرفة وفحص القرص الجنائي]
    Suite --> Track8[8. فحص جدار الحماية وعزل المجالات]
    Suite --> Track9[9. بروتوكول الموارد Resources]
    Suite --> Track10[10. بروتوكول القوالب الإرشادية والحدود الأمنية]
```

---

## 📋 مصفوفة سيناريوهات الاختبار التفصيلية (31 سيناريو)

### المسار الأول: مصافحة البروتوكول ودورة الحياة (Protocol Lifecycle)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-01** | **تهيئة الاتصال (Initialize v2.2.0)** | `{"method": "initialize", "params": {"protocolVersion": "2024-11-05"}}` | إرجاع `protocolVersion: "2024-11-05"`، اسم الخادم `tidyfactor-brain` v2.2.0، وإعلان القدرات (`tools`, `resources`, `prompts`). | ✅ 100% |
| **SCENARIO-02** | **فحص النبض (Ping-Pong)** | `{"method": "ping"}` | إرجاع `{"result": {"status": "pong"}}`. | ✅ 100% |

---

### المسار الثاني: اكتشاف وتطابق مخططات الأدوات (Tool Discovery)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-03** | **اكتشاف قائمة الأدوات (Tools List)** | `{"method": "tools/list"}` | استرجاع الأدوات التسعة (`doctor`, `search_knowledge_base`, `get_skill_manifest`, `generate_audio_overview`, `extract_knowledge_item`, `recall_transcripts`, `audit_storage_hygiene`, `check_contextual_firewall`, `switch_project_context`) مع مخطط إدخال دقيق لكل أداة. | ✅ 100% |

---

### المسار الثالث: التنفيذ الوظيفي والتشخيص (Diagnostic & Tools)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-04** | **أداة الفحص التشخيصي (`doctor`)** | `{"method": "tools/call", "params": {"name": "doctor"}}` | تقرير متكامل بحالة الاتصال، تصنيف الذاكرة الرباعي، زمن الاستجابة (<2ms)، وقواعد البيانات المسجلة. | ✅ 100% |
| **SCENARIO-05** | **البحث المعرفي الإيجابي (`search_knowledge_base`)** | `{"method": "tools/call", "params": {"name": "search_knowledge_base", "arguments": {"query": "MCP"}}}` | العثور الفوري على عناصر المعرفة وعرض مقتطف المحتوى وقيد الحظر. | ✅ 100% |
| **SCENARIO-06** | **البحث المفلتر حسب المستوى الرباعي (`scope: global`)** | `{"method": "tools/call", "params": {"name": "search_knowledge_base", "arguments": {"query": "TidyFactor", "scope": "global"}}}` | استرجاع عناصر المعرفة المصنفة في المستوى العام فقط. | ✅ 100% |
| **SCENARIO-07** | **البحث المفلتر حسب المشروع (`project_id: alwkala`)** | `{"method": "tools/call", "params": {"name": "search_knowledge_base", "arguments": {"query": "Alwkala", "project_id": "alwkala"}}}` | قصر نتائج البحث على ذاكرة المشروع المعني دون تداخل. | ✅ 100% |
| **SCENARIO-08** | **البحث المعرفي الصفري (Miss Query Handling)** | `{"method": "tools/call", "params": {"name": "search_knowledge_base", "arguments": {"query": "NON_EXISTENT_XYZ"}}}` | التعامل الآمن دون أخطاء وإرجاع رسالة واضحة بعدم وجود نتائج. | ✅ 100% |

---

### المسار الرابع: التبديل الذكي بين مساحات العمل والمشاريع (Workspace Context Switcher)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-09** | **تبديل السياق لمشروع الوكالة (`alwkala`)** | `{"method": "tools/call", "params": {"name": "switch_project_context", "arguments": {"project_id": "alwkala"}}}` | تحميل مسار المشروع، تفعيل `[Marketing Mode]`، وتحميل محددات الكوبي رايتنج العربي. | ✅ 100% |
| **SCENARIO-10** | **تبديل السياق لمشروع المجتمع (`skills-lab`)** | `{"method": "tools/call", "params": {"name": "switch_project_context", "arguments": {"project_id": "skills-lab"}}}` | تحميل مسار المهارات، تفعيل `[Dev Mode]`، والتحقق من ملف `AGENTS.md`. | ✅ 100% |
| **SCENARIO-11** | **فحص مسار عمل مخصص (Custom Workspace Path)** | `{"method": "tools/call", "params": {"name": "switch_project_context", "arguments": {"workspace_path": "c:/wamp64/www/0TEST"}}}` | قراءة المسار المخصص، التعرف على ملفات الحوكمة، وإصدار تقرير سياق فوري. | ✅ 100% |

---

### المسار الخامس: استرجاع المهارات وتوليد الحوار الصوتي (Skills & Audio Synthesis)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-12** | **استرجاع بيان المهارة (`get_skill_manifest`)** | `{"method": "tools/call", "params": {"name": "get_skill_manifest", "arguments": {"skill_id": "tidyfactor-brain"}}}` | استخراج التوصيف الكامل والأقسام الفرعية ومسار المهارة من `Skills-LAB`. | ✅ 100% |
| **SCENARIO-13** | **فحص حدود المهارات غير الموجودة** | `{"method": "tools/call", "params": {"name": "get_skill_manifest", "arguments": {"skill_id": "fake-skill"}}}` | إرجاع رسالة خطأ إجرائية لطيفة تفيد بعدم وجود المهارة دون انهيار. | ✅ 100% |
| **SCENARIO-14** | **توليد الحوار الصوتي (`generate_audio_overview`)** | `{"method": "tools/call", "params": {"name": "generate_audio_overview", "arguments": {"topic": "4-Tier Memory", "style": "conversational"}}}` | توليد حوار تفاعلي بنمط NotebookLM يلخص الموضوع المطلوب. | ✅ 100% |
| **SCENARIO-15** | **توليد الحوار الصوتي التقني المتعمق** | `{"method": "tools/call", "params": {"name": "generate_audio_overview", "arguments": {"topic": "Firewall", "style": "technical"}}}` | توليد حوار معماري هندسي دقيق. | ✅ 100% |

---

### المسار السادس: استخراج وحفظ عناصر المعرفة والنظافة (Memory & Storage)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-16** | **استخراج وحفظ عنصر معرفة في المسار الرباعي** | `{"method": "tools/call", "params": {"name": "extract_knowledge_item", "arguments": {"id": "KI-Test", "title": "Test", "scope": "tech", "negative_constraint": "Rule"}}}` | التحقق من صحة القالب والحفظ في المسار الرباعي المخصص والتخزين المزدوج. | ✅ 100% |
| **SCENARIO-17** | **حظر استخراج KI بدون قيد سلبي** | `{"method": "tools/call", "params": {"name": "extract_knowledge_item", "arguments": {"id": "KI-Bad", "title": "Bad", "negative_constraint": " "}}}` | رفض الحفظ وإلزام المطور بتوفير قيد الحظر السلبي. | ✅ 100% |
| **SCENARIO-18** | **التحري في أرشيف المحادثات (`recall_transcripts`)** | `{"method": "tools/call", "params": {"name": "recall_transcripts", "arguments": {"query": "TidyFactor"}}}` | استخراج ملخص القرارات المعمارية التاريخية دون إغراق السياق. | ✅ 100% |
| **SCENARIO-19** | **حدود استعلام التحري الفارغ** | `{"method": "tools/call", "params": {"name": "recall_transcripts", "arguments": {"query": ""}}}` | التنبيه الآمن بطلب كلمة بحث صالحة. | ✅ 100% |
| **SCENARIO-20** | **فحص استهلاك القرص والنظافة (`audit_storage_hygiene`)** | `{"method": "tools/call", "params": {"name": "audit_storage_hygiene", "arguments": {"dry_run": true}}}` | حساب المساحة القابلة للاسترداد وتأكيد حماية المجلدات الحيوية. | ✅ 100% |

---

### المسار السابع: فحص جدار الحماية وعزل المجالات (Firewall Invariants)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-21** | **كشف تسريب التسويق في وضع التطوير** | `{"method": "tools/call", "params": {"name": "check_contextual_firewall", "arguments": {"text": "AIDA and FOMO", "active_mode": "dev"}}}` | كشف الانتهاك وتحديد الكلمات المحظورة لمنع تلوث الكود. | ✅ 100% |
| **SCENARIO-22** | **اجتياز السياق التقني النظيف** | `{"method": "tools/call", "params": {"name": "check_contextual_firewall", "arguments": {"text": "SQLite WAL mode", "active_mode": "dev"}}}` | إصدار شهادة مطابقة ونظافة 100%. | ✅ 100% |
| **SCENARIO-23** | **كشف تسريب الكود في وضع التسويق** | `{"method": "tools/call", "params": {"name": "check_contextual_firewall", "arguments": {"text": "sqlite3.connect()", "active_mode": "marketing"}}}` | كشف الانتهاك ومنع تسريب الكود في نصوص العملاء. | ✅ 100% |
| **SCENARIO-24** | **اجتياز النص التسويقي النظيف** | `{"method": "tools/call", "params": {"name": "check_contextual_firewall", "arguments": {"text": "Sovereign AI agency", "active_mode": "marketing"}}}` | إصدار شهادة مطابقة ونظافة 100%. | ✅ 100% |

---

### المسار الثامن: بروتوكول الموارد (Resources Protocol - 5 Resources)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-25** | **قائمة الموارد (`resources/list`)** | `{"method": "resources/list"}` | استرجاع الموارد الخمسة (`matrix`, `stats`, `rules`, `firewall-matrix`, `projects`). | ✅ 100% |
| **SCENARIO-26** | **قراءة مصفوفة المهارات (`resources/read`)** | `{"method": "resources/read", "params": {"uri": "tidyfactor://skills/matrix"}}` | استرجاع نص الماركداون الكامل للمصفوفة. | ✅ 100% |
| **SCENARIO-27** | **قراءة الإحصائيات الحية (`resources/read`)** | `{"method": "resources/read", "params": {"uri": "tidyfactor://brain/stats"}}` | استرجاع كائن JSON دقيق لحجم الذاكرة والمساحة وإصدار v2.2.0. | ✅ 100% |
| **SCENARIO-28** | **قراءة دليل المشاريع (`resources/read`)** | `{"method": "resources/read", "params": {"uri": "tidyfactor://brain/projects"}}` | استرجاع بيانات المشاريع الستة ومساراتها وتقنياتها بصيغة JSON. | ✅ 100% |

---

### المسار التاسع: القوالب الإرشادية المباشرة (Prompts Protocol - 5 Prompts)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-29** | **اكتشاف القوالب (`prompts/list`)** | `{"method": "prompts/list"}` | إرجاع القوالب الخمسة بأسماء نظيفة ومقتضبة: `brief`, `audit`, `learn`, `recall`, `context`. | ✅ 100% |
| **SCENARIO-30** | **جلب قالب تبديل السياق (`prompts/get`)** | `{"method": "prompts/get", "params": {"name": "context"}}` | استرجاع توجيه فحص مساحة العمل وضبط الجدار الناري فورياً. | ✅ 100% |

---

### المسار العاشر: معالجة الأخطاء والحدود الأمنية (Security Boundaries)
| رقم السيناريو | اسم الاختبار | الإدخال (JSON-RPC) | النتيجة المتوقعة (Expected Output) | معيار النجاح |
| :--- | :--- | :--- | :--- | :---: |
| **SCENARIO-31** | **استدعاء أداة غير معروفة** | `{"method": "tools/call", "params": {"name": "unknown_tool"}}` | رفض الطلب مع إرجاع كود الخطأ المعياري `-32601` (Tool not found). | ✅ 100% |

---

## 🚀 كيفية تشغيل حزمة الاختبارات المؤتمتة

```bash
python scripts/test_mcp_scenarios.py
```
