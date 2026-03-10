import os

file = 'index.html'

translations = {
    "Hong Kong's Premier Dog Hotel": "فندق الكلاب الرائد في هونغ كونغ",
    "Where Your Dog <span>Lives</span><br />": "حيث <span>يعيش</span> كلبك<br />",
    "<em>Like Royalty</em>": "<em>كالملوك</em>",
    "Loving Homes is Hong Kong's most trusted luxury dog boarding and wellness retreat — offering\n                    five-star care, tailored packages, and 24/7 veterinary support.": "\"منازل محبة\" هو الملاذ الفاخر الأكثر ثقة في هونغ كونغ لإقامة الكلاب والصحة — نقدم رعاية خمس نجوم، وباقات مصممة خصيصاً، ودعم بيطري على مدار الساعة.",
    ">Explore Packages<": ">استكشف الباقات<",
    ">Book a Stay<": ">احجز إقامة<",
    "Award-Winning Care": "رعاية حائزة على جوائز",
    "24/7 Vet On-Call": "طبيب بيطري متاح 24/7",
    "Daily Photo Updates": "تحديثات يومية بالصور",
    "Door-to-Door Transport": "نقل من وإلى الباب",
    "Scroll": "تمرير",
    "Happy Dogs Hosted": "كلب من ضيوفنا السعداء",
    "Years of Excellence": "سنوات من التميز",
    "Client Satisfaction": "العملاء الراضين",
    "Vet Availability": "توافر الطبيب البيطري",
    "Why Choose Us": "لماذا تختارنا",
    "Unmatched <em>Care &amp; Comfort</em>": "<em>رعاية وراحة</em> لا مثيل لها",
    ">Luxury Suites<": ">أجنحة فاخرة<",
    "Each room is equipped with underfloor heating/cooling, a flat-screen TV,\n                            and premium bedding — because your dog deserves the best.": "تم تجهيز كل غرفة بتدفئة/تبريد أرضي، وتلفزيون بشاشة مسطحة، ومفروشات فاخرة — لأن كلبك يستحق الأفضل.",
    ">24/7 Veterinary Care<": ">رعاية بيطرية 24/7<",
    "A licensed vet is always on call. Peace of mind — day or night — for\n                            both you and your furry family member.": "طبيب بيطري مرخص متاح دائماً. راحة البال — ليلاً أو نهاراً — لك ولأفراد عائلتك ذوي الفراء.",
    ">Premium Grooming<": ">عناية فاخرة<",
    "Our professional grooming salon offers baths, trims, nail care, and\n                            full-day spa treatments tailored to each breed.": "يقدم صالون العناية المحترف لدينا حمامات، وتشذيب، وعناية بالأظافر، وعلاجات سبا ليوم كامل مصممة خصيصاً لكل سلالة.",
    ">Secure Outdoor Meadows<": ">مروج خارجية آمنة<",
    "Beautifully maintained, fully fenced outdoor meadows for safe,\n                            supervised play and exploration under Hong Kong's natural scenery.": "مروج خارجية مصانة بشكل جميل ومسورة بالكامل للعب الآمن والمراقب والاستكشاف تحت المناظر الطبيعية في هونغ كونغ.",
    ">Pickup &amp; Drop-Off<": ">خدمة النقل<",
    "Our comfortable, climate-controlled vehicles provide door-to-door\n                            transport so your pet travels in style and safety.": "توفر مركباتنا المريحة والمكيفة خدمة النقل من الباب إلى الباب حتى يسافر حيوانك الأليف بأناقة وأمان.",
    ">Daily Updates<": ">تحديثات يومية<",
    "Receive photo and video updates every day so you stay connected to your\n                            dog no matter where you are in the world.": "احصل على تحديثات يومية بالصور ومقاطع الفيديو حتى تظل على اتصال بكلبك بغض النظر عن مكان وجودك في العالم.",
    "Our Packages": "باقاتنا",
    "Choose the <em>Perfect Stay</em>": "اختر <em>الإقامة المثالية</em>",
    "From day visits to extended luxury\n                        stays — we have a package for every dog and every lifestyle.": "من الزيارات اليومية إلى الإقامات الفاخرة الممتدة — لدينا باقة لكل كلب ولكل أسلوب حياة.",
    "⭐ Most Popular": "⭐ الأكثر شعبية",
    ">Premium<": ">الباقة الفاخرة<",
    "The ultimate luxury experience": "تجربة الرفاهية المطلقة",
    "4 walks / activities daily": "4 نزهات / أنشطة يومياً",
    "Private grass lawn access": "دخول إلى حديقة عشبية خاصة",
    "Daily photos &amp; updates": "صور وتحديثات يومية",
    "Personalised rewards system": "نظام مكافآت مخصص",
    "Priority vet access": "أولوية الوصول للطبيب البيطري",
    ">Learn More<": ">اعرف المزيد<",
    ">Classic<": ">الباقة الكلاسيكية<",
    "Comfort &amp; care essentials": "أساسيات الراحة والرعاية",
    "3 walks / activities daily": "3 نزهات / أنشطة يومياً",
    "Indoor play area": "منطقة لعب داخلية",
    "Relaxation lounge": "صالة استرخاء",
    "Grooming &amp; hygiene session": "جلسة عناية ونظافة",
    ">Day Stay<": ">إقامة نهارية<",
    "The perfect daytime retreat": "الملاذ النهاري المثالي",
    "2 walks daily": "نزهتان يومياً",
    "Outdoor play area": "منطقة لعب خارجية",
    "Agility fitness trail": "مسار لياقة ورشاقة",
    "Sandpit digging fun": "متعة الحفر في حفرة الرمل",
    "Need something special? ": "هل تحتاج إلى شيء خاص؟ ",
    "Contact us for custom packages": "اتصل بنا للحصول على باقات مخصصة",
    "tailored to your dog's unique needs.": "مصممة خصيصاً لتلبية احتياجات كلبك الفريدة.",
    "Happy Clients": "عملاء سعداء",
    "What <em>Pet Parents</em> Say": "ماذا يقول <em>آباء الحيوانات الأليفة</em>",
    "\"Loving Homes is the best decision we ever made for our golden\n                            retriever Biscuit. The team treated him like their own. The daily photos were adorable!\"": "\"منازل محبة هو أفضل قرار اتخذناه على الإطلاق لكلبنا الغولدن ريتريفر بسكويت. عامل الفريق الكلب وكأنه كلبهم. الصور اليومية كانت رائعة!\"",
    "Owner of Biscuit · Golden Retriever": "مالكة بسكويت · غولدن ريتريفر",
    "\"The premium package is worth every cent. Mochi came home\n                            happy, well-groomed, and clearly had the time of her life in the meadows!\"": "\"الباقة الفاخرة تستحق كل قرش. عادت موتشي إلى المنزل سعيدة، وبمظهر حسن، ومن الواضح أنها قضت وقت حياتها في المروج!\"",
    "Owner of Mochi · Poodle": "مالك موتشي · بودل",
    "\"Knowing there's a vet available 24/7 gives incredible peace of\n                            mind. Our anxious rescue dog Rocky has never been so relaxed at boarding!\"": "\"معرفة أن هناك طبيب بيطري متاح على مدار 24 ساعة طوال أيام الأسبوع يمنح راحة بال لا تصدق. كلبنا الأنقاذ القلق روكي لم يكن مرتاحاً هكذا من قبل في مكان إقامة!\"",
    "Owner of Rocky · Mixed Breed": "مالكة روكي · سلالة مختلطة",
    "Read All Reviews &rarr;": "قراءة جميع التقييمات &larr;",
    "Ready to Give Your Dog a <em style=\"color:var(--clr-gold);\">Dream Holiday?</em>": "هل أنت مستعد لمنح كلبك <em style=\"color:var(--clr-gold);\">عطلة الأحلام؟</em>",
    "Join thousands of Hong Kong pet parents who trust Loving Homes with their most precious family\n                        members.": "انضم إلى آلاف أصحاب الحيوانات الأليفة في هونغ كونغ الذين يثقون في \"منازل محبة\" لرعاية أغلى أفراد عائلاتهم.",
    ">Book a Stay Today<": ">احجز إقامة اليوم<",
    ">Learn About Us<": ">تعرف علينا<"
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
