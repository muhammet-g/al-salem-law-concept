# خريطة المحتوى الثنائية اللغة

8 ديسمبر 2026. **199 قطعة متقابلة: 181 قطعة للواجهة وحالاتها وبياناتها الوصفية، و18 حقلًا مرجعيًا داخليًا**؛ كل صف أدناه يربط نصًا عربيًا بنظيره الإنجليزي وموضعه وأولويته ووظيفته. لا يعاد نسخ النص هنا؛ ملفا المحتوى مصدره الحرفي.

## مفتاح الاستخدام

- P0: لازم للمصداقية أو الخصوصية أو الوصول والحالات الصحيحة. P1: المحتوى الأساسي. P2: مساعد اختياري بحسب موضعه، لا ميزة جديدة.
- كل صف متاح باللغتين AR وEN؛ روابط العمود الأخير تصل إلى قطعة المحتوى. المعرف ذو النقاط Content ID، ومعرف #section هدف الصفحة المستقبلية؛ لا تخلطهما.
- رسائل الأخطاء والنجاح والانتظار لا تظهر دفعة واحدة. صورتها المرجعية في الوثيقة نصية، وسلوكها في Conversion.
- group consultation مدمج في #contact: heading عنوان H2، وcontact.heading عنوان H3 للنموذج. لا قسم إضافي.
- حقول `.need` و`.scope` و`.value` مرجع استراتيجي داخلي غير معروض (18 حقلًا)، وليست محتوى إضافيًا للطيّ أو التلميح. لكل خدمة عنوان ووصف `.summary` واحد وزر سياقي. جميع المعرفات باقية للتتبع، ولا يعني P1 لحقول المرجع وجوب عرضها.
- تنبيه `global.concept` أعلى الصفحات الأربع إلزامي. يظهر `global.demo-short` ملاصقًا لخبرة Hero ولمجموعة Trust؛ ويظهر `about.scenario` ملاصقًا لمجموعة السيرة والمؤهلات والتأسيس والفريق. لا يكفي التذييل أو التنبيه العلوي بديلًا عن الإفصاح بجوار البيانات المهنية.
- عناوين `.title` وأوصاف `.summary` والقيم المهنية نصوص الواجهة؛ الملاحظات المحيطة بها في الوثائق تعليمات تسليم لا تُنسخ إلى الموقع. تبقى تنبيهات الصور والنموذج والخصوصية والتذييل والبيانات الوصفية في مواضعها.

## سجل المطابقة

| Content ID | موضع/عنصر الاستخدام | الوظيفة | الأولوية | اللغتان والمصدر |
|---|---|---|---|---|
| `global.brand` | رأس وتذييل الصفحات الأربع؛ رابط الرئيسية | اسم العلامة | P1 | [AR](content-ar.md#globalbrand) / [EN](content-en.md#globalbrand) |
| `global.concept` | تنبيه ضمن site-header في الصفحات الأربع | تنبيه ظاهر قبل الافتتاح | P0 | [AR](content-ar.md#globalconcept) / [EN](content-en.md#globalconcept) |
| `global.demo-short` | #home بجوار الخبرة و#trust بجوار المؤشرات؛ إلزامي | إفصاح ملاصق للبيانات المهنية | P0 | [AR](content-ar.md#globaldemo-short) / [EN](content-en.md#globaldemo-short) |
| `action.consult` | Header وHero → #contact؛ دون تحديد خدمة | CTA أساسي مشترك | P1 | [AR](content-ar.md#actionconsult) / [EN](content-en.md#actionconsult) |
| `action.services` | Hero → #services | CTA ثانوي | P1 | [AR](content-ar.md#actionservices) / [EN](content-en.md#actionservices) |
| `action.process` | #about → #process؛ اختياري | رابط سياقي | P2 | [AR](content-ar.md#actionprocess) / [EN](content-en.md#actionprocess) |
| `nav.services` | Header/Footer → القسم المطابق في IA | رابط #services | P1 | [AR](content-ar.md#navservices) / [EN](content-en.md#navservices) |
| `nav.about` | Header/Footer → القسم المطابق في IA | رابط #about | P1 | [AR](content-ar.md#navabout) / [EN](content-en.md#navabout) |
| `nav.process` | Header/Footer → القسم المطابق في IA | رابط #process | P1 | [AR](content-ar.md#navprocess) / [EN](content-en.md#navprocess) |
| `nav.faq` | Header/Footer → القسم المطابق في IA | رابط #faq | P1 | [AR](content-ar.md#navfaq) / [EN](content-en.md#navfaq) |
| `nav.language` | Header/Footer/الخصوصية → مقابل اللغة | تسمية اللغة المقابلة | P0 | [AR](content-ar.md#navlanguage) / [EN](content-en.md#navlanguage) |
| `nav.home` | رابط الاسم وFooter → #home | رابط الاسم/العودة للرئيسية | P2 | [AR](content-ar.md#navhome) / [EN](content-en.md#navhome) |
| `nav.contact` | Footer → #contact | رابط تذييل إلى #contact | P1 | [AR](content-ar.md#navcontact) / [EN](content-en.md#navcontact) |
| `nav.privacy` | Footer → صفحة الخصوصية | رابط الخصوصية العادي | P0 | [AR](content-ar.md#navprivacy) / [EN](content-en.md#navprivacy) |
| `hero.eyebrow` | #home | نص تمهيدي | P1 | [AR](content-ar.md#heroeyebrow) / [EN](content-en.md#heroeyebrow) |
| `hero.h1` | #home | H1 الرئيسية | P1 | [AR](content-ar.md#heroh1) / [EN](content-en.md#heroh1) |
| `hero.description` | #home | وصف | P1 | [AR](content-ar.md#herodescription) / [EN](content-en.md#herodescription) |
| `hero.demo-note` | #home | إيضاح جوار CTA | P0 | [AR](content-ar.md#herodemo-note) / [EN](content-en.md#herodemo-note) |
| `image.architecture.caption` | #home؛ عند استخدام الصورة فقط | تعليق الصورة عند ظهورها | P0 | [AR](content-ar.md#imagearchitecturecaption) / [EN](content-en.md#imagearchitecturecaption) |
| `image.architecture.alt` | #home؛ عند استخدام الصورة فقط | Alt لصورة معلوماتية | P2 | [AR](content-ar.md#imagearchitecturealt) / [EN](content-en.md#imagearchitecturealt) |
| `trust.heading` | #trust | عنوان المجموعة H2 | P1 | [AR](content-ar.md#trustheading) / [EN](content-en.md#trustheading) |
| `trust.experience` | #trust | مؤشر | P1 | [AR](content-ar.md#trustexperience) / [EN](content-en.md#trustexperience) |
| `trust.areas` | #trust | مؤشر | P1 | [AR](content-ar.md#trustareas) / [EN](content-en.md#trustareas) |
| `trust.languages` | #trust | مؤشر | P1 | [AR](content-ar.md#trustlanguages) / [EN](content-en.md#trustlanguages) |
| `services.heading` | #services | H2 | P1 | [AR](content-ar.md#servicesheading) / [EN](content-en.md#servicesheading) |
| `services.intro` | #services | مقدمة | P1 | [AR](content-ar.md#servicesintro) / [EN](content-en.md#servicesintro) |
| `service.corporate.title` | #service-corporate داخل #services | H3 / قيمة الخدمة | P1 | [AR](content-ar.md#servicecorporatetitle) / [EN](content-en.md#servicecorporatetitle) |
| `service.corporate.summary` | #service-corporate داخل #services | وصف موجز | P1 | [AR](content-ar.md#servicecorporatesummary) / [EN](content-en.md#servicecorporatesummary) |
| `service.corporate.need` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicecorporateneed) / [EN](content-en.md#servicecorporateneed) |
| `service.corporate.scope` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicecorporatescope) / [EN](content-en.md#servicecorporatescope) |
| `service.corporate.value` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicecorporatevalue) / [EN](content-en.md#servicecorporatevalue) |
| `service.corporate.cta` | #service-corporate → #contact / corporate | CTA سياقي إلى #contact | P1 | [AR](content-ar.md#servicecorporatecta) / [EN](content-en.md#servicecorporatecta) |
| `service.contracts.title` | #service-contracts داخل #services | H3 / قيمة الخدمة | P1 | [AR](content-ar.md#servicecontractstitle) / [EN](content-en.md#servicecontractstitle) |
| `service.contracts.summary` | #service-contracts داخل #services | وصف موجز | P1 | [AR](content-ar.md#servicecontractssummary) / [EN](content-en.md#servicecontractssummary) |
| `service.contracts.need` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicecontractsneed) / [EN](content-en.md#servicecontractsneed) |
| `service.contracts.scope` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicecontractsscope) / [EN](content-en.md#servicecontractsscope) |
| `service.contracts.value` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicecontractsvalue) / [EN](content-en.md#servicecontractsvalue) |
| `service.contracts.cta` | #service-contracts → #contact / contracts | CTA سياقي إلى #contact | P1 | [AR](content-ar.md#servicecontractscta) / [EN](content-en.md#servicecontractscta) |
| `service.disputes.title` | #service-disputes داخل #services | H3 / قيمة الخدمة | P1 | [AR](content-ar.md#servicedisputestitle) / [EN](content-en.md#servicedisputestitle) |
| `service.disputes.summary` | #service-disputes داخل #services | وصف موجز | P1 | [AR](content-ar.md#servicedisputessummary) / [EN](content-en.md#servicedisputessummary) |
| `service.disputes.need` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicedisputesneed) / [EN](content-en.md#servicedisputesneed) |
| `service.disputes.scope` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicedisputesscope) / [EN](content-en.md#servicedisputesscope) |
| `service.disputes.value` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicedisputesvalue) / [EN](content-en.md#servicedisputesvalue) |
| `service.disputes.cta` | #service-disputes → #contact / disputes | CTA سياقي إلى #contact | P1 | [AR](content-ar.md#servicedisputescta) / [EN](content-en.md#servicedisputescta) |
| `service.employment.title` | #service-employment داخل #services | H3 / قيمة الخدمة | P1 | [AR](content-ar.md#serviceemploymenttitle) / [EN](content-en.md#serviceemploymenttitle) |
| `service.employment.summary` | #service-employment داخل #services | وصف موجز | P1 | [AR](content-ar.md#serviceemploymentsummary) / [EN](content-en.md#serviceemploymentsummary) |
| `service.employment.need` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#serviceemploymentneed) / [EN](content-en.md#serviceemploymentneed) |
| `service.employment.scope` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#serviceemploymentscope) / [EN](content-en.md#serviceemploymentscope) |
| `service.employment.value` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#serviceemploymentvalue) / [EN](content-en.md#serviceemploymentvalue) |
| `service.employment.cta` | #service-employment → #contact / employment | CTA سياقي إلى #contact | P1 | [AR](content-ar.md#serviceemploymentcta) / [EN](content-en.md#serviceemploymentcta) |
| `service.real-estate.title` | #service-real-estate داخل #services | H3 / قيمة الخدمة | P1 | [AR](content-ar.md#servicereal-estatetitle) / [EN](content-en.md#servicereal-estatetitle) |
| `service.real-estate.summary` | #service-real-estate داخل #services | وصف موجز | P1 | [AR](content-ar.md#servicereal-estatesummary) / [EN](content-en.md#servicereal-estatesummary) |
| `service.real-estate.need` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicereal-estateneed) / [EN](content-en.md#servicereal-estateneed) |
| `service.real-estate.scope` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicereal-estatescope) / [EN](content-en.md#servicereal-estatescope) |
| `service.real-estate.value` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#servicereal-estatevalue) / [EN](content-en.md#servicereal-estatevalue) |
| `service.real-estate.cta` | #service-real-estate → #contact / real-estate | CTA سياقي إلى #contact | P1 | [AR](content-ar.md#servicereal-estatecta) / [EN](content-en.md#servicereal-estatecta) |
| `service.advice.title` | #service-advice داخل #services | H3 / قيمة الخدمة | P1 | [AR](content-ar.md#serviceadvicetitle) / [EN](content-en.md#serviceadvicetitle) |
| `service.advice.summary` | #service-advice داخل #services | وصف موجز | P1 | [AR](content-ar.md#serviceadvicesummary) / [EN](content-en.md#serviceadvicesummary) |
| `service.advice.need` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#serviceadviceneed) / [EN](content-en.md#serviceadviceneed) |
| `service.advice.scope` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#serviceadvicescope) / [EN](content-en.md#serviceadvicescope) |
| `service.advice.value` | مرجع داخلي للخدمة؛ غير معروض | توجيه استراتيجي للمصمم | P1 | [AR](content-ar.md#serviceadvicevalue) / [EN](content-en.md#serviceadvicevalue) |
| `service.advice.cta` | #service-advice → #contact / advice | CTA سياقي إلى #contact | P1 | [AR](content-ar.md#serviceadvicecta) / [EN](content-en.md#serviceadvicecta) |
| `about.heading` | #about | H2 | P1 | [AR](content-ar.md#aboutheading) / [EN](content-en.md#aboutheading) |
| `about.scenario` | #about ملاصق للاسم والدور والمؤهلات والتأسيس والفريق؛ إلزامي | تنبيه ملاصق للسيرة | P0 | [AR](content-ar.md#aboutscenario) / [EN](content-en.md#aboutscenario) |
| `about.name` | #about | H3 / اسم الشخصية | P1 | [AR](content-ar.md#aboutname) / [EN](content-en.md#aboutname) |
| `about.role` | #about | صفة ضمن السيناريو | P1 | [AR](content-ar.md#aboutrole) / [EN](content-en.md#aboutrole) |
| `about.bio` | #about | نبذة | P1 | [AR](content-ar.md#aboutbio) / [EN](content-en.md#aboutbio) |
| `about.degree1` | #about | مؤهل | P1 | [AR](content-ar.md#aboutdegree1) / [EN](content-en.md#aboutdegree1) |
| `about.degree2` | #about | مؤهل | P1 | [AR](content-ar.md#aboutdegree2) / [EN](content-en.md#aboutdegree2) |
| `about.founded` | #about | بيان التأسيس | P1 | [AR](content-ar.md#aboutfounded) / [EN](content-en.md#aboutfounded) |
| `about.team` | #about | بيان الفريق | P1 | [AR](content-ar.md#aboutteam) / [EN](content-en.md#aboutteam) |
| `about.philosophy` | #about | فلسفة | P1 | [AR](content-ar.md#aboutphilosophy) / [EN](content-en.md#aboutphilosophy) |
| `approach.heading` | #approach داخل #about | H3 / عنوان القيم #approach | P1 | [AR](content-ar.md#approachheading) / [EN](content-en.md#approachheading) |
| `value.expertise.title` | #approach داخل #about | عنوان قيمة | P1 | [AR](content-ar.md#valueexpertisetitle) / [EN](content-en.md#valueexpertisetitle) |
| `value.expertise.body` | #approach داخل #about | شرح قيمة | P1 | [AR](content-ar.md#valueexpertisebody) / [EN](content-en.md#valueexpertisebody) |
| `value.confidentiality.title` | #approach داخل #about | عنوان قيمة | P1 | [AR](content-ar.md#valueconfidentialitytitle) / [EN](content-en.md#valueconfidentialitytitle) |
| `value.confidentiality.body` | #approach داخل #about | شرح قيمة | P1 | [AR](content-ar.md#valueconfidentialitybody) / [EN](content-en.md#valueconfidentialitybody) |
| `value.clarity.title` | #approach داخل #about | عنوان قيمة | P1 | [AR](content-ar.md#valueclaritytitle) / [EN](content-en.md#valueclaritytitle) |
| `value.clarity.body` | #approach داخل #about | شرح قيمة | P1 | [AR](content-ar.md#valueclaritybody) / [EN](content-en.md#valueclaritybody) |
| `value.practical.title` | #approach داخل #about | عنوان قيمة | P1 | [AR](content-ar.md#valuepracticaltitle) / [EN](content-en.md#valuepracticaltitle) |
| `value.practical.body` | #approach داخل #about | شرح قيمة | P1 | [AR](content-ar.md#valuepracticalbody) / [EN](content-en.md#valuepracticalbody) |
| `value.communication.title` | #approach داخل #about | عنوان قيمة | P1 | [AR](content-ar.md#valuecommunicationtitle) / [EN](content-en.md#valuecommunicationtitle) |
| `value.communication.body` | #approach داخل #about | شرح قيمة | P1 | [AR](content-ar.md#valuecommunicationbody) / [EN](content-en.md#valuecommunicationbody) |
| `process.heading` | #process | H2 | P1 | [AR](content-ar.md#processheading) / [EN](content-en.md#processheading) |
| `process.intro` | #process | مقدمة | P1 | [AR](content-ar.md#processintro) / [EN](content-en.md#processintro) |
| `process.1.title` | #process | H3 / مرحلة | P1 | [AR](content-ar.md#process1title) / [EN](content-en.md#process1title) |
| `process.1.body` | #process | وصف مرحلة | P1 | [AR](content-ar.md#process1body) / [EN](content-en.md#process1body) |
| `process.2.title` | #process | H3 / مرحلة | P1 | [AR](content-ar.md#process2title) / [EN](content-en.md#process2title) |
| `process.2.body` | #process | وصف مرحلة | P1 | [AR](content-ar.md#process2body) / [EN](content-en.md#process2body) |
| `process.3.title` | #process | H3 / مرحلة | P1 | [AR](content-ar.md#process3title) / [EN](content-en.md#process3title) |
| `process.3.body` | #process | وصف مرحلة | P1 | [AR](content-ar.md#process3body) / [EN](content-en.md#process3body) |
| `process.4.title` | #process | H3 / مرحلة | P1 | [AR](content-ar.md#process4title) / [EN](content-en.md#process4title) |
| `process.4.body` | #process | وصف مرحلة | P1 | [AR](content-ar.md#process4body) / [EN](content-en.md#process4body) |
| `faq.heading` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | H2 | P1 | [AR](content-ar.md#faqheading) / [EN](content-en.md#faqheading) |
| `faq.request.question` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | H3 / زر سؤال | P1 | [AR](content-ar.md#faqrequestquestion) / [EN](content-en.md#faqrequestquestion) |
| `faq.request.answer` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | إجابة | P1 | [AR](content-ar.md#faqrequestanswer) / [EN](content-en.md#faqrequestanswer) |
| `faq.companies.question` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | H3 / زر سؤال | P1 | [AR](content-ar.md#faqcompaniesquestion) / [EN](content-en.md#faqcompaniesquestion) |
| `faq.companies.answer` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | إجابة | P1 | [AR](content-ar.md#faqcompaniesanswer) / [EN](content-en.md#faqcompaniesanswer) |
| `faq.remote.question` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | H3 / زر سؤال | P1 | [AR](content-ar.md#faqremotequestion) / [EN](content-en.md#faqremotequestion) |
| `faq.remote.answer` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | إجابة | P1 | [AR](content-ar.md#faqremoteanswer) / [EN](content-en.md#faqremoteanswer) |
| `faq.fees.question` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | H3 / زر سؤال | P1 | [AR](content-ar.md#faqfeesquestion) / [EN](content-en.md#faqfeesquestion) |
| `faq.fees.answer` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | إجابة | P1 | [AR](content-ar.md#faqfeesanswer) / [EN](content-en.md#faqfeesanswer) |
| `faq.privacy.question` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | H3 / زر سؤال | P1 | [AR](content-ar.md#faqprivacyquestion) / [EN](content-en.md#faqprivacyquestion) |
| `faq.privacy.answer` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | إجابة | P1 | [AR](content-ar.md#faqprivacyanswer) / [EN](content-en.md#faqprivacyanswer) |
| `faq.effect.question` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | H3 / زر سؤال | P1 | [AR](content-ar.md#faqeffectquestion) / [EN](content-en.md#faqeffectquestion) |
| `faq.effect.answer` | #faq؛ الإجابة مرتبطة بالسؤال ذي المعرف نفسه | إجابة | P1 | [AR](content-ar.md#faqeffectanswer) / [EN](content-en.md#faqeffectanswer) |
| `consultation.heading` | #contact؛ تمهيد الدعوة المدمج، secondary رابط مساعد اختياري | H2 / افتتاح #contact | P1 | [AR](content-ar.md#consultationheading) / [EN](content-en.md#consultationheading) |
| `consultation.body` | #contact؛ تمهيد الدعوة المدمج، secondary رابط مساعد اختياري | نص داعم | P1 | [AR](content-ar.md#consultationbody) / [EN](content-en.md#consultationbody) |
| `consultation.secondary` | #contact؛ تمهيد الدعوة المدمج، secondary رابط مساعد اختياري | CTA ثانوي إلى #process | P2 | [AR](content-ar.md#consultationsecondary) / [EN](content-en.md#consultationsecondary) |
| `contact.heading` | #contact؛ النموذج أو معلومات السيناريو | H3 / عنوان النموذج داخل #contact | P1 | [AR](content-ar.md#contactheading) / [EN](content-en.md#contactheading) |
| `contact.intro` | #contact؛ النموذج أو معلومات السيناريو | مقدمة | P0 | [AR](content-ar.md#contactintro) / [EN](content-en.md#contactintro) |
| `contact.sensitive` | #contact؛ النموذج أو معلومات السيناريو | تحذير قبل النموذج | P0 | [AR](content-ar.md#contactsensitive) / [EN](content-en.md#contactsensitive) |
| `contact.unavailable` | #contact؛ النموذج أو معلومات السيناريو | حالة قنوات الاتصال | P0 | [AR](content-ar.md#contactunavailable) / [EN](content-en.md#contactunavailable) |
| `contact.location` | #contact؛ النموذج أو معلومات السيناريو | المقر في السيناريو | P1 | [AR](content-ar.md#contactlocation) / [EN](content-en.md#contactlocation) |
| `contact.hours-title` | #contact؛ النموذج أو معلومات السيناريو | عنوان ساعات السيناريو | P1 | [AR](content-ar.md#contacthours-title) / [EN](content-en.md#contacthours-title) |
| `contact.hours-week` | #contact؛ النموذج أو معلومات السيناريو | ساعات | P1 | [AR](content-ar.md#contacthours-week) / [EN](content-en.md#contacthours-week) |
| `contact.hours-weekend` | #contact؛ النموذج أو معلومات السيناريو | ساعات | P1 | [AR](content-ar.md#contacthours-weekend) / [EN](content-en.md#contacthours-weekend) |
| `contact.hours-note` | #contact؛ النموذج أو معلومات السيناريو | حدود الساعات | P0 | [AR](content-ar.md#contacthours-note) / [EN](content-en.md#contacthours-note) |
| `form.required-note` | #contact؛ النموذج أو معلومات السيناريو | شرح الإلزام | P0 | [AR](content-ar.md#formrequired-note) / [EN](content-en.md#formrequired-note) |
| `form.name.label` | #contact؛ النموذج أو معلومات السيناريو | تسمية حقل | P0 | [AR](content-ar.md#formnamelabel) / [EN](content-en.md#formnamelabel) |
| `form.name.help` | #contact؛ النموذج أو معلومات السيناريو | تلميح دائم | P0 | [AR](content-ar.md#formnamehelp) / [EN](content-en.md#formnamehelp) |
| `form.phone.label` | #contact؛ النموذج أو معلومات السيناريو | تسمية حقل | P0 | [AR](content-ar.md#formphonelabel) / [EN](content-en.md#formphonelabel) |
| `form.phone.help` | #contact؛ النموذج أو معلومات السيناريو | تلميح دائم | P0 | [AR](content-ar.md#formphonehelp) / [EN](content-en.md#formphonehelp) |
| `form.email.label` | #contact؛ النموذج أو معلومات السيناريو | تسمية حقل | P0 | [AR](content-ar.md#formemaillabel) / [EN](content-en.md#formemaillabel) |
| `form.email.help` | #contact؛ النموذج أو معلومات السيناريو | تلميح دائم | P0 | [AR](content-ar.md#formemailhelp) / [EN](content-en.md#formemailhelp) |
| `form.service.label` | #contact؛ النموذج أو معلومات السيناريو | تسمية حقل | P0 | [AR](content-ar.md#formservicelabel) / [EN](content-en.md#formservicelabel) |
| `form.service.help` | #contact؛ النموذج أو معلومات السيناريو | تلميح دائم | P0 | [AR](content-ar.md#formservicehelp) / [EN](content-en.md#formservicehelp) |
| `form.summary.label` | #contact؛ النموذج أو معلومات السيناريو | تسمية حقل | P0 | [AR](content-ar.md#formsummarylabel) / [EN](content-en.md#formsummarylabel) |
| `form.summary.help` | #contact؛ النموذج أو معلومات السيناريو | تلميح دائم | P0 | [AR](content-ar.md#formsummaryhelp) / [EN](content-en.md#formsummaryhelp) |
| `form.service.prompt` | #contact؛ النموذج أو معلومات السيناريو | خيار افتراضي فارغ | P0 | [AR](content-ar.md#formserviceprompt) / [EN](content-en.md#formserviceprompt) |
| `form.service.other` | #contact؛ خيار advice | قيمة advice في قائمة الخدمات | P0 | [AR](content-ar.md#formserviceother) / [EN](content-en.md#formserviceother) |
| `form.consent.label` | #contact؛ النموذج أو معلومات السيناريو | موافقة إلزامية غير محددة مسبقًا | P0 | [AR](content-ar.md#formconsentlabel) / [EN](content-en.md#formconsentlabel) |
| `form.privacy.link` | #contact → الخصوصية بلغة الصفحة، تبويب جديد | رابط قرب الموافقة في تبويب جديد | P0 | [AR](content-ar.md#formprivacylink) / [EN](content-en.md#formprivacylink) |
| `form.submit` | #contact؛ النموذج أو معلومات السيناريو | زر إكمال محلي | P0 | [AR](content-ar.md#formsubmit) / [EN](content-en.md#formsubmit) |
| `form.relationship` | #contact؛ النموذج أو معلومات السيناريو | تنبيه قبل الإكمال | P0 | [AR](content-ar.md#formrelationship) / [EN](content-en.md#formrelationship) |
| `error.name.required` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#errornamerequired) / [EN](content-en.md#errornamerequired) |
| `error.name.invalid` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#errornameinvalid) / [EN](content-en.md#errornameinvalid) |
| `error.phone.required` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#errorphonerequired) / [EN](content-en.md#errorphonerequired) |
| `error.phone.invalid` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#errorphoneinvalid) / [EN](content-en.md#errorphoneinvalid) |
| `error.email.invalid` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#erroremailinvalid) / [EN](content-en.md#erroremailinvalid) |
| `error.service.required` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#errorservicerequired) / [EN](content-en.md#errorservicerequired) |
| `error.summary.long` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#errorsummarylong) / [EN](content-en.md#errorsummarylong) |
| `error.consent.required` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#errorconsentrequired) / [EN](content-en.md#errorconsentrequired) |
| `form.error-summary` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formerror-summary) / [EN](content-en.md#formerror-summary) |
| `form.valid` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formvalid) / [EN](content-en.md#formvalid) |
| `form.checking` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formchecking) / [EN](content-en.md#formchecking) |
| `form.success.title` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formsuccesstitle) / [EN](content-en.md#formsuccesstitle) |
| `form.success.body` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formsuccessbody) / [EN](content-en.md#formsuccessbody) |
| `form.failure` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formfailure) / [EN](content-en.md#formfailure) |
| `form.retry` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formretry) / [EN](content-en.md#formretry) |
| `form.restart` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formrestart) / [EN](content-en.md#formrestart) |
| `form.service-selected` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formservice-selected) / [EN](content-en.md#formservice-selected) |
| `form.service-change` | #contact؛ الحالة المحددة في Conversion | نص حالة أو وصول | P0 | [AR](content-ar.md#formservice-change) / [EN](content-en.md#formservice-change) |
| `language.leave` | تغيير اللغة/تعذر حفظها؛ حالة شرطية فقط | نص حالة أو وصول | P0 | [AR](content-ar.md#languageleave) / [EN](content-en.md#languageleave) |
| `language.continue` | تغيير اللغة/تعذر حفظها؛ حالة شرطية فقط | نص حالة أو وصول | P0 | [AR](content-ar.md#languagecontinue) / [EN](content-en.md#languagecontinue) |
| `language.cancel` | تغيير اللغة/تعذر حفظها؛ حالة شرطية فقط | نص حالة أو وصول | P0 | [AR](content-ar.md#languagecancel) / [EN](content-en.md#languagecancel) |
| `language.save-unavailable` | تغيير اللغة/تعذر حفظها؛ حالة شرطية فقط | نص حالة أو وصول | P0 | [AR](content-ar.md#languagesave-unavailable) / [EN](content-en.md#languagesave-unavailable) |
| `a11y.skip` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yskip) / [EN](content-en.md#a11yskip) |
| `a11y.main-nav` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11ymain-nav) / [EN](content-en.md#a11ymain-nav) |
| `a11y.footer-nav` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yfooter-nav) / [EN](content-en.md#a11yfooter-nav) |
| `a11y.open-menu` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yopen-menu) / [EN](content-en.md#a11yopen-menu) |
| `a11y.close-menu` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yclose-menu) / [EN](content-en.md#a11yclose-menu) |
| `a11y.to-english` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yto-english) / [EN](content-en.md#a11yto-english) |
| `a11y.to-arabic` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yto-arabic) / [EN](content-en.md#a11yto-arabic) |
| `a11y.form` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yform) / [EN](content-en.md#a11yform) |
| `a11y.field-error` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yfield-error) / [EN](content-en.md#a11yfield-error) |
| `a11y.service-cta` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yservice-cta) / [EN](content-en.md#a11yservice-cta) |
| `a11y.new-tab` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11ynew-tab) / [EN](content-en.md#a11ynew-tab) |
| `a11y.back-top` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yback-top) / [EN](content-en.md#a11yback-top) |
| `a11y.no-script` | مناطق الوصول أو التفاعل المناسبة في الصفحات الأربع | نص حالة أو وصول | P0 | [AR](content-ar.md#a11yno-script) / [EN](content-en.md#a11yno-script) |
| `footer.summary` | site-footer في الصفحات الأربع | نبذة | P1 | [AR](content-ar.md#footersummary) / [EN](content-en.md#footersummary) |
| `footer.disclaimer` | site-footer في الصفحات الأربع | إخلاء مسؤولية | P0 | [AR](content-ar.md#footerdisclaimer) / [EN](content-en.md#footerdisclaimer) |
| `footer.concept` | site-footer في الصفحات الأربع | تنبيه المشروع | P0 | [AR](content-ar.md#footerconcept) / [EN](content-en.md#footerconcept) |
| `footer.copyright` | site-footer في الصفحات الأربع | حقوق | P2 | [AR](content-ar.md#footercopyright) / [EN](content-en.md#footercopyright) |
| `privacy.title` | privacy-main في مستندي الخصوصية فقط | H1 الخصوصية | P0 | [AR](content-ar.md#privacytitle) / [EN](content-en.md#privacytitle) |
| `privacy.date` | privacy-main في مستندي الخصوصية فقط | تاريخ مسودة المحتوى | P0 | [AR](content-ar.md#privacydate) / [EN](content-en.md#privacydate) |
| `privacy.scope.heading` | privacy-main في مستندي الخصوصية فقط | H2 الخصوصية | P0 | [AR](content-ar.md#privacyscopeheading) / [EN](content-en.md#privacyscopeheading) |
| `privacy.scope.body` | privacy-main في مستندي الخصوصية فقط | نص السياسة | P0 | [AR](content-ar.md#privacyscopebody) / [EN](content-en.md#privacyscopebody) |
| `privacy.entries.heading` | privacy-main في مستندي الخصوصية فقط | H2 الخصوصية | P0 | [AR](content-ar.md#privacyentriesheading) / [EN](content-en.md#privacyentriesheading) |
| `privacy.entries.body` | privacy-main في مستندي الخصوصية فقط | نص السياسة | P0 | [AR](content-ar.md#privacyentriesbody) / [EN](content-en.md#privacyentriesbody) |
| `privacy.retention.heading` | privacy-main في مستندي الخصوصية فقط | H2 الخصوصية | P0 | [AR](content-ar.md#privacyretentionheading) / [EN](content-en.md#privacyretentionheading) |
| `privacy.retention.body` | privacy-main في مستندي الخصوصية فقط | نص السياسة | P0 | [AR](content-ar.md#privacyretentionbody) / [EN](content-en.md#privacyretentionbody) |
| `privacy.sensitive.heading` | privacy-main في مستندي الخصوصية فقط | H2 الخصوصية | P0 | [AR](content-ar.md#privacysensitiveheading) / [EN](content-en.md#privacysensitiveheading) |
| `privacy.sensitive.body` | privacy-main في مستندي الخصوصية فقط | نص السياسة | P0 | [AR](content-ar.md#privacysensitivebody) / [EN](content-en.md#privacysensitivebody) |
| `privacy.language.heading` | privacy-main في مستندي الخصوصية فقط | H2 الخصوصية | P0 | [AR](content-ar.md#privacylanguageheading) / [EN](content-en.md#privacylanguageheading) |
| `privacy.language.body` | privacy-main في مستندي الخصوصية فقط | نص السياسة | P0 | [AR](content-ar.md#privacylanguagebody) / [EN](content-en.md#privacylanguagebody) |
| `privacy.tracking.heading` | privacy-main في مستندي الخصوصية فقط | H2 الخصوصية | P0 | [AR](content-ar.md#privacytrackingheading) / [EN](content-en.md#privacytrackingheading) |
| `privacy.tracking.body` | privacy-main في مستندي الخصوصية فقط | نص السياسة | P0 | [AR](content-ar.md#privacytrackingbody) / [EN](content-en.md#privacytrackingbody) |
| `privacy.hosting.heading` | privacy-main في مستندي الخصوصية فقط | H2 الخصوصية | P0 | [AR](content-ar.md#privacyhostingheading) / [EN](content-en.md#privacyhostingheading) |
| `privacy.hosting.body` | privacy-main في مستندي الخصوصية فقط | نص السياسة | P0 | [AR](content-ar.md#privacyhostingbody) / [EN](content-en.md#privacyhostingbody) |
| `privacy.links.heading` | privacy-main في مستندي الخصوصية فقط | H2 الخصوصية | P0 | [AR](content-ar.md#privacylinksheading) / [EN](content-en.md#privacylinksheading) |
| `privacy.links.body` | privacy-main في مستندي الخصوصية فقط | نص السياسة | P0 | [AR](content-ar.md#privacylinksbody) / [EN](content-en.md#privacylinksbody) |
| `privacy.contact.heading` | privacy-main في مستندي الخصوصية فقط | H2 الخصوصية | P0 | [AR](content-ar.md#privacycontactheading) / [EN](content-en.md#privacycontactheading) |
| `privacy.contact.body` | privacy-main في مستندي الخصوصية فقط | نص السياسة | P0 | [AR](content-ar.md#privacycontactbody) / [EN](content-en.md#privacycontactbody) |
| `privacy.return` | privacy-main في مستندي الخصوصية فقط | رابط إلى الرئيسية بلغة الصفحة | P0 | [AR](content-ar.md#privacyreturn) / [EN](content-en.md#privacyreturn) |
| `seo.home.title` | رأس مستند الرئيسية حسب اللغة، غير مرئي | Page Title للرئيسية | P0 | [AR](content-ar.md#seohometitle) / [EN](content-en.md#seohometitle) |
| `seo.home.description` | رأس مستند الرئيسية حسب اللغة، غير مرئي | Meta Description للرئيسية | P0 | [AR](content-ar.md#seohomedescription) / [EN](content-en.md#seohomedescription) |
| `seo.privacy.title` | رأس مستند الخصوصية حسب اللغة، غير مرئي | Page Title للخصوصية | P0 | [AR](content-ar.md#seoprivacytitle) / [EN](content-en.md#seoprivacytitle) |
| `seo.privacy.description` | رأس مستند الخصوصية حسب اللغة، غير مرئي | Meta Description للخصوصية | P0 | [AR](content-ar.md#seoprivacydescription) / [EN](content-en.md#seoprivacydescription) |

## المحتوى المشترك الذي لا يكرر ككتلة

`action.consult` تسمية واحدة للرأس والافتتاح؛ `nav.*` يعاد استخدامه للتنقل دون اختراع ترجمة ثانية؛ عناوين الخدمات نفسها تستخدم في قائمة النموذج وروابط التذييل، باستثناء advice الذي يستخدم form.service.other في القائمة. الوصف الإنجليزي لا يزيد اختصاصًا عن العربي.

## مصدر الادعاءات وحالة الاعتماد

| نوع المعلومات | المصدر | قرار الاستخدام |
|---|---|---|
| 12 عامًا،2020،خمسة موظفين،المؤهلان،اللغتان | وثيقة السيناريو الأصلية في المحادثة | بيانات افتراضية فقط مع وسم ملاصق؛ لا تحديث حسابي تلقائي للخبرة |
| ست خدمات ونطاقها | وثيقة العميل | لا تخصص سابع أو تراخيص أو شراكات |
| هوية A وPlex والأخضر/العاجي | اعتماد المرحلة الثالثة وملفات A | لا استبدال بخط أو لون B/C |
| النصوص والعناوين وصياغة الخطوات | تأليف هذه المرحلة بناءً على المتطلبات | جاهزة للتصميم؛ تنتظر اعتماد صاحب المشروع، ليست مراجعة قانونية |
| الهاتف والبريد والعنوان التفصيلي والخرائط | غير متاحة للعرض الافتراضي | لا حشو placeholders؛ تظهر حالة قنوات غير متاحة |
| أوقات العمل والرياض | وثيقة السيناريو | موسومة بالتخيلية؛ لا حالة «مفتوح الآن» أو موعد فعلي |
| الاستضافة والسجلات والمالك وقناة الخصوصية | لم تُحسم | مسودة السياسة توثق النقص؛ استكمالها قبل النشر لا قبل Wireframing |
| الصور | مرجع A مولد تخيلي | تعليق وAlt مشروطان بنوع الاستخدام؛ لا تسمية «مقرنا» أو نقل صورة B للشخصية |

## مصطلحات تحتاج اعتمادًا تخصصيًا قبل استخدام تجاري حقيقي

| العربية | المقابل المستخدم | سبب المراجعة |
|---|---|---|
| مكتب السالم للمحاماة والاستشارات القانونية | Al Salem Law & Legal Consultancy | الاسم القانوني التجاري النهائي غير موجود لأن الكيان افتراضي |
| محامٍ ومستشار قانوني | Lawyer and legal consultant | لا يترجم إلى Licensed attorney ولا يثبت ترخيصًا |
| بكالوريوس في الأنظمة | Bachelor’s degree in Law | مطابقة اسم الدرجة الرسمي للمؤهل الفعلي عند توفره |
| القانون التجاري والشركات | Commercial & corporate law | ضبط النطاق والمسمى الملائم للخدمة السعودية |
| التقاضي وتسوية المنازعات | Litigation & dispute resolution | ضبط المصطلح والسياق وحدود الجهات عند الانتقال إلى مشروع حقيقي |
| المذكرات | Pleadings and submissions | المقابل يعتمد نوع المستند والإجراء؛ لا ترجمة قضائية معتمدة حاليًا |
| علاقة محامٍ بعميل | Lawyer–client relationship | مراجعة إخلاء المسؤولية ومطابقته للسياسة والعقد الفعليين |

## تحقق جاهزية التغطية

عدد معرفات العربية والإنجليزية والمطابقة يجب أن يتساوى199، والقيم التقنية للخدمات ست وثابتة، والـH1 المرئي واحد لكل مستند، والخصوصية لها مقابل كامل. لا تعني مطابقة العدد وحدها صحة الترجمة؛ روجعت المعاني يدويًا ضمن حدود التأليف، ولم تُجرَ مراجعة قانونية متخصصة.

