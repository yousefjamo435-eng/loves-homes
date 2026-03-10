import os

file = 'packages.html'

translations = {
    "View Loving Homes' boarding packages — Premium, Classic, and Day Stay — plus custom options for dogs with special requirements in Hong Kong.": "استعرض باقات إقامة منازل محبة — الفاخرة، والكلاسيكية، والإقامة النهارية — بالإضافة إلى خيارات مخصصة للكلاب ذات المتطلبات الخاصة في هونغ كونغ.",
    "Packages | Loving Homes Dog Hotel · Hong Kong": "الباقات | فندق منازل محبة للكلاب · هونغ كونغ",
    "Tailored Stays": "إقامات مصممة خصيصاً",
    "Choose Your <em>Package</em>": "اختر <em>باقتك</em>",
    "From day adventures to extended luxury stays — every package is designed to\n                    give your dog the holiday they deserve.": "من مغامرات اليوم الواحد إلى الإقامات الفاخرة الممتدة — تم تصميم كل باقة لمنح كلبك العطلة التي يستحقها.",
    "What's Included": "ما تتضمنه الباقات",
    "Our <em>الباقات</em>": "<em>باقاتنا</em>",
    ">Classic<": ">الباقة الكلاسيكية<",
    "Comfort &amp; care essentials": "أساسيات الراحة والرعاية",
    "Daily Activities": "الأنشطة اليومية",
    "3 walks / activities per day": "3 نزهات / أنشطة يومياً",
    "Indoor play area access": "دخول إلى منطقة اللعب الداخلية",
    "Dedicated relaxation lounge": "في صالة استرخاء مخصصة",
    "Wellness &amp; Grooming": "الصحة والعناية",
    "1 grooming &amp; hygiene session": "جلسة عناية ونظافة واحدة",
    "Daily health check": "فحص طبي يومي",
    "Updates": "تحديثات",
    "Every-other-day photo updates": "تحديثات بالصور كل يومين",
    ">Book\n                                Classic<": ">احجز الباقة الكلاسيكية<",
    "⭐ Most Popular": "⭐ الأكثر شعبية",
    ">Premium<": ">الباقة الفاخرة<",
    "The ultimate luxury experience": "تجربة الرفاهية المطلقة",
    "4 walks / activities per day": "4 نزهات / أنشطة يومياً",
    "Private grass lawn access": "دخول إلى حديقة عشبية خاصة",
    "Priority activity scheduling": "أولوية في جدولة الأنشطة",
    "Updates &amp; Communication": "التحديثات والتواصل",
    "Daily photos &amp; videos": "صور ومقاطع فيديو يومية",
    "Live camera access": "وصول مباشر للكاميرا",
    "Rewards &amp; Extras": "المكافآت والإضافات",
    "Personalised rewards system": "نظام مكافآت مخصص",
    "Treats agreed with owner": "وجبات خفيفة متفق عليها مع المالك",
    "Priority vet access": "أولوية الوصول للطبيب البيطري",
    ">Book\n                                Premium<": ">احجز الباقة الفاخرة<",
    ">Day Stay<": ">إقامة نهارية<",
    "The perfect daytime retreat": "الملاذ النهاري المثالي",
    "2 walks per day": "نزهتان يومياً",
    "Outdoor play area access": "دخول إلى منطقة اللعب الخارجية",
    "Agility &amp; fitness trail": "مسار لياقة ورشاقة",
    "Sand digging pit": "حفرة الحفر الرملية",
    "Suitable For": "مناسبة لـ",
    "7am–7pm daytime visits": "زيارات نهارية من 7 صباحاً إلى 7 مساءً",
    "Working pet parents": "آباء الحيوانات الأليفة العاملين",
    ">Book Day\n                                Stay<": ">احجز إقامة نهارية<",
    "Side-by-Side": "جنباً إلى جنب",
    "Package <em>Comparison</em>": "<em>مقارنة</em> الباقات",
    "Feature": "الميزة",
    "Day Stay ☀️": "إقامة نهارية ☀️",
    "Classic 🎖️": "كلاسيكية 🎖️",
    "Premium 👑": "فاخرة 👑",
    "Daily Walks": "نزهات يومية",
    "Outdoor Play Area": "منطقة لعب خارجية",
    "Private Lawn": "حديقة خاصة",
    "Indoor Play Barn": "حظيرة لعب داخلية",
    "Grooming Session": "جلسة عناية",
    "Agility Trail": "مسار الرشاقة",
    "Daily Photo Updates": "تحديثات يومية بالصور",
    "Every 2 days": "كل يومين",
    "Daily ✓": "يومياً ✓",
    "Live Camera Access": "وصول مباشر للكاميرا",
    "Personalised Rewards": "مكافآت مخصصة",
    "Priority Vet Access": "أولوية وصول للطبيب البيطري",
    "Overnight Stay": "إقامة ليلية",
    "Need Something <em style=\"color:var(--clr-gold);\">Bespoke?</em>": "هل تحتاج شيئاً <em style=\"color:var(--clr-gold);\">مخصصاً بالكامل؟</em>",
    "We offer fully customised packages for dogs with special requirements, longer stays, dietary\n                        needs, behavioural considerations, or anything in between. Every dog is unique — and we treat\n                        them that way.": "نحن نقدم باقات مخصصة بالكامل للكلاب التي لديها متطلبات خاصة، أو إقامات أطول، أو احتياجات غذائية، أو اعتبارات سلوكية، أو أي شيء بين ذلك. كل كلب فريد من نوعه — ونحن نعاملهم على هذا الأساس.",
    "🐶 Special dietary meals": "🐶 وجبات غذائية خاصة",
    "💊 Complex medication routines": "💊 إجراءات الأدوية المعقدة",
    "🏥 Post-surgery recovery care": "🏥 رعاية التعافي بعد الجراحة",
    "🐕 Senior dog programmes": "🐕 برامج الكلاب الكبيرة في السن",
    "📅 Extended long-term stays": "📅 إقامات طويلة الأمد ممتدة",
    ">Discuss a Custom Package<": ">ناقش باقة مخصصة<"
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
