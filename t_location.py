import os

file = 'location.html'

translations = {
    "Find Loving Homes dog hotel in ساي كونغ، هونغ كونغ. Get directions, view transport options, and plan your visit.": "ابحث عن فندق منازل محبة للكلاب في ساي كونغ، هونغ كونغ. احصل على الاتجاهات، واعرض خيارات النقل، وخطط لزيارتك.",
    "Location | Loving Homes Dog Hotel · Hong Kong": "الموقع | فندق منازل محبة للكلاب · هونغ كونغ",
    "Find Us": "اعثر علينا",
    "Our <em>الموقع</em>": "<em>موقعنا</em>",
    "Nestled in the beautiful natural surroundings of Sai Kung, perfectly positioned\n                    for Hong Kong's dog-loving community.": "يقع في المحيط الطبيعي الجميل لساي كونغ، بموقع مثالي لمجتمع محبي الكلاب في هونغ كونغ.",
    "Map showing Loving Homes location in ساي كونغ، هونغ كونغ": "خريطة تظهر موقع منازل محبة في ساي كونغ، هونغ كونغ",
    "Loving Homes Dog Hotel": "فندق منازل محبة للكلاب",
    "12 Hoi Pong Road, Sai Kung<br />New Territories, Hong Kong": "12 طريق هوي بونغ، ساي كونغ<br>الأقاليم الجديدة، هونغ كونغ",
    "Open in Google Maps": "افتح في خرائط جوجل",
    "📍 Address &amp; Contact": "📍 العنوان والاتصال",
    "12 Hoi Pong\n                                    Road, Sai Kung<br />New Territories, Hong Kong SAR": "12 طريق هوي بونغ، ساي كونغ<br>الأقاليم الجديدة، منطقة هونغ كونغ الإدارية الخاصة",
    "WhatsApp us": "راسلنا على واتساب",
    "🕐 Opening Hours": "🕐 ساعات العمل",
    "Monday": "الاثنين",
    "Tuesday": "الثلاثاء",
    "Wednesday": "الأربعاء",
    "Thursday": "الخميس",
    "Friday": "الجمعة",
    "Saturday": "السبت",
    "Sunday": "الأحد",
    "7:00 am – 9:00 pm": "7:00 صباحاً – 9:00 مساءً",
    "8:00 am – 8:00 pm": "8:00 صباحاً – 8:00 مساءً",
    "▲ Today": "▲ اليوم",
    "🩺 Veterinary\n                                on-call available 24/7 for boarding guests": "🩺 يتوفر طبيب بيطري تحت الطلب على مدار الساعة طوال أيام الأسبوع للضيوف المقيمين",
    "🗺️ Nearby Landmarks": "🗺️ معالم قريبة",
    "Sai Kung\n                                    Waterfront Promenade — 5 min walk": "منتزه الواجهة البحرية ساي كونغ — 5 دقائق مشياً",
    "Sai Kung\n                                    Country Park trails — 10 min walk": "مسارات حديقة ساي كونغ الريفية — 10 دقائق مشياً",
    "Sai Kung Bus\n                                    Terminus — 8 min walk": "محطة حافلات ساي كونغ — 8 دقائق مشياً",
    "Private\n                                    parking available on site": "مواقف خاصة للسيارات متوفرة في الموقع",
    "Getting\n                        <em>Here</em>": "الوصول\n                        <em>إلينا</em>",
    "By Bus": "بالحافلة",
    "Routes 1A, 1M from Diamond Hill MTR. Route 92 from Kowloon. 299X\n                                from various New Territories stops.": "المسارات 1A، 1M من محطة مترو 다ياموند هيل. المسار 92 من كولون. 299X من مختلف المحطات في الأقاليم الجديدة.",
    "By Taxi": "بسيارة الأجرة",
    "Green Territories taxis available from Diamond Hill and Choi Hung\n                                MTR stations. Show the driver this address.": "تتوفر سيارات الأجرة الخضراء الخاصة بالأقاليم من محطتي مترو 다ياموند هيل وتشوي هونغ. أرِ السائق هذا العنوان.",
    "By Car": "بالسيارة",
    "Free on-site car parking available for up to 20 vehicles. Follow\n                                Sai Kung Clearwater Bay Road from Kowloon.": "مواقف سيارات مجانية في الموقع تتسع لما يصل إلى 20 مركبة. اتبع طريق ساي كونغ كليرووتر باي من كولون.",
    "Loving Homes Transport": "مواصلات منازل محبة",
    "Use our premium pickup and drop-off service — we come to you!\n                                Available across Hong Kong Island, Kowloon, and NT.": "استخدم خدمة النقل والتوصيل المميزة لدينا — نحن نأتي إليك! متوفرة عبر جزيرة هونغ كونغ، كولون، والأقاليم الجديدة.",
    ">Book Transport with Us<": ">احجز وسيلة نقل معنا<",
    ">Get Directions Help<": ">احصل على مساعدة في الاتجاهات<",
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
