import os

file = 'services.html'

translations = {
    "Discover all services at Loving Homes — grooming, veterinary care, transport, pet monitoring, and custom packages for dogs in Hong Kong.": "اكتشف جميع الخدمات في منازل محبة — العناية، الرعاية البيطرية، النقل، مراقبة الحيوانات الأليفة، وباقات مخصصة للكلاب في هونغ كونغ.",
    "Services | Loving Homes Dog Hotel · Hong Kong": "الخدمات | فندق منازل محبة للكلاب · هونغ كونغ",
    "Everything Your Dog Needs": "كل ما يحتاجه كلبك",
    "Our <em>الخدمات</em>": "<em>خدماتنا</em>",
    "Comprehensive, professional services designed to keep your dog healthy, happy,\n                    and pampered — from nose to tail.": "خدمات شاملة واحترافية مصممة للحفاظ على صحة كلبك وسعادته وتدليله — من الأنف إلى الذيل.",
    "What We Offer": "ماذا نقدم",
    "Complete <em>Dog Care</em>": "<em>رعاية شاملة</em> للكلاب",
    "Luxury Boarding": "إقامة فاخرة",
    "Premium overnight and extended stays in our beautifully\n                                appointed suites. Your dog sleeps in comfort with 24/7 monitoring.": "إقامات ليلية وممتدة فاخرة في أجنحتنا المجهزة بشكل جميل. ينام كلبك براحة مع مراقبة على مدار 24/7.",
    "Individual climate-controlled suites": "أجنحة فردية يمكن التحكم في مناخها",
    "Premium orthopedic bedding": "أسرّة طبية فاخرة",
    "TV and ambient audio": "تلفزيون وصوت محيطي",
    "24/7 live CCTV access for parents": "وصول مباشر لكاميرات المراقبة على مدار 24/7 للآباء",
    "Grooming &amp; Spa": "عناية وسبا",
    "Our boutique grooming salon offers world-class styling,\n                                bathing, and wellness treatments for all breeds and coat types.": "يقدم صالون العناية الخاص بنا تصفيفاً واستحماماً وعلاجات صحية ذات مستوى عالمي لجميع السلالات وأنواع المعاطف.",
    "Breed-specific cuts &amp; styling": "قصات وتصفيفات خاصة بالسلالة",
    "Aromatherapy bath treatments": "علاجات الاستحمام بالروائح",
    "Nail trimming, ear &amp; dental care": "تقليم الأظافر والعناية بالأذن والأسنان",
    "Blueberry facial &amp; paw massage": "ماسك التوت الأزرق للوجه وتدليك الكفوف",
    "Veterinary Services": "خدمات بيطرية",
    "A licensed vet is available around the clock. From health\n                                checks to urgent care, your dog's medical needs are always covered.": "يتوفر طبيب بيطري مرخص على مدار الساعة. من الفحوصات الصحية إلى الرعاية العاجلة، يتم تلبية الاحتياجات الطبية لكلبك دائماً.",
    "24/7 on-call licensed veterinarian": "طبيب بيطري مرخص متاح على مدار 24/7",
    "Daily health observation reports": "تقارير مراقبة صحية يومية",
    "Medication administration": "إعطاء الأدوية",
    "Emergency care coordination": "تنسيق رعاية الطوارئ",
    "Transport Service": "خدمة النقل",
    "Comfortable, climate-controlled door-to-door pickup and\n                                drop-off across the Hong Kong area, so your dog travels safely and stress-free.": "خدمة توصيل مريحة ومكيفة من الباب إلى الباب عبر منطقة هونغ كونغ، لكي يسافر كلبك بأمان وبدون أي توتر.",
    "Air-conditioned, dog-safe vehicles": "مركبات مكيفة وآمنة للكلاب",
    "GPS-tracked journeys": "رحلات متتبعة بنظام تحديد المواقع GPS",
    "Experienced, trained drivers": "سائقون ذوو خبرة ومدربون",
    "Flexible scheduling": "جدولة مرنة",
    "Pet Monitoring": "مراقبة الحيوانات الأليفة",
    "Stay connected with your dog through our daily photo and video\n                                updates, and live camera access to suite areas — peace of mind from anywhere in the\n                                world.": "ابقَ على اتصال بكلبك من خلال التحديثات اليومية للصور ومقاطع الفيديو، والوصول المباشر للكاميرا إلى مناطق الأجنحة — راحة البال من أي مكان في العالم.",
    "Daily photo &amp; video reports": "تقارير يومية بالصور ومقاطع الفيديو",
    "Meal and activity logs": "سجلات الوجبات والأنشطة",
    "Behaviour notes from carers": "ملاحظات السلوك من مقدمي الرعاية",
    "Instant messaging with your carer": "مراسلة فورية مع مقدم الرعاية الخاص بك",
    "Forest Walks &amp; Activities": "مشيات في الغابة وأنشطة",
    "Supervised forest walks, meadow play, agility trails and\n                                enrichment activities keep every dog physically active and mentally stimulated\n                                throughout their stay.": "نزهات غابات تحت الإشراف، لعب في المروج، مسارات رشاقة وأنشطة إثرائية للحفاظ على كل كلب نشطاً بدنياً ومحفزاً عقلياً طوال إقامته.",
    "Daily supervised outdoor walks": "مشيات خارجية يومية تحت الإشراف",
    "Nature trail exploration": "استكشاف مسارات الطبيعة",
    "Agility and fitness courses": "دورات الرشاقة واللياقة البدنية",
    "Enrichment and scent games": "ألعاب الإثراء والشم",
    "Simple &amp; Easy": "بسيط وسهل",
    "How to <em>Book</em>": "كيفية <em>الحجز</em>",
    "Getting your dog booked in at Loving\n                        Homes takes less than 5 minutes.": "حجز مكان لكلبك في منازل محبة يستغرق أقل من 5 دقائق.",
    "Choose a Package": "اختر باقة",
    "Browse our Premium, Classic or Day Stay packages and find the perfect fit\n                            for your dog's needs and lifestyle.": "تصفح باقاتنا الفاخرة أو الكلاسيكية أو باقات الإقامة النهارية واعثر على ما يناسب احتياجات كلبك وأسلوب حياته تماماً.",
    "Reach out via our contact form, phone, or WhatsApp to check availability\n                            and discuss your dog's specific requirements.": "تواصل معنا عبر نموذج الاتصال الخاص بنا، أو الهاتف أو واتساب للتحقق من التوفر ومناقشة المتطلبات الخاصة لكلبك.",
    "Confirm Your Stay": "تأكيد الإقامة",
    "Receive a personalised quote, confirm your booking, and arrange transport\n                            or drop-off details with our team.": "احصل على عرض أسعار مخصص، وأكد حجزك، وقم بترتيب تفاصيل النقل أو النزول مع فريقنا.",
    "Relax &amp; Enjoy": "استرخ واستمتع",
    "Your dog checks in and starts enjoying their luxury stay while you receive\n                            daily updates from our care team.": "يسجل كلبك الدخول ويبدأ في الاستمتاع بإقامته الفاخرة بينما تتلقى أنت تحديثات يومية من فريق الرعاية لدينا.",
    ">See Our Packages<": ">شاهد باقاتنا<",
    ">Get in Touch<": ">تواصل معنا<"
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
