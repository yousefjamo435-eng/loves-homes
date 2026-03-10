import os

file = 'facilities.html'

translations = {
    "Explore Loving Homes' world-class facilities — luxury suites, grooming salon, outdoor meadows, indoor play area, forest walks and more.": "استكشف مرافق منازل محبة ذات المستوى العالمي - الأجنحة الفاخرة، صالون العناية، المروج الخارجية، منطقة اللعب الداخلية، نزهات الغابات والمزيد.",
    "Facilities | Loving Homes Dog Hotel · Hong Kong": "المرافق | فندق منازل محبة للكلاب · هونغ كونغ",
    "World-Class Amenities": "وسائل راحة عالمية المستوى",
    "Our <em>المرافق</em>": "<em>مرافقنا</em>",
    "Purpose-built for canine comfort, safety, and joy — every space at Loving Homes\n                    is designed with your dog in mind.": "مبنية خصيصاً لراحة الكلاب وسلامتها وسعادتها - تم تصميم كل مساحة في منازل محبة مع وضع كلبك في الاعتبار.",
    "Accommodation": "الإقامة",
    "Luxury <em>Suites</em>": "<em>أجنحة</em> فاخرة",
    "Our spacious suites are designed to feel like home. Each room features premium bedding, a\n                            relaxation zone, and state-of-the-art climate control — so your dog is always perfectly\n                            comfortable.": "تم تصميم أجنحتنا الواسعة لتشعر وكأنها في المنزل. تتميز كل غرفة بأسرّة فاخرة، ومنطقة للاسترخاء، ونظام تحكم في المناخ على أحدث طراز — لذلك يشعر كلبك بالراحة التامة دائماً.",
    "Underfloor radiant heating and cooling system": "نظام تدفئة وتبريد إشعاعي تحت الأرضية",
    "Flat-screen TV with calming nature programmes": "تلفزيون بشاشة مسطحة مع برامج طبيعية مهدئة",
    "Premium orthopedic mattresses and blankets": "مراتب وبطانيات طبية فاخرة",
    "Individual CCTV monitoring 24/7": "مراقبة فردية بكاميرات المراقبة على مدار الساعة",
    "Personalised name plaques and décor": "لوحات أسماء وديكورات مخصصة",
    "Beauty &amp; Wellness": "الجمال والرفاهية",
    "Professional <em>Grooming Salon</em>": "<em>صالون عناية</em> محترف",
    "Our boutique grooming salon is equipped with professional-grade tools and operated by\n                            certified international groomers. We offer everything from quick baths to full\n                            breed-standard styling.": "صالون العناية الخاص بنا مجهز بأدوات احترافية ويديره خبراء عناية دوليون معتمدون. نحن نقدم كل شيء بدءاً من الحمامات السريعة وحتى التصفيف الكامل حسب معايير السلالة.",
    "Full bath, dry, and style sessions": "جلسات استحمام وتجفيف وتصفيف كاملة",
    "Breed-specific cuts and trim": "قص وتشذيب خاص بالسلالة",
    "Nail trimming and ear cleaning": "تقليم الأظافر وتنظيف الأذنين",
    "Aromatherapy and de-stress treatments": "علاجات بالروائح وإزالة التوتر",
    "Dental hygiene services": "خدمات نظافة الأسنان",
    "Outdoor Spaces": "المساحات الخارجية",
    "Secure <em>Outdoor Meadows</em>": "<em>مروج خارجية</em> آمنة",
    "Set against the stunning natural backdrop of Sai Kung, our sprawling outdoor meadows provide\n                            safe, supervised freedom for dogs to run, explore, and socialise.": "على خلفية المناظر الطبيعية الخلابة في ساي كونغ، توفر مروجنا الخارجية المترامية الأطراف حرية آمنة ومراقبة للكلاب للجري والاستكشاف والتواصل الاجتماعي.",
    "Fully enclosed, double-gated perimeter": "محيط مغلق بالكامل ومزدوج البوابات",
    "Natural grass and shaded rest areas": "عشب طبيعي ومناطق استراحة مظللة",
    "Private lawn sections for shy or anxious dogs": "أقسام عشبية خاصة للكلاب الخجولة أو القلقة",
    "Agility and fitness trail equipment": "معدات مسار الرشاقة واللياقة البدنية",
    "Sand digging pit for enrichment": "حفرة رملية للحفر من أجل الإثراء",
    "Indoor Fun": "متعة داخلية",
    "Indoor <em>Play Barn</em>": "<em>حظيرة لعب</em> داخلية",
    "Our climate-controlled indoor play barn is the perfect all-weather destination. Packed with\n                            stimulating toys, tunnels, and obstacles, it's a hive of activity and joy every day.": "حظيرة اللعب الداخلية التي يمكن التحكم في مناخها هي الوجهة المثالية لجميع الأحوال الجوية. مليئة بالألعاب المحفزة، الأنفاق، والعقبات، إنها خلية من النشاط والفرح كل يوم.",
    "Tunnel systems and soft-play zones": "أنظمة أنفاق ومناطق لعب لينة",
    "Puzzle feeders and enrichment toys": "ألعاب إطعام الألغاز وألعاب الإثراء",
    "Dog-safe padded flooring throughout": "أرضيات مبطنة آمنة للكلاب في كل مكان",
    "Supervised socialisation groups": "مجموعات التنشئة الاجتماعية الخاضعة للإشراف",
    "Relaxation room with calming music": "غرفة استرخاء مع موسيقى مهدئة",
    "Adventure Activity": "نشاط المغامرة",
    "Forest <em>Walks &amp; Trails</em>": "<em>نزهات ومسارات</em> الغابة",
    "Sai Kung's breathtaking countryside is right on our doorstep. Our supervised forest walk\n                            programme takes dogs on sensory-rich adventures through nature — promoting mental and\n                            physical wellbeing.": "ريف ساي كونغ المتنفس يقع على عتبة بابنا. يأخذ برنامجنا المراقب لمشيات الغابة الكلاب في مغامرات غنية بالحواس عبر الطبيعة — مما يعزز الرفاهية العقلية والبدنية.",
    "Fully supervised by certified handlers": "إشراف كامل من قبل معالجين معتمدين",
    "Multiple trail lengths for all fitness levels": "أطوال مسارات متعددة لجميع مستويات اللياقة البدنية",
    "Insurance covered and safety briefed": "مشمول بالتأمين مع إحاطة السلامة",
    "Nature scent and enrichment stops": "رائحة الطبيعة ومحطات الإثراء",
    "And More…": "والمزيد...",
    "All <em>Amenities</em> at a Glance": "جميع <em>وسائل الراحة</em> في لمحة",
    "Pickup &amp; Drop-Off Transport": "نقل من وإلى الباب",
    "24/7 Veterinary On-Call": "طبيب بيطري متاح على مدار 24/7",
    "Pet Monitoring\n                            Cameras": "كاميرات\n                            مراقبة للحيوانات الأليفة",
    "Daily Photo &amp; Video\n                            Updates": "تحديثات يومية\n                            بالصور والفيديو",
    "Custom Meal\n                            Preparation": "تجهيز وجبات\n                            مخصصة",
    "Medication\n                            Administration": "إعطاء\n                            الأدوية",
    "Fitness &amp; Agility\n                            Trail": "مسار لياقة ورشاقة",
    "Sand Digging Pit": "حفرة الحفر الرملية",
    ">Book a Facility Tour<": ">احجز جولة في المنشأة<"
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
