---
name: m7-character-continuity
description: Use when the deliverable is a character identity itself, such as a reference sheet, fixed-trait card, identity prompt or a drift review across stills and video. Not for generating scene assets or localized image edits (use m7-ai-visual-production), scripts and shot lists (use short-video-preproduction) or cutting footage (use m7-editing-fundamentals).
---

# M7 | إنشاء الشخصيات وثباتها

ابدأ أي برومبت لوكيل بعنوان Work Location & Files (مكان العمل والملفات).

## المدخلات والمخرجات
استخرج: نوع الشخصية، المرجع المعتمد، النمط المطلوب، والوسيط (صورة / فيديو). افترض لقطةً تجريبية واحدة إذا لم يُطلب أكثر. استخدم مدخلات العمل المتاحة، واسأل فقط إذا غاب مرجع لازم لتثبيت هوية شخص بعينه أو لم تتضح صلاحية استعماله. سلّم بطاقة الثوابت والمتغيرات، برومبت إنجليزيًا جاهزًا للنسخ، وملاحظة عربية قصيرة عن نتيجة الفحص أو أنها لم تُختبر.

## سير العمل
1. **ثبّت الهوية أولًا.** سجّل الملامح المميزة (شكل الوجه، العينان، الأنف والفك، لون البشرة، خط الشعر، والعلامات الفارقة). أضف النسب والملابس الثابتة من المراجع المعتمدة. اللبس والتعبير والضوء والكادر متغيّرة ما لم يلزم ثباتها ضمن المشهد. لا تستنتج نسب جسم شخص حقيقي من صورة وجه فقط.
2. **أعطِ كل مرجع دورًا.** A للهوية، B للإضاءة واللون والملمس فقط، وC للزي أو الإكسسوار إذا احتجنا. لا تنقل هوية الأشخاص الموجودين بمرجع الأسلوب. اعتمد مراجع واضحة بخلفية بسيطة. لا ترفع مراجع شخصية إلى خدمة أخرى إلا إذا وافق المستخدم على تلك المشاركة، ولا تنشر صورة أو فيديو تلقائيًا.
3. **اعتمد ورقة شخصية قبل الإنتاج.** اقترح أمامية، ثلاثة أرباع، جانبية، وجسمًا كاملًا مع ظهور القدمين. وحّد الإضاءة والخلفية والملابس المرجعية. ولّد كل زاوية صعبة على حدة عند الحاجة، وقارنها بالأصل قبل إضافتها للحزمة. إذا الأداة تحدّد عدد المراجع (مثل Flow) اختر أفضلها، لا تفترض أن كل الزوايا تدخل دفعة واحدة.
4. **اعتمد صورة، ثم حرّكها.** استخدم أداة الفيديو اللي يطلبها المستخدم أو المتحقَّق من قدرتها. إذا عندها مراجع شخصية (مثل Characters أو Ingredients في Flow) استخدمها لتكرار الشخصية، وإذا عندها تحريك من أول إطار (مثل Frames) استخدمه. ابدأ بلقطة واحدة، فعل واحد، وحركة كاميرا واحدة. اختر 9:16 إن كان ريلًا والأداة تدعمه. اترك الصوت دون حوار إلا إذا تحدّد المطلوب. لا تولّد أو تستهلك رصيدًا إن كان المطلوب كتابة برومبت فقط.
5. **افحص قبل الاعتماد.** قارِن الوجه وخط الشعر والنسب واللبس بالمرجع الأصلي؛ افحص بداية الفيديو ووسطه ونهايته وطبيعة الحركة. لو انحرفت الهوية أعد المحاولة من المرجع الأصلي مع تغيير عنصر واحد، لا من آخر لقطة مشوّهة. لا تعد بتطابق تام ولا تصف نتيجة غير مرئية على أنها مجرّبة.

## قالب الصورة
```text
Use Image A for character identity only. Preserve facial structure, skin tone, hairline, hairstyle, visible proportions and distinctive features. Use Image B only for lighting, palette and texture; do not copy its subject. If present, Image C is a wardrobe reference only.
Create a [shot size] from [angle] with [pose and expression] in [setting]. Change only [requested elements]. Keep all other approved identity and continuity details unchanged.
```

## قالب الفيديو من صورة معتمدة
```text
Use the approved image as the opening frame. One continuous [shot size]. The subject [one clear action]. The camera [one movement, or stays locked]. Preserve the subject's recognizable face, hair, proportions and wardrobe. Maintain the established lighting and background. End on [clear end pose]. No scene cuts or added text. Audio: [silence / ambience / approved dialogue].
```

## المراجع الرسمية
طريقة الزوايا الأربع والفحص المرحلي هي طريقة M7، وليست شرطًا رسميًا لأي أداة. تحقّق من المزايا الحالية على الأداة المستخدمة.
- [Google Flow Characters](https://support.google.com/flow/answer/16935308?hl=en)
- [Google Flow Ingredients and Frames](https://support.google.com/flow/answer/16353334?hl=en)
- [Gemini Image generation](https://ai.google.dev/gemini-api/docs/image-generation)
- [Veo prompting guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- [Adobe Firefly Style Reference](https://helpx.adobe.com/firefly/web/work-with-images/generate-images/reference-images-for-styling.html)
