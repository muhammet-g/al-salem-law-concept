# المحتوى الإنجليزي الكامل — المرحلة الثالثة

8 ديسمبر 2026. محتوى جاهز لبناء Wireframes، وليس نصًا منشورًا أو سياسة معتمدة قانونيًا. Direction A معتمد وفق تعليمات المرحلة الثالثة. السيرة والأرقام بيانات سيناريو افتراضي، ويجب إبقاء تنبيهات المحاكاة ملاصقة لها.

كل معرّف أدناه معرّف محتوى للتسليم، لا نص يظهر للمستخدم. P0 إلزامي للمصداقية/الوصول، P1 أساسي، P2 مساعد. المصطلحات الإنجليزية لم تخضع لمراجعة قانونية متخصصة. مثل {service} و{field} و{message} قيم إدراج وظيفية لا محتوى مؤقتًا: عنوان خدمة من الست، أو تسمية حقل، أو رسالة خطأ معتمدة؛ لا تُدرج أسماء المستخدمين أو الهاتف أو البريد أو الوصف. النموذج والخصوصية يصفان خطة لم تُنفذ بعد، وفق [استراتيجية التحويل](conversion-strategy.md).

**فصل المرجع عن الواجهة:** حقول الخدمات المنتهية بـ`.need` و`.scope` و`.value` (18 حقلًا) مرجع داخلي لفهم الحاجة والنطاق والقيمة، وليست نصوصًا مرئية ولا تضاف داخل طيّ أو تلميح. تعرض كل خدمة عنوانها ووصف `.summary` الموجز وزرها فقط. بقية القطع تستخدم بحسب موضعها أو حالتها في خريطة الربط. يظهر `global.demo-short` بجوار خبرة Hero ومجموعة Trust. العبارات التعريفية المهنية تُقرأ مع التنبيه العلوي والوسم الملاصق؛ لا تُعرض السيرة أو المؤهلات أو الأرقام مستقلة عنهما. وسم `about.scenario` يشمل الاسم والدور والمؤهلات والتأسيس والفريق داخل المجموعة نفسها.

## global

### global.brand

*اسم العلامة — P1*

Al Salem Law & Legal Consultancy

### global.concept

*تنبيه ظاهر قبل الافتتاح — P0*

Concept project — the firm, professional profile and credentials are fictional. The form is for demonstration only.

### global.demo-short

*وسم إلزامي بجوار خبرة Hero ومؤشرات Trust — P0*

Fictional professional details — concept project.

### action.consult

*CTA أساسي مشترك — P1*

Request a legal consultation

### action.services

*CTA ثانوي — P1*

Explore our services

### action.process

*رابط سياقي — P2*

See how the process works

## header

### nav.services

*رابط #services — P1*

Legal services

### nav.about

*رابط #about — P1*

About the firm

### nav.process

*رابط #process — P1*

Our process

### nav.faq

*رابط #faq — P1*

FAQs

### nav.language

*تسمية اللغة المقابلة — P0*

العربية

### nav.home

*رابط الاسم/العودة للرئيسية — P2*

Home

### nav.contact

*رابط تذييل إلى #contact — P1*

Consultation request

### nav.privacy

*رابط الخصوصية العادي — P0*

Privacy policy

## hero

### hero.eyebrow

*نص تمهيدي — P1*

12 years of legal experience.

### hero.h1

*H1 الرئيسية — P1*

Safeguarding your rights. Protecting your interests.

### hero.description

*وصف — P1*

Legal services for businesses and individuals in Riyadh, focusing on commercial and corporate law, contract drafting and review, and commercial disputes.

### hero.demo-note

*إيضاح جوار CTA — P0*

Explore the consultation form without sending a real request.

### image.architecture.caption

*تعليق الصورة عند ظهورها — P0*

AI-generated architectural illustration; it does not depict an actual office.

### image.architecture.alt

*Alt لصورة معلوماتية — P2*

An illustrative architectural composition with pale stone and natural light.

## trust

### trust.heading

*عنوان المجموعة H2 — P1*

Experience and areas of practice

### trust.experience

*مؤشر — P1*

12 years of professional experience

### trust.areas

*مؤشر — P1*

6 legal service areas

### trust.languages

*مؤشر — P1*

Services in Arabic and English

## services

### services.heading

*H2 — P1*

Legal services for business decisions and individual needs

### services.intro

*مقدمة — P1*

Services for businesses and individuals, starting with your needs and the options available.

### service.corporate.title

*H3 / قيمة الخدمة — P1*

Commercial & corporate law

### service.corporate.summary

*وصف موجز — P1*

Advice on company formation, partnership arrangements and commercial disputes, explaining the options and obligations affecting the business.

### service.corporate.need

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

Forming a company, structuring a partnership or reviewing an existing commercial issue.

### service.corporate.scope

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

Assessing the need and advising on company formation, relationships between partners and related commercial disputes.

### service.corporate.value

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

A clearer understanding of the options and obligations that shape the company and its relationships.

### service.corporate.cta

*CTA سياقي إلى #contact — P1*

Request a corporate consultation

### service.contracts.title

*H3 / قيمة الخدمة — P1*

Contract drafting & review

### service.contracts.summary

*وصف موجز — P1*

Drafting and reviewing contracts and agreements to clarify the parties’ rights, obligations and associated legal risks.

### service.contracts.need

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

A new contract or an existing agreement that needs review before a decision.

### service.contracts.scope

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

Understanding the agreement, drafting or reviewing its terms, and explaining the legal risks identified in the review.

### service.contracts.value

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

A clearer view of the contract’s rights, obligations and points requiring attention.

### service.contracts.cta

*CTA سياقي إلى #contact — P1*

Request a contract consultation

### service.disputes.title

*H3 / قيمة الخدمة — P1*

Litigation & dispute resolution

### service.disputes.summary

*وصف موجز — P1*

Assessing disputes, preparing pleadings and submissions, representing clients before judicial authorities and considering settlement options suited to each matter.

### service.disputes.need

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

A commercial dispute or claim requiring an assessment and a considered next step.

### service.disputes.scope

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

Reviewing the facts and available information, preparing pleadings and submissions, providing representation and considering settlement options appropriate to the matter.

### service.disputes.value

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

Understanding the proposed approach, the reasons for it and the limits of what can be expected.

### service.disputes.cta

*CTA سياقي إلى #contact — P1*

Request a dispute consultation

### service.employment.title

*H3 / قيمة الخدمة — P1*

Employment matters

### service.employment.summary

*وصف موجز — P1*

Advice for employees and employers, employment contract reviews and dispute assessments to clarify rights, obligations and available options.

### service.employment.need

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

A question about an employment relationship, a contract or a dispute between an employee and employer.

### service.employment.scope

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

Assessing the matter, reviewing employment contracts and advising on available options for addressing the dispute.

### service.employment.value

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

Greater clarity about rights, obligations and a suitable next step.

### service.employment.cta

*CTA سياقي إلى #contact — P1*

Request an employment consultation

### service.real-estate.title

*H3 / قيمة الخدمة — P1*

Real estate matters

### service.real-estate.summary

*وصف موجز — P1*

Property advice, sale and lease agreement reviews, and dispute assessments to clarify obligations and available legal options.

### service.real-estate.need

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

A sale or lease agreement, or a property dispute that needs assessment.

### service.real-estate.scope

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

Providing advice, reviewing sale and lease agreements and assessing property disputes on their particular facts.

### service.real-estate.value

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

A clearer understanding of contractual obligations and legal options relating to the property.

### service.real-estate.cta

*CTA سياقي إلى #contact — P1*

Request a real estate consultation

### service.advice.title

*H3 / قيمة الخدمة — P1*

Legal consultations

### service.advice.summary

*وصف موجز — P1*

Reviewing initial information and explaining options and procedures to help individuals and businesses make considered decisions within the firm’s practice areas.

### service.advice.need

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

An unclear issue or a decision that calls for advice before proceeding.

### service.advice.scope

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

Reviewing initial information, understanding the objective and explaining relevant options within the six service areas.

### service.advice.value

*مرجع استراتيجي داخلي؛ لا يُعرض في الواجهة — P1*

An informed basis for a considered decision, without a promise of a particular outcome.

### service.advice.cta

*CTA سياقي إلى #contact — P1*

Request a legal consultation

## about

### about.heading

*H2 — P1*

Legal knowledge. Care for each matter.

### about.scenario

*تنبيه ملاصق للسيرة — P0*

Fictional profile and qualifications — these do not describe a real lawyer or firm.

### about.name

*H3 / اسم الشخصية — P1*

Abdulrahman Al Salem

### about.role

*صفة ضمن السيناريو — P1*

Lawyer and legal consultant

### about.bio

*نبذة — P1*

With 12 years of legal experience, he worked at a law firm before establishing his independent practice, focusing on understanding the needs of individuals and businesses.

### about.degree1

*مؤهل — P1*

Bachelor’s degree in Law

### about.degree2

*مؤهل — P1*

Master’s degree in Commercial Law

### about.founded

*بيان التأسيس — P1*

Established in 2020.

### about.team

*بيان الفريق — P1*

A team of five staff members.

### about.philosophy

*فلسفة — P1*

Understanding risks and protecting interests before a dispute, alongside representation when one arises.

### approach.heading

*H3 / عنوان القيم #approach — P1*

Our approach to your legal needs

### value.expertise.title

*عنوان قيمة — P1*

Relevant experience

### value.expertise.body

*شرح قيمة — P1*

We relate legal knowledge to the matter and the client’s objective.

### value.confidentiality.title

*عنوان قيمة — P1*

Respect for confidentiality

### value.confidentiality.body

*شرح قيمة — P1*

We respect the confidentiality of information within the agreed professional relationship.

### value.clarity.title

*عنوان قيمة — P1*

Clear options

### value.clarity.body

*شرح قيمة — P1*

We explain options, steps, scope and fees before work begins.

### value.practical.title

*عنوان قيمة — P1*

A practical approach

### value.practical.body

*شرح قيمة — P1*

We consider each matter on its facts to identify a suitable approach.

### value.communication.title

*عنوان قيمة — P1*

Clear communication

### value.communication.body

*شرح قيمة — P1*

We keep the client informed of developments through the agreed communication process.

## process

### process.heading

*H2 — P1*

Clear steps from the start

### process.intro

*مقدمة — P1*

Work begins with understanding your needs, followed by agreement on scope and fees before proceeding.

### process.1.title

*H3 / مرحلة — P1*

Initial contact

### process.1.body

*وصف مرحلة — P1*

Outline the type of support needed without sharing sensitive information or documents at the initial stage.

### process.2.title

*H3 / مرحلة — P1*

Initial assessment

### process.2.body

*وصف مرحلة — P1*

Review the initial information, understand the objective and identify what needs further assessment.

### process.3.title

*H3 / مرحلة — P1*

Agreeing the scope, approach and fees

### process.3.body

*وصف مرحلة — P1*

Explain the options and agree on the scope, working arrangements and fees before starting.

### process.4.title

*H3 / مرحلة — P1*

Work and follow-up

### process.4.body

*وصف مرحلة — P1*

Carry out the agreed work and provide updates in line with the scope and communication arrangements.

## faq

### faq.heading

*H2 — P1*

Answers before your first step

### faq.request.question

*H3 / زر سؤال — P1*

How can I request a legal consultation?

### faq.request.answer

*إجابة — P1*

Go to the consultation request form and select the relevant service. The form in this demo does not send a real request.

### faq.companies.question

*H3 / زر سؤال — P1*

Do you provide legal services for businesses?

### faq.companies.answer

*إجابة — P1*

Yes. Services include commercial and corporate law, contract drafting and review, and litigation and commercial disputes.

### faq.remote.question

*H3 / زر سؤال — P1*

Can consultations take place remotely?

### faq.remote.answer

*إجابة — P1*

Remote consultations can be arranged depending on the matter and the client’s needs. This demo does not provide booking or actual advice.

### faq.fees.question

*H3 / زر سؤال — P1*

How are fees determined?

### faq.fees.answer

*إجابة — P1*

Fees depend on the service and work involved, following an assessment and agreement on scope.

### faq.privacy.question

*H3 / زر سؤال — P1*

What about confidentiality, and what should I enter in the form?

### faq.privacy.answer

*إجابة — P1*

Information is treated with regard to confidentiality within the professional relationship. Use sample data in the demo form, without personal information, case details or documents; entries will not be sent.

### faq.effect.question

*H3 / زر سؤال — P1*

Does completing the form mean a case is accepted or an appointment is booked?

### faq.effect.answer

*إجابة — P1*

No. Completion is a local demonstration only. It does not create a real request, an appointment or a lawyer–client relationship.

## consultation

### consultation.heading

*H2 / افتتاح #contact — P1*

Start by understanding your legal options

### consultation.body

*نص داعم — P1*

Explore a clear consultation request process through a demo form, without sending information to a firm or booking an appointment.

### consultation.secondary

*CTA ثانوي إلى #process — P2*

How does the process begin?

## contact

### contact.heading

*H3 / عنوان النموذج داخل #contact — P1*

Consultation request — demo form

### contact.intro

*مقدمة — P0*

Try the steps using sample data. No request will be sent, and the form entries will not be retained after completion.

### contact.sensitive

*تحذير قبل النموذج — P0*

Do not enter real personal data, case details, documents or sensitive information.

### contact.unavailable

*حالة قنوات الاتصال — P0*

Contact channels and office visits are unavailable in this demo.

### contact.location

*المقر في السيناريو — P1*

Scenario location: Riyadh, Saudi Arabia.

### contact.hours-title

*عنوان ساعات السيناريو — P1*

Office hours

### contact.hours-week

*ساعات — P1*

Sunday to Thursday: 9 am–6 pm.

### contact.hours-weekend

*ساعات — P1*

Friday and Saturday: closed, except by prior appointment.

### contact.hours-note

*حدود الساعات — P0*

Illustrative hours only; visits and real bookings are unavailable.

### form.required-note

*شرح الإلزام — P0*

Fields marked “required” are needed to complete the demonstration.

### form.name.label

*تسمية حقل — P0*

Full name — required

### form.name.help

*تلميح دائم — P0*

Enter a sample name, not your real name.

### form.phone.label

*تسمية حقل — P0*

Phone number — required

### form.phone.help

*تلميح دائم — P0*

Use a sample number. A country code may be included.

### form.email.label

*تسمية حقل — P0*

Email address — optional

### form.email.help

*تلميح دائم — P0*

Use a sample address such as name@example.com, or leave this field blank.

### form.service.label

*تسمية حقل — P0*

Legal service — required

### form.service.help

*تلميح دائم — P0*

You can change the selected service before completing the demo.

### form.summary.label

*تسمية حقل — P0*

Brief summary — optional

### form.summary.help

*تلميح دائم — P0*

A general sample description of up to 600 characters. Do not include real or sensitive details.

### form.service.prompt

*خيار افتراضي فارغ — P0*

Select a legal service

### form.service.other

*قيمة advice في قائمة الخدمات — P0*

Other legal consultation within the listed service areas

### form.consent.label

*موافقة إلزامية غير محددة مسبقًا — P0*

I agree to the privacy policy and understand that this demo form does not send a real request.

### form.privacy.link

*رابط قرب الموافقة في تبويب جديد — P0*

Read the privacy policy — opens in a new tab

### form.submit

*زر إكمال محلي — P0*

Complete demo request

### form.relationship

*تنبيه قبل الإكمال — P0*

Completing this demo does not mean a case has been accepted or a consultation booked, and does not create a lawyer–client relationship.

## microcopy

### error.name.required

*نص حالة أو وصول — P0*

Enter a sample name to complete this field.

### error.name.invalid

*نص حالة أو وصول — P0*

Use a name between 2 and 100 characters.

### error.phone.required

*نص حالة أو وصول — P0*

Enter a sample phone number.

### error.phone.invalid

*نص حالة أو وصول — P0*

Enter 7–15 digits. A leading +, spaces, parentheses and hyphens are allowed.

### error.email.invalid

*نص حالة أو وصول — P0*

Check the email address format or leave the field blank.

### error.service.required

*نص حالة أو وصول — P0*

Select a service from the list.

### error.summary.long

*نص حالة أو وصول — P0*

Shorten the summary to 600 characters or fewer.

### error.consent.required

*نص حالة أو وصول — P0*

Read the privacy policy, then select the checkbox to complete the demo.

### form.error-summary

*نص حالة أو وصول — P0*

Review the fields listed below before completing the demo.

### form.valid

*نص حالة أو وصول — P0*

No format issues were found in this field.

### form.checking

*نص حالة أو وصول — P0*

Checking the entries locally…

### form.success.title

*نص حالة أو وصول — P0*

Demo complete

### form.success.body

*نص حالة أو وصول — P0*

No request was sent and no appointment was booked. The form entries have been cleared.

### form.failure

*نص حالة أو وصول — P0*

The demo could not be completed. No request was sent; review the entries or try again.

### form.retry

*نص حالة أو وصول — P0*

Try again

### form.restart

*نص حالة أو وصول — P0*

Start a new demo

### form.service-selected

*نص حالة أو وصول — P0*

Selected service: {service}. You can change it.

### form.service-change

*نص حالة أو وصول — P0*

Only the selected service changes. The other entries remain while you stay on this page.

### language.leave

*نص حالة أو وصول — P0*

Changing language will open another page and clear the current demo entries. Continue?

### language.continue

*نص حالة أو وصول — P0*

Continue and change language

### language.cancel

*نص حالة أو وصول — P0*

Stay on this page

### language.save-unavailable

*نص حالة أو وصول — P0*

You can change language, but your preference could not be saved in this browser.

### a11y.skip

*نص حالة أو وصول — P0*

Skip to main content

### a11y.main-nav

*نص حالة أو وصول — P0*

Main navigation

### a11y.footer-nav

*نص حالة أو وصول — P0*

Footer navigation

### a11y.open-menu

*نص حالة أو وصول — P0*

Open navigation menu

### a11y.close-menu

*نص حالة أو وصول — P0*

Close navigation menu

### a11y.to-english

*نص حالة أو وصول — P0*

View the English version

### a11y.to-arabic

*نص حالة أو وصول — P0*

View the Arabic version

### a11y.form

*نص حالة أو وصول — P0*

Demo consultation request form

### a11y.field-error

*نص حالة أو وصول — P0*

Issue with {field}: {message}

### a11y.service-cta

*نص حالة أو وصول — P0*

Demo consultation request: {service}

### a11y.new-tab

*نص حالة أو وصول — P0*

Opens in a new tab

### a11y.back-top

*نص حالة أو وصول — P0*

Back to the top

### a11y.no-script

*نص حالة أو وصول — P0*

Completing the demo form requires JavaScript. You can read the content and privacy policy without entering any data.

## footer

### footer.summary

*نبذة — P1*

A concept for a Saudi law firm, demonstrating bilingual legal service content and a consultation request experience.

### footer.disclaimer

*إخلاء مسؤولية — P0*

The content is general information within a fictional project, not legal advice. Viewing it or completing the demo form does not create a lawyer–client relationship.

### footer.concept

*تنبيه المشروع — P0*

This demo does not represent an operating firm or legal services available for engagement.

### footer.copyright

*حقوق — P2*

© 2026 Al Salem Concept Project. Design and content rights reserved.

## privacy

### privacy.title

*H1 الخصوصية — P0*

Demo privacy policy

### privacy.date

*تاريخ مسودة المحتوى — P0*

Content draft: 8 December 2026.

### privacy.scope.heading

*H2 الخصوصية — P0*

About this demo

### privacy.scope.body

*نص السياسة — P0*

This is a concept website for a fictional law firm. It does not provide legal services, accept cases or arrange appointments. This draft describes the proposed website experience and must be checked against the actual hosting setup before publication.

### privacy.entries.heading

*H2 الخصوصية — P0*

Form entries

### privacy.entries.body

*نص السياسة — P0*

Use sample data only. Entries are used within the page to check the fields and show the demo result. They are not sent by email or to an external recipient, and the application does not save them to a database, files or browser storage.

### privacy.retention.heading

*H2 الخصوصية — P0*

How long entries remain

### privacy.retention.body

*نص السياسة — P0*

Demo entries remain in the page while it is in use and are cleared on completion, reload or navigation away. Your browser may offer autofill or restore some fields according to its own settings; these are separate from the application’s storage behaviour.

### privacy.sensitive.heading

*H2 الخصوصية — P0*

Sensitive information

### privacy.sensitive.body

*نص السياسة — P0*

Do not enter identity numbers, names of parties to a dispute or real financial, legal or health details. There is no document upload, and the form is not a suitable channel for confidential information.

### privacy.language.heading

*H2 الخصوصية — P0*

Language preference

### privacy.language.body

*نص السياسة — P0*

Only your choice of Arabic or English may be stored in the browser to remember the language you selected. This preference contains no name, phone number, email address or request summary. You can remove it through the browser’s site data settings, and failure to save it does not prevent access to either language.

### privacy.tracking.heading

*H2 الخصوصية — P0*

Analytics and external services

### privacy.tracking.body

*نص السياسة — P0*

The current plan includes no analytics, advertising, session recording, CAPTCHA or third-party embedded maps or videos. Images and fonts are served with the website’s own files. Any later addition requires a policy review before it is enabled.

### privacy.hosting.heading

*H2 الخصوصية — P0*

Technical hosting data

### privacy.hosting.body

*نص السياسة — P0*

The hosting provider may process technical data needed to deliver and secure the page, such as IP address, request time and browser information. The provider, logging details and retention periods have not yet been selected and must be confirmed before publication. A form that sends no data does not imply an absence of hosting logs.

### privacy.links.heading

*H2 الخصوصية — P0*

Links and other pages

### privacy.links.body

*نص السياسة — P0*

The privacy link in the form opens a new tab so that entries remain in the original page. Changing language opens a different page; a notice is shown if demo entries exist. Field values are not transferred in the link.

### privacy.contact.heading

*H2 الخصوصية — P0*

Contact limits and updates

### privacy.contact.body

*نص السياسة — P0*

No real contact channel is provided for this fictional firm. Do not use the form for legal enquiries or requests concerning real personal data. The demo owner’s details, a privacy contact channel and hosting information must be confirmed before any public release.

### privacy.return

*رابط إلى الرئيسية بلغة الصفحة — P0*

Return to the homepage

## metadata

### seo.home.title

*Page Title للرئيسية — P0*

Al Salem Law | Fictional Riyadh Law Firm Concept

### seo.home.description

*Meta Description للرئيسية — P0*

A fictional Riyadh law firm concept presenting corporate, contract and dispute services in Arabic and English. The demo form does not send real enquiries.

### seo.privacy.title

*Page Title للخصوصية — P0*

Demo Privacy Policy | Al Salem Concept Project

### seo.privacy.description

*Meta Description للخصوصية — P0*

Draft privacy information for the Al Salem concept: local form entries, language preference, tracking limits and hosting details to confirm before publication.

## تعليمات التسليم للمصمم

- النصوص هنا المصدر الحرفي؛ مواقعها وأولوياتها في [content-mapping.md](content-mapping.md). لا تعرض نصوص الحالات كلها في الحالة الأولية.
- تمهيد consultation جزء من #contact، وعنوان contact.heading عنوان فرعي للنموذج. لا قسم #consultation مستقل ولا زر إضافي قبل الحقول.
- لكل خدمة ملخص وحاجة ونطاق وقيمة؛ تُعرض الأجزاء مرة واحدة ضمن محتوى الخدمة، دون نسخها ثانية في بطاقات أو طي يخفي أصل الخدمة.
- form.valid اختياري؛ لا إعلان صوتي بعد كل حرف أو ادعاء تحقق من هوية أو وجود هاتف. إعلان الخدمة يذكر الخدمة فقط لا المدخلات الشخصية.
- Alt المعماري فقط للصورة المعلوماتية المختارة؛ الزخرفية بديلها فارغ. لا تستخدم الوصف لصورة أخرى أو تضف صورة شخصية دون اعتماد ومراجعة النص.
- القنوات الناقصة تُعالج بنص contact.unavailable، لا بأرقام أو بريد أو روابط وهمية أو أزرار معطلة.
- سياسة الخصوصية مسودة للخطة بلا إرسال ولا تتبع. استكمال جهة الاستضافة وسجلاتها ومالك العرض وقناة الخصوصية والتحقق من مطابقة التطبيق شرط قبل النشر، ولا يمنع تصميم Wireframes بالنص الحالي.
- عبارات metadata تعد للمستند المناسب، ولا تعرض كنص قسم. بيانات تحسين البحث لا تلغي noindex للعرض.

