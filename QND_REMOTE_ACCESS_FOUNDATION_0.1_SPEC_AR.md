# QND WORLD — Remote Access Foundation 0.1
## مواصفة التنفيذ وبروتوكول العامل وخطة اختبارات القبول

**معرّف الوثيقة:** QND-RAF-SPEC-0.1  
**الإصدار:** 0.1.0-draft  
**التاريخ:** 17 نوفمبر 2026  
**الحالة:** مواصفة هندسية جاهزة لمراجعة التنفيذ؛ ليست تنفيذًا منشورًا ولا تفويضًا لتشغيل خدمة خارجية  
**الأساس:** QND WORLD — Foundational Architecture Decision Record 0.1، وحزمة QND_OWNER_ACCESS_0.1.3، وفحص المصدر والاختبارات المعاد تشغيلها في هذه الجولة.

---

## 0. القرار التنفيذي

**الهدف الأول:** إثبات اتصال شبكي موثّق بين Control Plane يملك الحالة الرسمية وعامل QND مستقل يعمل على كمبيوتر آخر، بحيث يستلم العامل مهمة محددة، ينفذ عملية فعلية ومحدودة داخل مساحة عمل معزولة، ثم يعيد Artifact يمكن التحقق منه. يجب أن تبقى المهمة محفوظة إذا أُغلقت واجهة المحادثة أو أُعيد تشغيل العامل، بشرط بقاء Control Plane والجهاز المضيف متاحين.

**الاختيار المعماري لهذه الشريحة:**

- Control Plane واحد، وقاعدة SQLite محلية على قرص عقدة التحكم.
- Worker واحد كعملية مستقلة على مضيف آخر.
- اتصال يبدأ من Worker إلى Control Plane عبر HTTPS طويل الانتظار (Long Polling)؛ لا نفتح منفذًا واردًا على جهاز العامل.
- مصادقة عامل بشهادة عميل مستقلة عبر Mutual TLS بعد تسجيل وموافقة المالك.
- المهمة الأولى `qnd.fixture.inspect.v1`: تنزيل Fixture غير حساس، قراءته محليًا، وإنتاج تقرير JSON حتمي.
- لا أوامر Shell عامة، ولا نماذج حقيقية داخل هذه الشريحة، ولا أسرار API، ولا آثار خارجية غير قابلة للعكس.
- يحتفظ Control Plane بالسلطة والحالة؛ العامل يقدم نتيجة مرشحة ولا يستطيع إعلان اكتمال المهمة.

**تعريف النجاح:** نجحت هذه الشريحة فقط عندما ينفذ عامل على مضيف منفصل المهمة من خلال الاتصال الموثّق، ويستطيع Control Plane التحقق من النتيجة، ورفض العامل المتقادم، واستعادة المهمة بعد الانقطاع ضمن اختبارات القبول المحددة. تشغيل عمليتين على `localhost` مفيد للاختبار، لكنه لا يثبت Remote Access بين مضيفين.

## 1. النطاق والحدود

### 1.1 داخل النطاق

1. خدمة Control Plane محدودة ومتصلة بنواة QND الحالية.
2. تسجيل عامل واحد بموافقة المالك وهوية منفصلة.
3. نقل مهمة وعقد تنفيذ إلى العامل عبر اتصال يبدأ من العامل.
4. Lease وAttempt وFencing مربوطون بالهوية الحقيقية للعامل.
5. Worker Journal محلي لاستئناف التسليم والنتيجة بعد إعادة تشغيل العامل.
6. تنزيل Fixture ورفعه/إرجاع Artifact مع SHA-256.
7. تحقق مستقل وحتمي من النتيجة في Control Plane.
8. إعادة اتصال، وتسليم متكرر idempotent، ورفض النتائج المتقادمة.
9. Freeze محدود، وإبطال العامل، وسجل أحداث.
10. اختبارات على مضيفين منفصلين في شبكة فعلية، ثم اختبار WAN عند توفر بيئة استضافة مناسبة.

### 1.2 خارج النطاق صراحةً

- Agent Swarm أو أكثر من عامل واحد نشط.
- تنفيذ Shell أو Python أو أوامر يرسلها النموذج من الشبكة.
- قراءة ملفات المالك عشوائيًا أو قبول مسارات مطلقة من المهمة.
- كتابة العامل مباشرة في قاعدة Runtime أو مجلد حالة Control Plane.
- مفاتيح API أو كلمات مرور أو بيانات اعتماد المالك داخل Assignment أو Context Package.
- إرسال رسائل، شراء، نشر، تعديل حسابات أو آثار إنتاجية غير قابلة للعكس.
- Model Router أو DUE عام أو تعلم أوزان نموذج.
- واجهة Workspace كاملة؛ يظل CLI/Owner Console الحالي نقطة تحكم أولى.
- اعتبار ChatGPT أو بيئة محادثة مؤقتة هي Control Plane الدائم.
- ادعاء أن إغلاق واجهة المحادثة يضمن استمرار العمل إذا أُطفئ جهاز Control Plane أو دخل في وضع السكون.

### 1.3 افتراضات تشغيلية معلنة

- يملك المستخدم أو يسيطر على مضيف Control Plane ومضيف Worker.
- يستطيع Worker الوصول إلى عنوان Control Plane على الشبكة.
- يمكن توفير HTTPS موثوق؛ يبدأ التحقق عبر LAN قبل نشر نقطة عامة على الإنترنت.
- توجد مساحة قرص دائمة ومحمية لحالة Control Plane وأخرى محلية لـWorker Journal.
- يظل أول تشغيل بلا تكلفة استضافة إلزامية: يمكن أن يبدأ على شبكة محلية. يتطلب WAN عنوانًا عامًا/نفقًا موثوقًا/استضافة، ويُتخذ قرارها لاحقًا.

## 2. أدلة الأساس الحالي وما يجب الحفاظ عليه

### 2.1 تحقق المصدر والاختبارات في هذه الجولة

**VERIFIED HERE:** أُعيد استخراج ملفات المصدر والاختبارات وملفات Fixtures اللازمة من `QND_OWNER_ACCESS_0.1.3.zip` في مساحة فحص مؤقتة، دون استخراج قاعدة حالة الحزمة أو مفتاح التوقيع أو أرشيف الاسترداد الداخلي. بعد تضمين Fixtures الاختبار، نُفذ:

```bash
PYTHONPATH=src python -m pytest -o addopts='' -q --disable-warnings --maxfail=1
python -m compileall -q src
```

النتيجة: **61 passed**، ونجاح `compileall`.

حدث توقف أولي في تشغيل انتقائي قبل استخراج Fixture تاريخي كان اختبار ترقية الاستعادة يحتاجه؛ لم يكن فشلًا في كود المنتج. بعد استخراج ملفات Fixtures الاختبارية وإعادة التشغيل نجحت المجموعة كاملة.

### 2.2 واجهات وسلوك موجود يجب إعادة استخدامه

**VERIFIED IN SOURCE:**

- `Runtime.claim(step_id, worker_id, lease_seconds)` ينشئ Attempt وLease داخل `BEGIN IMMEDIATE`، ويرفع `fencing_token` عند انتهاء Lease سابق.
- `Runtime.renew()` يتحقق من Lease الحالي قبل تجديده.
- `Runtime.create_effect()` ينشئ `idempotency_key` مرة واحدة للأثر المنطقي ويحافظ عليه عبر المحاولات.
- `prepare_effect_dispatch()` يعيد فحص التفويض وLease وPolicy Version وFreeze قبل حد الإرسال، ثم يسجل حالة الالتباس قبل تسليم الأثر إلى المزود.
- `OUTCOME_UNKNOWN` موجود، وغياب سجل من Lookup غير نهائي لا يتحول إلى `NOT_EXECUTED`.
- `ActionGateway` الحالي مربوط بـ`LocalEffectService` المحاكي؛ لا يمثل بوابة شبكة خارجية جاهزة.
- `record_evidence()` موجود، لكنه سجل Evidence بسيط وليس Claim Ledger أو Justification Graph مكتملًا.
- `create_task()` ينشئ نوع المهمة الاصطناعية الحالية وخطوة واحدة؛ و`MissionRunner` مسار تحليلي محلي بحقن Model/Provider.
- `Runtime` يستخدم `SCHEMA_VERSION=1`، وقاعدة SQLite في مجلد محلي، ووضع WAL.

### 2.3 الفجوات التي تمنع توصيل العامل مباشرة بالنواة

1. لا يوجد Worker Enrollment أو سجل هوية عامل.
2. `worker_id` في `Runtime.claim()` نص يمرره المستدعي؛ ليس هوية موثقة بذاته.
3. `Lease` كائن Python محلي، وليس بروتوكول اعتماد بعيد أو رمزًا موقّعًا.
4. لا يوجد Worker API أو HTTP transport في الحزمة.
5. لا توجد Assignment/Outbox records تضمن إعادة تسليم المهمة نفسها بعد فقد استجابة Poll.
6. لا يوجد Worker Journal محلي.
7. لا توجد Artifact Upload API أو Content-Addressed Artifact Registry للعامل البعيد.
8. `create_task()` الحالي لا يحمل Execution Contract أو Operation Schema عامًا.
9. لا يجوز للعامل الاتصال مباشرة بقاعدة SQLite أو استخدام مفتاح HMAC الموجود في مجلد Runtime.
10. يجب إضافة ترحيل قاعدة بيانات من Schema 1 إلى Schema 2 دون كسر استعادة Bundles الإصدار 0.1.3.

**قاعدة تكامل:** لا ننسخ منطق Lease/Fencing أو Effect Ledger إلى مكون موازٍ. نضيف طبقة Remote Assignment فوق النواة، ونمد Runtime بواجهات ذرية لازمة. لا يستدعي Worker أساليب Runtime؛ وحدها طبقة Control Plane المخوّلة تفعل ذلك بعد المصادقة.

## 3. المعمارية المادية والتدفق

```text
                 Owner CLI / Local Owner Console
                              |
                              v
+-----------------------------------------------------------+
| CONTROL PLANE HOST                                        |
|                                                           |
| HTTPS + Worker API                                        |
|      |                                                    |
| Identity / Enrollment / Policy                            |
|      |                                                    |
| Remote Assignment Service                                 |
|      |                                                    |
| Existing QND Runtime + additive Schema v2                 |
|      |                                                    |
| Local SQLite + Events + Artifact Store                    |
+-----------------------------^-----------------------------+
                              |
                 HTTPS outbound initiated by Worker
                 mTLS client authentication
                              |
+-----------------------------|-----------------------------+
| WORKER HOST                 |                             |
| QND Worker Agent            |                             |
|      |                                                    |
| Local Worker Journal (SQLite)                              |
|      |                                                    |
| Fixed Operation Registry: qnd.fixture.inspect.v1           |
|      |                                                    |
| Private per-assignment workspace                          |
|      |                                                    |
| Input Fixture -> Deterministic Report Artifact             |
+-----------------------------------------------------------+
```

### 3.1 Control Plane

- المالك الوحيد للحالة الرسمية.
- يستمع إلى HTTPS على واجهة الشبكة المقصودة، مع TLS موثوق ومصادقة عميل بعد التسجيل.
- قاعدة SQLite تظل محلية إلى Control Plane؛ لا توضع على مجلد SMB/NFS مشترك بين العمال.
- ينشئ المهام والتفويضات ويصدر Assignments ويقبل Artifacts ويحققها ويعتمد النتيجة.
- لا يمرر مفاتيح Runtime أو أسرار المالك إلى Worker.

### 3.2 Worker

- عملية مستقلة لها `worker_id` وشهادة عميل خاصة بها.
- تبدأ الاتصال إلى Control Plane؛ لا يستقبل اتصالات واردة مباشرة.
- لا يملك قاعدة الحالة الرسمية.
- لا يملك مفتاح HMAC الخاص بـRuntime أو بيانات اعتماد المالك.
- ينفذ فقط عملية مسجلة داخل Worker Binary/Package، لا نص أمر أو شيفرة قادمة من الشبكة.
- يحفظ Assignment والنتيجة محليًا قبل الاعتماد على نجاح إرسالها.

### 3.3 مراحل إثبات الاتصال

| المستوى | الاختبار | ما يثبته | ما لا يثبته |
|---|---|---|---|
| L0 | Unit/Loopback على جهاز واحد | وظائف البروتوكول ومفردات الحالة | الاتصال بين مضيفين |
| L1 | مضيفا كمبيوتر منفصلان على LAN | Remote Access شبكي حقيقي ضمن LAN | الوصول من الإنترنت |
| L2 | مضيف Worker خارج LAN عبر WAN | الاتصال البعيد عبر الإنترنت وTLS/Firewall | التوافر العالي أو الاستضافة الدائمة |
| L3 | تشغيل طويل مع إغلاق واجهة العميل وإعادة تشغيل الخدمات | استمرارية العملية والحالة وفق ظروف الاختبار | الاستمرار أثناء إطفاء المضيف أو فقد الطاقة دون بنية أخرى |

**بوابة قبول Remote Access Foundation:** L1 إلزامي. L2 ترقية لاحقة قبل الادعاء بالوصول من أي مكان.

## 4. اختيار النقل والمصادقة

### 4.1 النقل

**القرار المقترح:** HTTPS + HTTP Long Polling، وليس WebSocket أو gRPC في الإصدار الأول.

الأسباب:

- يحقق اتصال Worker الصادر دون فتح منفذ على العامل.
- كل طلب/استجابة قابل للتسجيل وإعادة المحاولة.
- أبسط في المصالحة مع الانقطاع من اتصال دائم مع حالة جلسة.
- لا يحتاج بثًا مستمرًا؛ المهمة الأولى صغيرة ومحددة.
- يمكن استبدال طريقة Polling لاحقًا دون تغيير دلالات Assignment.

القيم الافتراضية الأولية القابلة للتهيئة:

- `poll_wait_seconds = 15`، والحد الأقصى 20 ثانية.
- `lease_ttl_seconds = 60`.
- `heartbeat_interval_seconds = 15` أثناء عمل Assignment.
- إعادة المحاولة بعد انقطاع الشبكة مع jitter: 1، 2، 4، 8، 16، ثم سقف 30 ثانية.
- عامل واحد وAssignment نشط واحد لكل Worker في 0.1.

هذه إعدادات اختبار مبدئية، وليست ثوابت أمنية أو أرقامًا مثبتة للأداء.

### 4.2 TLS ومصادقة العامل

- HTTPS إلزامي. لا يُسمح بـ`verify=False` أو تعطيل التحقق من شهادة الخادم.
- الحد المستهدف TLS 1.3، مع سياسة توافق موثقة إذا تطلبت بيئة مضيف بعينها دعم TLS 1.2. مرجع TLS 1.3 هو RFC 8446؛ يدعم البروتوكول طلب شهادة العميل في المصافحة للمصادقة المتبادلة.
- بعد التسجيل، يستخدم كل Worker شهادة عميل مستقلة ومفتاحًا خاصًا يُنشأ على جهازه ولا يغادره.
- يتحقق Control Plane من سلسلة الشهادة، ووقت الصلاحية، ورقمها، وبصمتها، وحالة العامل في قاعدة QND، و`recovery_generation` قبل قبول أي طلب.
- الشهادة ليست تفويضًا لكل العمليات. بعد المصادقة تُفحص حالة Worker، والعملية، وAssignment، وLease، وPolicy Version لكل طلب.
- لا يشارك العمال سر HMAC. مفتاح Runtime الحالي محلي إلى Control Plane.
- يمكن استخدام Ed25519 داخل X.509 إذا أثبتت مكتبات TLS في المضيفين توافقها؛ وإلا يُختار ECDSA P-256. القرار النهائي للخوارزمية يخضع لاختبار توافق قبل التنفيذ، وليس اسم الخوارزمية وحده ضمانًا أمنيًا.
- اتصال العامل بالخادم يتحقق من شهادة الخادم واسم المضيف. في اختبار LAN يمكن استخدام CA محلية موثوقة مثبتة يدويًا؛ في WAN يُستخدم اسم نطاق وشهادة موثوقة. لا يُقبل تجاوز التحقق لمجرد سهولة التجربة.

### 4.3 تسجيل العامل Enrollment

التدفق:

1. ينشئ المالك دعوة Enrollment من CLI على Control Plane. تحمل الدعوة سرًا عشوائيًا قويًا، بصلاحية قصيرة (10 دقائق مبدئيًا)، واستخدامًا واحدًا، ونطاقًا محددًا لعملية `qnd.fixture.inspect.v1`.
2. ينشئ Worker زوج مفاتيح محليًا وCSR؛ ولا يرسل المفتاح الخاص.
3. يرسل Worker طلب Enrollment عبر HTTPS متضمنًا الدعوة وCSR وCapability Manifest.
4. يحفظ Control Plane الطلب في `PENDING_OWNER_APPROVAL` ويربط الدعوة ببصمة المفتاح/CSR؛ لا يُفعّل العامل بعد.
5. يعرض CLI للمالك: اسم العامل، بصمة المفتاح، إصدار البرنامج، النظام، العمليات المدعاة، حدود الموارد، ونطاق الشبكة.
6. يوافق المالك صراحةً على البصمة والنطاق المحددين. أي تغيير في المفتاح أو Manifest بعد الموافقة يعيد الحالة إلى Pending.
7. يصدر Control Plane شهادة Client قصيرة العمر إلى CSR، ثم يعيدها للعامل باستخدام الدعوة نفسها المرتبطة بطلب واحد؛ تكرار استلام الشهادة يعيد الشهادة ذاتها ولا ينشئ عاملًا آخر.
8. يقر Worker استلام الشهادة؛ تُغلق الدعوة. تصبح هوية العامل `ACTIVE`.
9. يسجل Control Plane Serial/Baseline/Generation ويحتفظ بإمكانية `REVOKED` و`QUARANTINED`.

**حماية دعوة Enrollment:** تُخزن بصمتها/هاشها فقط، لا نصها الصريح. تُربط بطلب واحد ومفتاح واحد. لا تسمح الدعوة بإنشاء مهام أو تنفيذ عمليات؛ وظيفتها الوحيدة إكمال تسجيل العامل. تُلغى عند انتهاء المهلة أو رفض المالك.

**CA الخاصة بالعامل:** مفتاحها الخاص يبقى داخل مجلد أسرار Control Plane بصلاحيات نظام تشغيل مقيدة، ولا يرسل إلى Worker ولا يدرج في حزمة مصدر أو Backup عادي. فقدها يستلزم إعادة تسجيل العمال بشهادات جديدة؛ أما استعادتها فتخضع لإجراء منفصل محمي. لا يُدعى أن أذونات POSIX 0600 مكافئة تلقائيًا لـWindows ACL.

### 4.4 إبطال العامل

- `REVOKED` يمنع كل اتصال/Assignment جديد فور تطبيقه في Control Plane.
- تُرفض شهادة العامل حتى لو لم تنتهِ زمنيًا إذا كانت حالته Revo​​ked أو جيلها قديمًا.
- لا يستطيع الإبطال استرجاع ملفات سبق تنزيلها إلى المضيف أو إلغاء أثر خارجي تم قبوله.
- عند الاشتباه في سرقة مفتاح: إبطال الشهادة، إلغاء Leases، رفع/مراجعة Generation، وفحص Artifacts والعمليات غير المحسومة.

## 5. عقد المهمة الأولى

### 5.1 اسم العملية

`qnd.fixture.inspect.v1`

هي عملية ثابتة وموجودة داخل إصدار Worker المثبت. لا ينفذ العامل محتوى `command` أو `script` ولا يستورد Python module من Assignment.

### 5.2 المدخل

Fixture نصي صغير محفوظ كـArtifact في Control Plane. مواصفات المدخل:

- معرف Artifact غير قابل للتخمين أو ID عشوائي.
- SHA-256 معروف لدى Control Plane.
- الحجم الأقصى: 1 MiB في 0.1.
- البيانات تعامل كـbytes؛ لا تُفسر كأوامر أو تعليمات.
- ينشئ Worker مجلدًا جديدًا لكل Assignment ويكتب الملف إلى اسم ثابت `input/fixture.bin` بعد التحقق من البصمة.
- لا يحتوي Contract على مسار مطلق أو اسم مستخدم أو متغير بيئة أو أمر نظام.

### 5.3 المخرج الحتمي

ينشئ Worker ملف JSON واحدًا وفق المخطط:

```json
{
  "schema": "qnd.fixture-report.v1",
  "operation": "qnd.fixture.inspect.v1",
  "fixture_id": "fixture-001",
  "input_sha256": "<64-lowercase-hex>",
  "input_bytes": 128,
  "utf8_valid": true,
  "line_count": 4,
  "worker_operation_version": "1"
}
```

تعريف `line_count`: عدد أسطر النص وفق بايت LF؛ إذا كان الملف فارغًا فالعدد صفر، وإذا لم ينتهِ الملف بـLF وكان غير فارغ فيُحتسب الجزء الأخير كسطر. لا تعتمد النتيجة على Locale أو وقت الجهاز أو اسم الملف أو مسار المضيف.

الحد الأقصى للمخرج 64 KiB. يستخدم JSON canonical: UTF-8، مفاتيح مرتبة، فواصل ثابتة، ولا أرقام NaN/Infinity. يحسب Worker SHA-256 للمخرج.

### 5.4 التحقق المستقل

Control Plane يحتفظ بنسخة Fixture الأصلية ويعيد حساب:

- SHA-256 للمدخل.
- الحجم بالبايت.
- صلاحية UTF-8.
- line_count وفق التعريف أعلاه.
- JSON المتوقع بكامل حقوله.

لا يُعتمد التقرير لأن Worker قال إنه صحيح؛ يجب أن يتطابق بايتًا/دلاليًا مع نتيجة Control Plane المحسوبة من المدخل الأصلي. أي اختلاف يسجل `VERIFICATION_FAILED` ويمنع `Runtime.complete()`.

## 6. Capability Manifest وحدود العامل

Manifest مثال منطقي:

```json
{
  "manifest_schema": "qnd-worker-capabilities/v1",
  "worker_label": "owner-pc-worker",
  "worker_version": "0.1.0",
  "protocol_versions": ["1.0"],
  "os": {"name": "<detected>", "version": "<detected>", "arch": "<detected>"},
  "operations": ["qnd.fixture.inspect.v1"],
  "limits": {
    "max_input_bytes": 1048576,
    "max_output_bytes": 65536,
    "max_runtime_seconds": 30,
    "max_concurrent_assignments": 1
  },
  "network": {"outbound_control_plane_only": true, "general_egress": false},
  "shell_execution": false,
  "secrets_access": false
}
```

كل قيمة في Manifest ادعاء من العامل. لا تُعامل كدليل عزل. يختبر Control Plane/Acceptance Harness القدرات المهمة عمليًا. في 0.1 لا توجد أي عملية تسمح بقراءة مجلدات المالك العامة؛ المدخل Fixture يرسله Control Plane إلى مساحة عمل خاصة. امتداد السماح بمجلد محدد من المالك يحتاج Capability إضافية واختبارات Path Traversal وSymlink وACL مستقلة.

## 7. Worker API — عقد البروتوكول

المسار الأساسي المقترح: `/qnd/remote/v1`. جميع الطلبات بعد Enrollment تتطلب mTLS.

### 7.1 قواعد عامة

- `worker_id` يُستخرج من شهادة العميل وسجل العامل؛ لا يُقبل كهوية موثوقة من JSON.
- كل طلب تغييري يحمل `Idempotency-Key` UUID في Header.
- يخزن Control Plane `request_id + body_sha256 + response`؛ إعادة نفس الطلب والجسم تعيد الاستجابة ذاتها. إعادة نفس المفتاح مع جسم مختلف ترفض بـ`409 IDEMPOTENCY_CONFLICT`.
- حالات الموارد تمنع تكرار الانتقالات حتى لو أُرسل طلب بمعرف جديد.
- كل JSON يخضع لمخطط وإصدار وحدود حجم صارمة. الحقول غير المعروفة في عمليات السلطة/الأثر ترفض؛ يمكن السماح بامتداد versioned محدد فقط.
- لا توضع الأسرار أو مفاتيح API أو Owner Session أو مفتاح Runtime في أي payload.
- الأخطاء لا تكشف أسرارًا أو مسارات داخلية؛ لكل خطأ `code`, `message_safe`, `retryable`, `correlation_id`.

### 7.2 المسارات

| Method + Path | من يستدعيه | الغرض والنتيجة |
|---|---|---|
| `POST /enrollments` | عامل غير مسجل عبر HTTPS + Invite | إرسال CSR وManifest؛ يرجع `PENDING_OWNER_APPROVAL` |
| `GET /enrollments/{id}` | مقدم الطلب مع Invite المرتبط | معرفة حالة موافقة المالك واستلام الشهادة بعد الموافقة |
| `POST /enrollments/{id}/ack` | العامل بعد الشهادة | إقرار الاستلام وإغلاق الدعوة |
| `POST /worker/poll` | عامل ACTIVE عبر mTLS | Long Poll؛ يعيد Assignment قائمًا/جديدًا أو 204 |
| `POST /assignments/{id}/received` | العامل المعيّن | إقرار حفظ Assignment محليًا في Worker Journal |
| `POST /assignments/{id}/started` | العامل المعيّن | تسجيل بدء العملية بعد تنزيل المدخل والتحقق منه |
| `POST /assignments/{id}/heartbeat` | العامل المعيّن | تجديد Lease وإرجاع `continue/cancel/frozen` |
| `GET /assignments/{id}/input` | العامل المعيّن | تنزيل Fixture المحدد؛ لا مسار ملف يختاره العامل |
| `PUT /assignments/{id}/artifact` | العامل المعيّن | رفع Artifact محدود الحجم وبصمة معلنة |
| `POST /assignments/{id}/result` | العامل المعيّن | تقديم Result Proposal ومراجع Artifact |
| `POST /assignments/{id}/failure` | العامل المعيّن | تقديم خطأ من قائمة رموز محددة مع بيانات آمنة |

لا يوجد في 0.1 endpoint لتنفيذ Shell، أو منح Capability، أو تعديل سياسة المالك، أو تأكيد أثر خارجي. عمليات المالك تتم عبر CLI محلي مصادق عليه.

### 7.3 مثال Assignment

```json
{
  "protocol_version": "1.0",
  "assignment_id": "<uuid>",
  "task_id": "<qnd-task-id>",
  "step_id": "<qnd-step-id>",
  "attempt_id": "<qnd-attempt-id>",
  "worker_id": "<derived-worker-id>",
  "fencing_token": 3,
  "recovery_generation": 2,
  "contract_id": "fixture-inspect-contract-v1",
  "contract_sha256": "<64-lowercase-hex>",
  "operation": {"name": "qnd.fixture.inspect.v1", "version": "1"},
  "input": {"artifact_id": "<id>", "sha256": "<digest>", "size_bytes": 128},
  "limits": {"max_output_bytes": 65536, "timeout_seconds": 30},
  "lease": {"expires_at_server_utc": "<RFC3339>", "heartbeat_seconds": 15}
}
```

`fencing_token` و`recovery_generation` ليسا سرين ولا بديلين عن mTLS. يستخدمهما Control Plane لرفض محاولة قديمة؛ ولا يملك Worker حق تعديلهما.

### 7.4 قواعد Poll والتسليم

1. يرسل Worker Poll من شهادة معروفة، مع `Idempotency-Key`.
2. داخل معاملة SQLite واحدة، يتحقق Control Plane من حالة Worker وFreeze ويختار Step مستحقًا.
3. ينفذ `claim_remote` ذريًا: إنشاء Attempt/Lease/Fence + Remote Assignment/Outbox في المعاملة نفسها.
4. لا يرسل Assignment قبل التزام المعاملة.
5. إذا ضاعت استجابة HTTP، فإن Poll مكررًا بالمفتاح نفسه يعيد Assignment نفسها. لا تُنشأ Attempt ثانية.
6. يحفظ Worker Assignment في Worker Journal بمعاملة محلية ثم يرسل `received`.
7. لا يبدأ العمل قبل حفظ Assignment وقبول ACK أو قبل استئناف حالة محلية مثبتة.
8. بعد انتهاء Lease، لا يسمح Control Plane بتجديده أو اعتماد النتيجة القديمة؛ Attempt جديد يأخذ Fence أعلى.

**لا يجوز** تنفيذ `Runtime.claim()` ثم إدراج Remote Assignment في معاملة منفصلة. فجوة الانهيار بين العمليتين قد تترك Lease بلا Assignment قابل لإعادة التسليم. يجب توفير primitive ذري داخل Runtime/Repository أو توحيد المعاملة عبر طبقة موثوقة تستخدم اتصال SQLite نفسه.

### 7.5 Heartbeat وتجديد Lease

- مصدر الوقت وصلاحية Lease هما Control Plane فقط.
- Worker لا يمدد صلاحية نفسه بتغيير الساعة المحلية.
- heartbeat صالح فقط للعامل والـAssignment والـAttempt والـFence والـGeneration الحاليين.
- الاستجابة تشمل `lease_expires_at`, `server_time`, و`directive` من القيم `CONTINUE`, `CANCEL_AT_SAFE_POINT`, `FROZEN`, `REVOKED`.
- فشل التجديد لا يسمح بأثر خارجي. في العملية الأولى، لا يوجد أثر خارجي أصلًا؛ يوقف Worker المهمة عند نقطة آمنة ويحتفظ بنتيجته محليًا بوصفها غير معتمدة.
- إذا انتهت Lease، فالنتيجة المتأخرة قد تُحفظ للتحقيق، لكنها لا تعتمد ولا تغير حالة المهمة الرسمية.

### 7.6 Result Proposal

مثال:

```json
{
  "protocol_version": "1.0",
  "assignment_id": "<uuid>",
  "attempt_id": "<id>",
  "fencing_token": 3,
  "recovery_generation": 2,
  "operation": "qnd.fixture.inspect.v1",
  "input_sha256": "<digest>",
  "artifact_sha256": "<digest>",
  "artifact_size_bytes": 256,
  "worker_version": "0.1.0",
  "execution_status": "RESULT_READY"
}
```

لا يقبل `task_state=COMPLETED` أو `verified=true` من العامل بوصفهما سلطة. يتحقق Control Plane من المحتوى والـHash والعقد والنسخ وLease وGeneration وFreeze ثم يقرر الاعتماد.

## 8. Worker Journal ودورة الحياة المحلية

### 8.1 الغرض

Worker Journal سجل محلي مساعد، لا مصدر حقيقة بديل. يحفظ أقل ما يلزم لمنع فقد Assignment أو إعادة توليد نتيجة مختلفة بعد انقطاع:

- Assignment ID وTask/Step/Attempt/Fence/Generation.
- Contract Hash وInput Digest.
- الحالة المحلية ووقت آخر استجابة Control Plane.
- مسار Workspace المخصص داخل مجلد Worker الخاص.
- Output Artifact Hash والبيانات اللازمة لإعادة الرفع.
- آخر Idempotency-Key لم يُحسم.

### 8.2 حالات محلية

`IDLE → ASSIGNMENT_STORED → INPUT_VERIFIED → RUNNING → OUTPUT_STORED → SUBMITTED → ACKNOWLEDGED`

حالات إضافية: `WAITING_RECONNECT`, `CANCEL_REQUESTED`, `STALE`, `LOCAL_ERROR`.

### 8.3 قواعد الاستئناف

- عند بدء Worker، يقرأ Journal أولًا ثم يستعلم من Control Plane عن حالة Assignment قبل تشغيل عملية جديدة.
- إذا كانت Assignment نفسها ما زالت صالحة وLease حية، يستأنف من آخر Artifact/مرحلة مثبتة.
- إذا أصبحت STALE/EXPIRED/REVOKED، لا يحاول اعتماد الناتج. يحتفظ به في مجلد quarantine محدود المدة أو يحذفه وفق سياسة الاحتفاظ.
- لا يعيد تنفيذ عملية حتمية غير مكتملة إلا بعد فحص حالة Assignment. لا ينشئ Task جديدًا بسبب فقد الاستجابة.
- لا يكتب فوق Artifact محفوظ؛ كل Assignment له مجلد منفصل وملفات مؤقتة ثم rename ذري.

## 9. نموذج البيانات وترحيل قاعدة Runtime

### 9.1 الجداول الإضافية المقترحة

| الجدول | الحقول الأساسية | القيود |
|---|---|---|
| `worker_enrollment_invites` | invite_id, token_hash, scope_json, expires_at, state, bound_request_id | token hash فقط؛ invite واحدة لطلب واحد |
| `worker_enrollment_requests` | request_id, invite_id, csr_fingerprint, manifest_json/hash, state, created_at | CSR ثابت بعد الربط؛ موافقة المالك مطلوبة |
| `workers` | worker_id, cert_serial, cert_fingerprint, status, manifest_json/hash, generation, approved_at, revoked_at | serial/fingerprint فريدان؛ لا private key |
| `remote_assignments` | assignment_id, task_id, step_id, attempt_id, worker_id, fence, generation, contract_hash, state, expires_at, result_hash | Attempt واحد لكل Assignment؛ حالة قابلة للتدقيق |
| `worker_request_dedup` | worker_id, request_id, body_hash, response_status, response_json, created_at | UNIQUE(worker_id, request_id) |
| `artifacts` | artifact_id, sha256, size, media_type, storage_key, assignment_id, verification_state | تخزين content-addressed؛ منع مسار يختاره Worker |
| `worker_events` أو Events الحالية | event_id, worker_id, assignment_id, type, payload_safe, created_at | append-only؛ دون أسرار |

يمكن دمج بعض الجداول إذا حافظ التصميم على وضوح العقود، لكن لا يجوز إسقاط قيود UNIQUE أو ذرية التسليم أو idempotency.

### 9.2 Migration

- رفع `SCHEMA_VERSION` من 1 إلى 2 عبر Migration صريحة وإصدار تطبيق جديد.
- Migration إضافية فقط في البداية؛ لا حذف أو إعادة تسمية أعمدة قائمة دون سبب مثبت.
- كل DDL/metadata update داخل معاملة migration قابلة للتكرار بأمان.
- فحص `schema_version` قبل بدء Control Plane.
- اختبار إنشاء قاعدة جديدة على Schema 2.
- اختبار ترقية قاعدة 0.1.3 Schema 1 إلى Schema 2 مع بقاء المهام والأحداث والأدلة والمالك.
- اختبار Backup من Schema 1 ثم Restore ثم Migration.
- اختبار Restore لـSchema 2 إلى نسخة التطبيق المطابقة.
- لا يشارك Worker ملف SQLite أو WAL أو أي مسار داخلي من Control Plane.

### 9.3 ذرية الحجز والتسليم

يلزم primitive واحد في Runtime مثل:

`claim_remote_assignment(step_id, authenticated_worker_id, contract_hash, recovery_generation, lease_seconds) -> Assignment`

ويجب أن ينفذ في معاملة واحدة:

1. التحقق من Worker ACTIVE وGeneration الحالي.
2. فحص Freeze.
3. فحص أن Step قابل للحجز.
4. إنشاء Attempt وLease وFencing Token.
5. إنشاء Remote Assignment/Outbox.
6. إضافة Event.
7. Commit واحد.

يجب ألا يكون هذا مجرد Wrapper ينادي `Runtime.claim()` ثم يكتب Assignment في معاملة ثانية.

## 10. دورة Assignment وحالاتها

```text
QUEUED
  -> LEASED_OFFERED
  -> RECEIVED
  -> RUNNING
  -> RESULT_UPLOADED
  -> VERIFYING
  -> COMPLETED

فروع ممكنة:
  EXPIRED | ABANDONED | STALE | BLOCKED | VERIFICATION_FAILED | CANCELLED
```

### 10.1 قواعد الانتقال

- `QUEUED → LEASED_OFFERED`: داخل claim_remote ذرّيًا.
- `LEASED_OFFERED → RECEIVED`: بعد Worker Journal write ثم ACK.
- `RECEIVED → RUNNING`: بعد تحقق المدخل والـContract Hash.
- `RUNNING → RESULT_UPLOADED`: بعد حفظ Artifact Content-Addressed والتحقق من حجمه وHash.
- `RESULT_UPLOADED → VERIFYING`: يبدأ فقط في Control Plane.
- `VERIFYING → COMPLETED`: بعد نجاح Independent Verifier وفحص جميع نسخ التفويض وLease وGeneration.
- أي نتيجة من Attempt قديم تتحول إلى `STALE` ولا تغير المهمة.
- انتهاء Lease يؤدي إلى `EXPIRED/ABANDONED`; لا يكفي اختفاء العامل لإعلان فشل التنفيذ أو نجاحه.

### 10.2 مبدأ السلطة

Worker يستطيع: تنزيل Assignment، تنفيذ operation allowlisted، رفع Artifact، وإرسال Result Proposal.

Worker لا يستطيع: إنشاء Task، إصدار Capability، رفع Policy Version، فك Freeze، إبطال Worker آخر، كتابة الحالة الرسمية، إعلان `COMPLETED`، أو تأكيد أثر Provider.

## 11. Artifact Store والتحقق

### 11.1 الاستلام

- يكتب Control Plane البيانات إلى ملف مؤقت باسم عشوائي داخل staging غير قابل للتنفيذ.
- يفرض حد الحجم قبل/أثناء القراءة؛ لا يثق في `Content-Length` وحده.
- يحسب SHA-256 أثناء الاستلام ويقارنه بالقيمة المتوقعة.
- يحدد media type من العملية/المخطط ولا يثق في اسم الملف أو MIME المرسل.
- ينقل الملف إلى مسار content-addressed داخلي بعد نجاح التحقق، ثم يسجل المرجع في DB.
- لا يستخدم أي اسم ملف أو مسار يرسله Worker كمسار تخزين فعلي.
- إذا وقع Crash بعد النقل وقبل DB commit، قد يبقى ملف orphan آمنًا؛ يزيله GC لاحقًا بعد فحص عدم وجود مرجع.
- إذا وقع Crash بعد DB commit، يجب أن يكون Artifact موجودًا ومثبتًا على القرص وفق آلية fsync المناسبة للمنصة.

### 11.2 التحقق

- إعادة حساب Hash من الملف المحفوظ، لا من Header فقط.
- التحقق من Assignment/Attempt/Fence/Generation.
- إعادة حساب Fixture Report على Control Plane.
- مقارنة schema والحقل والقيمة والحجم.
- تسجيل `VerificationResult` مع إصدارات verifier/contract/input/output.
- عند الفشل لا يستدعي `Runtime.complete()`.

## 12. Freeze والإلغاء والتزامن

### 12.1 Freeze في الشريحة الأولى

- يمنع أي Assignment جديد.
- يرسل `CANCEL_AT_SAFE_POINT` للعامل عبر Heartbeat أو Poll التالي.
- يسمح باستلام Artifact مكتمل إلى staging لأغراض التشخيص، لكنه لا يعتمد مهمة أثناء Freeze.
- لا يسمح باستكمال/Commit بعد Freeze إلا بعد Unfreeze وإعادة فحص Lease وGeneration والعقد.
- لا يوجد أثر خارجي في العملية الأولى، لذلك لا يوجد خطر إرسال شراء/رسالة أثناء انقطاع التحكم.

### 12.2 السباقات

تُختبر على الأقل:

- Freeze قبل Claim.
- Freeze بعد Claim وقبل Start.
- Freeze أثناء العملية وقبل Result.
- Revocation أثناء Lease حية.
- Lease expiry بالتزامن مع Upload/Result.
- Worker A قديم وWorker B جديد.
- Control Plane Restart بين Commit للـAssignment وإرسال HTTP response.

كل نقطة قبول/تغيير حالة يجب أن تفحص النسخة الحالية داخل معاملة؛ لا تعتمد على فحص سابق في الذاكرة فقط.

## 13. الأمن ونموذج التهديد

### 13.1 الخصوم والتهديدات داخل النطاق

- مهاجم شبكة يحاول التنصت أو التلاعب أو الانتحال.
- Worker غير مسجل أو شهادة منتهية/ملغاة.
- Worker مخترق يحاول توسيع النطاق أو تسليم Artifact مزيف.
- Replay/duplicate لطلب أو Result.
- Worker قديم يرسل نتيجة بعد انتهاء Lease أو رفع Generation.
- مدخل Fixture خبيث يحاول التأثير على المعالج.
- Path traversal أو symlink escape في Workspace.
- Artifacts ضخمة/طلبات كثيرة تسبب استنزافًا.
- استعادة نسخة قديمة تعيد عاملًا أو اعتمادًا ملغى.

### 13.2 ما لا تحميه الشريحة

- اختراق Administrator/root لمضيف Control Plane.
- اختراق نواة نظام التشغيل أو بيئة افتراضية ضعيفة.
- سرقة جهاز المالك ومفتاحه المحلي بالكامل.
- ضمان عدم تسريب ملف سبق تنزيله إلى Worker مخترق.
- سلامة WAN أو مزود DNS أو الاستضافة دون تدقيق مستقل.
- آثار إنتاجية خارجية؛ فهي خارج النطاق.

### 13.3 الضوابط الإلزامية

1. TLS server authentication وmTLS worker authentication.
2. Owner approval صريح لكل Worker.
3. حالة Worker online checked في DB لكل طلب، لا الشهادة وحدها.
4. شهادة ومفتاح مستقل لكل Worker.
5. لا HMAC shared secret مع Worker.
6. no shell / no arbitrary module / allowlisted operation registry.
7. منع مشاركة DB وملفات أسرار Control Plane.
8. حدود حجم، وقت، تزامن، ومعدل طلبات.
9. عدم تسجيل Invite Token أو Private Key أو Owner Secret أو محتوى حساس كامل في Logs.
10. Artifact staging + hash verify + path-safe storage.
11. `worker_id` مشتق من الشهادة لا جسم الطلب.
12. `recovery_generation` خارج نطاق rollback للنسخة المستعادة.
13. إبطال الشهادات/العامل وفحص Generation عند كل طلب.
14. رفض البروتوكول أو المخطط غير المدعوم؛ لا fallback صامت إلى صلاحيات أوسع.

## 14. الاستعادة وRecovery Generation

### 14.1 سلوك مطلوب

بعد استعادة نسخة Control Plane:

1. يبدأ النظام بوضع `RECOVERING`، ولا يوزع Assignments.
2. يتحقق من Schema، وقاعدة SQLite، وArtifacts المشار إليها، والبصمات.
3. يقرأ Recovery Anchor مستقلًا عن النسخة المستعادة.
4. يرفع Generation أو يثبت أنها الأحدث؛ لا يقبل جيلًا أقدم.
5. يبطل Leases وSessions/Grants التي لا يمكن إثبات صلاحيتها بعد الاستعادة.
6. يعيد التحقق من Workers وشهاداتها وحالتها. عند فقد مرجع CA أو Anchor، يعيد Enrollment ولا يعيد الثقة القديمة تلقائيًا.
7. يراجع Assignments التي كانت قيد التنفيذ وآثارًا لا تزال مجهولة (لا توجد آثار خارجية في هذا الإصدار).
8. يفتح التشغيل تدريجيًا بعد إكمال Recovery Checklist.

### 14.2 Anchor

**مقترح 0.1:** Recovery Anchor موقّع/مصدق من مفتاح استرداد منفصل يحتفظ به المالك خارج مجلد Backup الخاص بـControl Plane. يجب أن يحمل آخر Generation معروفًا. إذا فُقد المفتاح أو المرجع، Fail Closed: تُلغى ثقة العمال ويعاد تسجيلهم. لا نضع عداد anti-rollback فقط داخل SQLite التي قد تُستعاد إلى الماضي.

### 14.3 اختبارات الاستعادة

- استعادة على نفس المضيف.
- استعادة على مجلد جديد/مضيف تجريبي.
- استعادة Backup أقدم مع Worker تم إبطاله بعد تاريخ النسخة.
- Worker بشهادة صحيحة تشفيريًا لكنها من Generation قديم.
- فقد Recovery Anchor.
- فقد CA private key.
- Artifact مفقود أو Hash خاطئ.
- Assignment وقت النسخة كانت RUNNING أو OFFERED.

النجاح لا يعني قبول كل شيء؛ النجاح الصحيح قد يكون دخول `RECOVERING` ورفض التنفيذ حتى يعاد Enrollment.

## 15. خطة الاختبار والقبول

### 15.1 طبقات الاختبار

- **Unit:** مخططات، دوال Hash، انتقالات الحالات، قواعد manifests.
- **Component:** SQLite transactions، outbox، request dedup، artifact staging.
- **Integration:** Control Plane + Worker على عمليتين منفصلتين.
- **Two-host:** Control Plane على جهاز وWorker على جهاز ثانٍ عبر LAN.
- **Fault Injection:** قتل عملية، قطع شبكة، فقد response، تغير ساعة، استعادة Snapshot.
- **Security Negative Tests:** شهادة مزورة/ملغاة، Path Traversal، symlink، ملف كبير، operation غير مسموحة.

### 15.2 الاختبارات الإلزامية

| ID | الاختبار والإجراء | شرط النجاح |
|---|---|---|
| ENR-01 | إنشاء دعوة صحيحة ثم طلب Enrollment | Pending فقط حتى موافقة المالك |
| ENR-02 | استخدام دعوة منتهية/مستعملة لطلب جديد | رفض واضح، لا Worker جديد |
| ENR-03 | تغيير CSR بعد ربط الدعوة | رفض؛ لا تبديل مفتاح صامت |
| ENR-04 | Worker دون موافقة المالك | لا شهادة صالحة ولا Poll للعمل |
| AUTH-01 | اتصال بلا شهادة عميل | TLS/التطبيق يرفضه |
| AUTH-02 | شهادة منتهية/غير موثوقة/ملغاة | رفض، حتى لو أرسل worker_id صحيحًا في JSON |
| AUTH-03 | Worker ACTIVE لكن Generation قديم | رفض قبل أي انتقال حالة |
| AUTH-04 | تزوير worker_id في الجسم | تجاهل الحقل أو رفضه؛ الهوية من الشهادة |
| PROTO-01 | Protocol major غير مدعوم | رفض مع `UNSUPPORTED_PROTOCOL` |
| PROTO-02 | إعادة طلب بنفس Idempotency-Key والجسم نفسه | نفس النتيجة، دون تكرار انتقال أو Attempt |
| PROTO-03 | إعادة نفس المفتاح بجسم مختلف | `409 IDEMPOTENCY_CONFLICT` |
| TASK-01 | تنفيذ Fixture طبيعي على مضيف Worker منفصل | Artifact صحيح ومهمة Completed من Control Plane فقط |
| TASK-02 | Fixture SHA غير مطابق | Worker يرفض التنفيذ ولا يرفع Result صحيحًا |
| TASK-03 | Operation غير موجودة في Registry | رفض قبل التنفيذ |
| TASK-04 | Contract Hash مختلف/قديم | STALE أو رفض؛ لا تنفيذ |
| SCOPE-01 | Assignment يطلب مسارًا مطلقًا أو `../` | رفض؛ البروتوكول لا يقبل Path حرًا |
| SCOPE-02 | Symlink يحاول الخروج من Workspace | رفض في اختبار filesystem إن كان المسار مستخدمًا |
| SCOPE-03 | محاولة تشغيل shell من payload | لا يوجد مسار تنفيذ؛ رفض schema |
| ART-01 | Artifact صحيح | يحفظ Content-Addressed بعد حساب Hash |
| ART-02 | Artifact Body يختلف عن SHA المعلن | رفض وحذف staging المؤقت |
| ART-03 | رفع أكبر من الحد | رفض قبل استهلاك غير محدود للموارد |
| ART-04 | فقد response بعد upload ثم retry | Artifact واحد مرجعيًا؛ لا duplicate record |
| LEASE-01 | Worker A يحصل على Lease ثم تنتهي | لا يجدد بعد expiry |
| LEASE-02 | Worker B يحصل على Lease جديد | Fence B أعلى من A |
| LEASE-03 | Worker A يرفع Result بعد Fence B | يرفض STALE؛ لا يغير المهمة |
| LEASE-04 | Heartbeat مكرر بنفس request ID | لا يضاعف التجديد ولا يمدد إلى ما لا نهاية |
| DISP-01 | Crash بعد Commit للـAssignment وقبل response | Poll retry يعيد Assignment نفسها |
| DISP-02 | Worker crash بعد استلام Assignment وقبل Start | يعيد Worker Journal الاستعلام؛ لا إنشاء مهمة ثانية |
| DISP-03 | Worker crash بعد حفظ Artifact وقبل ACK | يعيد رفع/إرسال نفس Artifact idempotently |
| CP-01 | Restart لـControl Plane أثناء Assignment | تبقى الحالة/Outbox؛ يعاد التسليم وفق Lease |
| NET-01 | قطع الشبكة خلال Poll | لا تنشأ Assignments مكررة |
| NET-02 | قطع الشبكة بعد Start | لا يعتبر timeout نجاحًا أو فشلًا؛ يظل Assignment قيد التحقق/الاستعادة |
| FREEZE-01 | Freeze قبل Poll/Claim | لا Assignment جديد |
| FREEZE-02 | Freeze أثناء العمل | يرسل Cancel عند الاتصال، ولا يعتمد Result أثناء Freeze |
| FREEZE-03 | Unfreeze بعد انتهاء Lease | يجب Claim جديد وFence أعلى |
| VERIFY-01 | Worker يرسل تقريرًا مزيفًا مع Hash صحيح | يتحقق Control Plane من المحتوى ويكتشف عدم التطابق |
| VERIFY-02 | Worker يدعي `COMPLETED` في JSON | لا سلطة لهذا الحقل؛ يعتمد Control Plane فقط |
| REC-01 | Restore لنسخة حديثة | يبدأ Recovery Mode ثم يفتح بعد Checklists |
| REC-02 | Restore لنسخة أقدم | لا تعود شهادة/Grant/Lease قديمة صالحة |
| REC-03 | Recovery Anchor مفقود | Fail Closed وإعادة Enrollment |
| CONV-01 | إغلاق واجهة المحادثة/CLI client مع بقاء CP وخدمة Worker | تستمر المهمة وتُسجّل نتيجتها |
| IDLE-01 | ترك Worker بلا مهمة لمدة 30 دقيقة | لا كتابة حالة كاملة متكررة؛ Poll منخفض الكلفة فقط |
| TWOHOST-01 | تشغيل CP وWorker على مضيفين منفصلين عبر LAN | إنجاز كامل مع سجل شبكة وهوية وأدلة |

### 15.3 بوابات القبول

**Gate A — Protocol Correctness**

- Enrollment والمصادقة وIdempotency والـState Transitions ناجحة.
- لا حقل عميل يصبح سلطة دون تحقق.

**Gate B — Remote Execution**

- `TWOHOST-01` ناجح.
- العملية تنفذ على المضيف الآخر، لا على Control Plane.
- Artifact وHash وVerifier يطابقون.

**Gate C — Crash/Recovery Safety**

- الاختبارات DISP/LEASE/NET/REC/FREEZE الحرجة ناجحة.
- لا Result متقادم يعتمد.
- عند غياب دليل يحسم الحالة، النتيجة `UNKNOWN/BLOCKED` لا نجاح تخميني.

**Gate D — Isolation & Scope**

- لا Shell أو مسارات خارج النطاق أو أسرار يمكن الوصول إليها من Worker.
- اختبارات رفض التجاوز تنجح على نظام التشغيل المستهدف فعليًا.

**Gate E — Release Reproducibility**

- بيئة اعتماديات مقفلة/قابلة لإعادة البناء.
- الاختبارات تعمل من تثبيت نظيف.
- Manifest وSBOM/إصدارات البناء محفوظة.
- دليل نجاح يحدد المضيفين وإصداراتهم ونطاق التجربة.

لا تُعلن 0.1 ناجحة إذا فشل Gate B أو C أو D، حتى لو اجتازت كل Unit Tests.

## 16. مصفوفة الفشل والتعافي

| موضع الفشل | ما يحتفظ به | الإجراء الصحيح |
|---|---|---|
| قبل Claim Commit | لا Assignment committed | إعادة Poll آمنة |
| بعد Claim Commit وقبل إرسال Response | Assignment + Lease + Outbox | إعادة نفس Assignment، لا Attempt جديدة |
| بعد الاستلام وقبل Worker Journal commit | لا ACK صحيح | يعيد Control Plane العرض؛ العامل لا يبدأ قبل Journal commit |
| بعد Journal commit وقبل ACK | Assignment محلي محفوظ | إعادة ACK بنفس request ID |
| أثناء تنزيل Input | حالة تنزيل مؤقتة | retry لنفس Artifact وHash |
| أثناء العملية | Assignment RUNNING | عند العودة، استأنف من Journal إن Lease حية؛ وإلا STALE |
| بعد Output محلي وقبل Upload | Artifact محلي محفوظ | retry الرفع نفسه إن Lease صالحة |
| بعد Upload وقبل Result | Artifact محفوظ ومربوط Assignment | retry Result نفسه؛ لا duplicate artifact |
| بعد Result وقبل CP response | نتيجة الطلب محفوظة | إعادة نفس response من Dedup Store |
| CP crash أثناء Verify | Result Uploaded/Verifying | إعادة Verification حتميًا؛ لا إعادة تشغيل Worker تلقائيًا |
| Lease expiry | Attempt قديم | Fence جديد؛ رفض القديم |
| Restore قديم | Snapshot أقدم | Generation/Recovery Anchor يفرضان re-enrollment أو BLOCKED |
| دليل مفقود | نتيجة غير مثبتة | `INCONCLUSIVE`؛ لا تعتمد |

## 17. السجلات والمراقبة

كل حدث يجب أن يحمل:

- `event_id`, `correlation_id`, `worker_id`, `assignment_id`, `task_id`, `step_id`, `attempt_id`.
- `fencing_token`, `recovery_generation`, `protocol_version`.
- اسم الانتقال والفاعل والسبب الآمن.
- بصمة العقد والمدخل والمخرج عند توفرها.
- توقيت Control Plane، ووقت العامل فقط كبيانات تشخيصية غير سلطوية.

لا تسجل:

- Invite Token أو Private Key أو Owner Password/Recovery Secret.
- Client Certificate private key.
- كامل محتويات ملفات قد تحتوي بيانات شخصية دون حاجة.
- متغيرات بيئة المضيف أو أسراره.

مقاييس التشغيل الأولى:

- `poll_requests_total`, `poll_wait_seconds`, `reconnects_total`.
- `assignment_claims_total`, `assignment_redeliveries_total`, `stale_results_rejected_total`.
- `artifact_upload_bytes`, `artifact_hash_failures_total`.
- `lease_expiries_total`, `heartbeat_failures_total`.
- `worker_last_seen_age_seconds` (قراءة/عرض؛ لا يعني أن العامل حي الآن).
- وقت المهمة، وCPU/Memory إن أمكن، وكتابات DB أثناء Idle.

## 18. خطة التنفيذ البرمجية المقترحة

لا تعدل 0.1.3 مباشرة. أنشئ فرع/إصدار 0.2.0 تطويري مع المحافظة على إمكان ترقية قواعد 0.1.3.

### PR-0: Baseline and Migration Harness

- نسخة مصدر ثابتة من 0.1.3.
- إعادة إنتاج 61 اختبارًا من تثبيت نظيف.
- إنشاء fixtures خاصة بالـRemote Protocol.
- Migration Schema 1 → 2 مع اختبارات Upgrade/Restore.
- إعداد ملف قفل للاعتماديات مع hashes.

### PR-1: Domain Records and Atomic Assignment

- Worker/Enrollment/Remote Assignment models.
- `claim_remote_assignment` ذريًا.
- Outbox/Dedup records.
- Worker state transitions واختبار Crash بعد commit.
- لا HTTP بعد.

### PR-2: Worker Agent and Local Journal

- CLI للـWorker: key/CSR generation, local journal, polling client.
- Registry للعملية `qnd.fixture.inspect.v1` فقط.
- Workspace مؤقت منفصل لكل Assignment.
- لا Shell/Model Adapter.

### PR-3: HTTPS Worker API and Enrollment

- TLS server verification وmTLS.
- Enrollment invite/approval/certificate flow.
- Worker authentication and revocation check.
- Request idempotency.
- API schemas/limits/errors.

### PR-4: Artifact Transport and Independent Verification

- Input delivery.
- Artifact upload/content-addressed storage.
- Control Plane recomputation and result proposal.
- Commit only from verified Control Plane path.

### PR-5: Failure Injection and Two-Host Proof

- Network drop, process kill, lease expiry, stale result, freeze race, restore.
- Two physical/virtual hosts on LAN.
- Evidence bundle and acceptance report.

### PR-6: WAN Hardening (ليس شرطًا لإنجاز L1)

- Domain/public TLS, firewall, operational monitoring, backup/restore drill.
- مراجعة reverse proxy إن وجد؛ إزالة أي Headers هوية يرسلها العميل قبل إدخال Identity Assertion موثوق.
- اختبار من شبكة خارج LAN.

## 19. قرارات لا بد أن تبقى مفتوحة حتى التنفيذ

| القرار | ما نعرفه الآن | شرط الحسم |
|---|---|---|
| مضيف Control Plane | لم يُحسم في الوثيقة | اختيار جهاز يظل متاحًا ويستطيع استقبال اتصال العامل |
| مضيف Worker | كمبيوتر المالك مرشح | OS/Architecture/permissions الفعلية |
| LAN أم WAN | نبدأ LAN لإثبات الأساس | WAN بعد اختيار عنوان/نطاق واستضافة موثوقة |
| TLS termination | يفضل مباشرة في CP لأول اختبار | تقييم المكتبة والخدمة الفعلية؛ لا proxy غير مختبر |
| مكتبة HTTP | لم تُعتمد | مقارنة بسيطة مع TLS/mTLS/long-poll ودعم Windows/Linux |
| مكتبة الشهادات | لم تُعتمد | توافق OpenSSL/TLS على المضيفين ودورة تدوير/إبطال |
| Recovery Anchor | مطلوب خارج Backup | تحديد مكان حفظه وطريقة توقيعه واستعادته |
| سياسة Windows ACL | غير مختبرة في 0.1.3 | اختبار على جهاز Windows المستهدف |
| تشغيل الخدمة عند إغلاق الجلسة | يعتمد على OS Service/daemon | إثبات عملية الخدمة مع إغلاق CLI/Chat UI، لا افتراضها |

لا تعطل هذه الأسئلة كتابة الكود بعد اختيار مضيفي الاختبار، لكنها تمنع إعلان التشغيل الدائم أو WAN-ready قبل حسمها.

## 20. معايير Definition of Done

تُعد مواصفة Remote Access Foundation 0.1 منفذة فقط عندما:

1. Worker مستقل مسجل وموافق عليه بشهادة خاصة.
2. Worker يتصل outbound إلى Control Plane عبر HTTPS/mTLS.
3. Control Plane ينشئ Assignment/Lease/Fence بطريقة ذرية قابلة لإعادة التسليم.
4. Worker ينفذ Fixture Operation المثبتة على مضيف آخر.
5. Worker يحفظ Journal وArtifact محليًا قبل إعادة المحاولة.
6. Control Plane يتحقق مستقلاً من التقرير ويعيد حسابه.
7. لا يستطيع Worker اعتماد المهمة بنفسه أو كتابة الحالة الرسمية.
8. لا يستطيع Worker تنفيذ Shell أو الوصول إلى أسرار Control Plane.
9. Worker قديم لا يعتمد Result بعد Fence/Generation جديد.
10. إعادة تشغيل CP/Worker وقطع الشبكة لا تؤدي إلى Assignment مكرر غير مقصود أو نجاح وهمي.
11. Restore لا يعيد هوية عامل ملغاة أو صلاحية قديمة.
12. جميع Gates A–E تمر على المضيفين المحددين.
13. توجد Evidence Bundle لإعادة التقييم من طرف آخر.

## 21. المخاطر المعمارية التي يجب عدم إخفائها

- `mTLS` يثبت هوية شهادة/مفتاح العامل ضمن نموذج الثقة، ولا يثبت أن المضيف أو العملية غير مخترقين.
- `Capability Manifest` إعلان، لا عزل.
- `Lease` يحدد حقًا زمنيًا في الحالة؛ لا يوقف العملية الفيزيائية على جهاز عامل فقد الاتصال.
- `Fencing` لا يحمي خدمة خارجية ما لم تفرضه نقطة الأثر نفسها أو يمر الأثر عبر Gateway محمي لا يستطيع العامل تجاوزه.
- `Artifact Hash` يثبت سلامة البايتات بعد النقل، لا صحة معنى التقرير؛ لذلك يوجد verifier مستقل.
- `Idempotency-Key` وحده لا يخلق exactly-once؛ يعتمد على نطاق تخزينه وسلوك المستهلك.
- إغلاق المحادثة لا يعني دوام Control Plane؛ يجب فصل عمر واجهة ChatGPT عن عمر خدمة QND وعن عمر الجهاز المضيف.
- لا تقبل المهمة إذا لم تتوفر أدلة حاسمة؛ يمكن أن يكون `BLOCKED/UNKNOWN` هو النجاح الصحيح للسلامة.

## 22. مصادر تقنية مرجعية

1. **IETF RFC 8446 — The Transport Layer Security (TLS) Protocol Version 1.3.** يحدد بروتوكول TLS 1.3 ويتضمن آلية Certificate Request للمصادقة بشهادة العميل. لا يغني عن سياسة هوية/إبطال على مستوى التطبيق.  
   https://datatracker.ietf.org/doc/html/rfc8446
2. **OWASP Web Service Security Cheat Sheet.** يوصي بتشفير اتصال الخدمات، والتحقق من شهادة الخادم، ويعرض Client Certificate Authentication باستخدام Mutual TLS كخيار مناسب لبعض البيئات.  
   https://cheatsheetseries.owasp.org/cheatsheets/Web_Service_Security_Cheat_Sheet.html
3. **RFC 8410 / RFC 9295 — Algorithm Identifiers for Ed25519/Ed448 and X25519/X448 in X.509 PKI.** مرجع لتوافق خوارزميات المفاتيح والتواقيع داخل X.509؛ لا يثبت أن كل مكتبة/منصة مستهدفة تدعم جميع التركيبات.  
   https://www.rfc-editor.org/info/rfc8410

تستند مواصفة 0.1 إلى هذه المراجع في اختيار TLS/mTLS فقط. أما مدد Lease، وحجم Fixture، ومعدل Poll، وبنية الجداول، واختبارات القبول فهي قرارات تصميم مقترحة يجب اختبارها على بيئة QND.

---

## الحكم النهائي

**المخرج المطلوب من هذه المرحلة ليس شاشة اتصال ولا مجرد API يعمل على localhost؛ بل إثبات موثق لعامل على مضيف منفصل ينفذ عملية محكومة ويعيد نتيجة يفحصها Control Plane.**

الخطوة البرمجية التالية بعد اعتماد هذه المواصفة هي PR-0: تثبيت Baseline/Fixtures وممر Migration/Build reproducibility، ثم PR-1 للـAtomic Remote Assignment. لن نبدأ بالـHTTP قبل تثبيت ذرية الحجز والتسليم؛ لأن فقد استجابة الشبكة بعد نجاح الحجز يجب ألا يحول إلى Assignment ثانية أو Lease يتيمة.

**حالة الوثيقة:** جاهزة لبدء تنفيذ PR-0 وPR-1 بعد تحديد مضيفي الاختبار. لا يوجد حتى الآن Worker بعيد متصل أو Control Plane منشور أو أي أثر خارجي منفذ.
