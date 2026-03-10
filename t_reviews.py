import os

file = 'reviews.html'

translations = {
    "Read what pet parents say about Loving Homes dog hotel in Hong Kong — verified reviews, ratings, and testimonials from happy clients.": "اقرأ ما يقوله آباء الحيوانات الأليفة عن فندق منازل محبة للكلاب في هونغ كونغ — تقييمات، وتصنيفات، وشهادات موثقة من عملاء سعداء.",
    "Reviews | Loving Homes Dog Hotel · Hong Kong": "التقييمات | فندق منازل محبة للكلاب · هونغ كونغ",
    "Trusted by Thousands": "موثوق به من قبل الآلاف",
    "What Pet <em>Parents</em> Say": "ما يقوله <em>آباء</em> الحيوانات الأليفة",
    "Genuine reviews from the Hong Kong dog owners who trust Loving Homes with their\n                    most precious family members.": "تقييمات حقيقية من أصحاب الكلاب في هونغ كونغ الذين يثقون بمنازل محبة لرعاية أغلى أفراد عائلتهم.",
    "Based on 347 reviews": "بناءً على 347 تقييماً",
    "Also Rated On": "تم تقييمنا أيضاً على",
    "Google": "جوجل",
    "Facebook": "فيسبوك",
    "Client Testimonials": "شهادات العملاء",
    "Recent <em>التقييمات</em>": "<em>تقييمات</em> حديثة",
    "February 2025": "فبراير 2025",
    "January 2025": "يناير 2025",
    "December 2024": "ديسمبر 2024",
    "November 2024": "نوفمبر 2024",
    "October 2024": "أكتوبر 2024",
    "\"Loving Homes is everything we could have hoped for. Our golden retriever\n                            Biscuit stayed for two weeks while we were overseas, and she came back happy, healthy, and\n                            well-groomed. The daily photos were absolutely adorable — we almost felt jealous of how good\n                            a time she was having!\"": "منازل محبة كان كل ما يمكن أن نأمله. بقيت كليبتنا جولدن ريتريفر 'بسكويت' لمدة أسبوعين أثناء سفرنا إلى الخارج، وعادت سعيدة وبصحة جيدة ومهندمة. كانت الصور اليومية رائعة جداً — شعرنا تقريباً بالغيرة من الوقت الممتع الذي كانت تقضيه!",
    "\"Mochi absolutely loves Loving Homes. She can be anxious around new\n                            people, but the team's approach was gentle and patient. By day 2 she was running in the\n                            meadows like she'd lived there forever. The grooming result was impeccable too — she looked\n                            like a show dog!\"": "موتشي يعشق منازل محبة تماماً. قد تشعر بالقلق حول الأشخاص الجدد، لكن أسلوب الفريق كان لطيفاً وصبوراً. بحلول اليوم الثاني كانت تركض في المروج وكأنها عاشت هناك إلى الأبد. كانت نتيجة العناية خالية من العيوب أيضاً — بدت وكأنها كلبة عروض!",
    "\"Rocky has complex needs after his surgery and I was nervous about\n                            leaving him. The Loving Homes team designed a custom recovery plan, administered his\n                            medication perfectly, and I had daily video updates. The vet support was extraordinary.\n                            Rocky is now back to full health — I credit this team.\"": "روكي لديه احتياجات معقدة بعد الجراحة وكنت عصبية بشأن تركه. صمم فريق منازل محبة خطة تعافي مخصصة، وأعطوه دوائه بشكل مثالي، وحصلت على تحديثات فيديو يومية. كان الدعم البيطري استثنائياً. عاد روكي الآن إلى كامل صحته — أرجع الفضل إلى هذا الفريق.",
    "\"We've tried three dog hotels in Hong Kong and nothing comes close to\n                            Loving Homes. The facilities are genuinely impressive, the staff clearly love what they do,\n                            and my Labrador always comes back with that happy tail-wagging energy. Worth every cent. Our\n                            first choice every time.\"": "لقد جربنا ثلاثة فنادق للكلاب في هونغ كونغ ولا شيء يقترب من منازل محبة. المرافق رائعة حقاً، والموظفون يحبون بوضوح ما يفعلونه، ودائماً ما يعود اللابرادور الخاص بي بطاقة هز الذيل السعيدة تلك. يستحق كل سنت. خيارنا الأول في كل مرة.",
    "\"The pickup and drop-off service made everything so easy. Luna was\n                            collected from our door in a pristine, air-conditioned van, arrived home safe and calm.\n                            Perfect for busy parents. We used the Day Stay a few times a week while at work — highly\n                            recommend for other working pet parents!\"": "جعلت خدمة النقل من وإلى الباب كل شيء سهلاً للغاية. تم جمع لونا من بابنا في عربة نقل نظيفة ومكيفة، وعادت إلى المنزل آمنة وهادئة. مثالي للآباء المشغولين. لقد استخدمنا الإقامة النهارية عدة مرات في الأسبوع أثناء وجودنا في العمل — نوصي به بشدة للآباء العاملين الآخرين للحيوانات الأليفة!",
    "\"Honestly the best thing that's happened to our dog since we adopted him.\n                            Max now gets excited when he sees the Loving Homes van arrive — that says everything. The\n                            forest walks are his absolute favourite. Thank you to Daniel and the whole team for making\n                            him feel so at home.\"": "بصراحة أفضل شيء حدث لكلبنا منذ أن تبنيناه. ماكس الآن يتحمس عندما يرى وصول عربة منازل محبة — هذا يقول كل شيء. المشي في الغابة هو المفضل لديه على الإطلاق. شكرا لدانيال والفريق بأكمله لجعله يشعر وكأنه في منزله.",
    "Biscuit, Golden Retriever": "بسكويت، جولدن ريتريفر",
    "Premium Package": "باقة فاخرة",
    "Mochi, Toy Poodle": "موتشي، توي بودل",
    "Classic Package": "باقة كلاسيكية",
    "Rocky, Border Collie": "روكي، بوردر كولي",
    "Custom Package": "باقة مخصصة",
    "Duke, Labrador Retriever": "دوك، لابرادور ريتريفر",
    "Luna, Shih Tzu": "لونا، شيه تزو",
    "Day Stay Package": "باقة إقامة نهارية",
    "Max, Mixed Breed Rescue": "ماكس، سلالة مختلطة تم إنقاذها",
    ">Book Your Dog's Stay<": ">احجز إقامة لكلبك<",
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
