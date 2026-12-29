# strong-password-generator-offline — strong passwords, made on your machine, not on a website.

**Generate strong random passwords locally — 100% offline, no dependencies, EN/AR, with an honest strength estimate in bits. Built for anyone who needs a new password and does not want a website to see it first.**
**ولّد كلمات سر قوية وعشوائية على جهازك — أوفلاين بالكامل ومن غير مكتبات، بالعربي والإنجليزي، مع تقدير صادق لقوتها بالبت. معمول لأي حد محتاج كلمة سر جديدة ومش عايز موقع يشوفها قبله.**

## Try it | جرّبها

```bash
python3 password_generator.py
# PSSmOl*C1?$x&#6V]Xtu
# estimated strength: 128 bits (very strong) — store it in a password manager

python3 password_generator.py --length 16 --no-symbols --exclude-ambiguous --count 3 --lang ar
# 3 passwords, letters+digits, no look-alike characters (I, l, 1, O, 0), Arabic strength note
```

No install step: Python 3.10+ standard library only. Clone, run, done.
مفيش خطوة تثبيت: بايثون 3.10+ والمكتبة القياسية بس. نزّل وشغّل وخلاص.

## Details | التفاصيل

Why offline? A password-generator website sees every password it makes for you — and you have no way to know it does not keep them. This tool never opens a connection; randomness comes from your operating system's secure source (Python's `secrets` module, not the predictable `random` module).

ليه أوفلاين؟ موقع توليد كلمات السر بيشوف كل كلمة سر يعملها لك — ومفيش طريقة تتأكد إنه مش بيحتفظ بيها. الأداة دي ما بتفتحش أي اتصال أصلًا، والعشوائية جاية من مصدر نظام التشغيل الآمن (وحدة `secrets` في بايثون، مش وحدة `random` المتوقعة).

What you get by default: 20 characters mixing lowercase, uppercase, digits and symbols, guaranteed to include at least one of each group (placed at random positions, not glued to the front), about 128 bits of entropy. Options cover the annoying real-world cases: `--no-symbols` for sites that reject symbols, `--letters-only`, `--exclude-ambiguous` when you must read a password off a screen, and `--count` for making several at once.

اللي بيطلع افتراضيًا: 20 حرفًا خليط حروف صغيرة وكبيرة وأرقام ورموز، مضمون فيها واحد على الأقل من كل مجموعة (في أماكن عشوائية مش لازق في الأول)، وقوتها حوالي 128 بت. الخيارات بتغطي الحالات المزعجة الحقيقية: `--no-symbols` للمواقع اللي بترفض الرموز، و`--letters-only` للحروف بس، و`--exclude-ambiguous` لما لازم تقرأ كلمة السر من شاشة، و`--count` لعمل كذا واحدة مرة واحدة.

The strength note is math, not marketing: bits = length × log2(alphabet size). Around 80+ bits is strong for an online account; 100+ is comfortable for years. Length beats cleverness — every extra character multiplies the guesses an attacker needs.

ملحوظة القوة حساب مش تسويق: البت = الطول × log2(حجم الأبجدية). حوالي 80 بت فأكثر قوية لحساب أونلاين، و100 فأكثر مريحة لسنين. الطول بيكسب الذكاء — كل حرف زيادة بيضاعف التخمينات اللي المهاجم محتاجها.

⚠️ A generated password is only as safe as where you keep it: use a password manager, never reuse it across sites, and turn on two-factor authentication where you can.
⚠️ كلمة السر المولّدة أمانها على قد مكان حفظها: استخدم مدير كلمات سر، وما تعيدش استخدامها في مواقع تانية، وفعّل التحقق بخطوتين في أي مكان تقدر.

## Tests | الاختبارات

```bash
python3 -m unittest discover -s tests -v   # 13 tests
```

## Transparency | الشفافية

Built with AI assistance and published under Mohamed's (Dark Soul) supervision and review — not hand-written by him, and never claimed otherwise.
اتعملت بمساعدة الذكاء الاصطناعي واتنشرت تحت إشراف محمد (Dark Soul) ومراجعته — مش مكتوبة بإيده ومش بندّعي غير كده.

MIT License. ⭐ If it helped you, a star helps other learners find it.
