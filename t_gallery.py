import os

file = 'gallery.html'

translations = {
    "Browse the Loving Homes photo gallery — see our facilities, happy dogs, outdoor meadows, grooming salon and more in Hong Kong.": "تصفح معرض صور منازل محبة — شاهد مرافقنا، والكلاب السعيدة، والمروج الخارجية، وصالون العناية والمزيد في هونغ كونغ.",
    "Gallery | Loving Homes Dog Hotel · Hong Kong": "المعرض | فندق منازل محبة للكلاب · هونغ كونغ",
    "Life at Loving Homes": "الحياة في منازل محبة",
    "Our <em>المعرض</em>": "<em>معرضنا</em>",
    "A glimpse into the wonderful world of our canine guests — happy, active, and\n                    living their best lives.": "لمحة عن العالم الرائع لضيوفنا من الكلاب — سعداء ونشطون ويعيشون أفضل أيام حياتهم.",
    "Moments We\n                        <em>Cherish</em>": "لحظات\n                        <em>نعتز بها</em>",
    "Gallery filter": "تصفية المعرض",
    ">All<": ">الكل<",
    ">Outdoor<": ">خارجي<",
    ">Grooming<": ">العناية<",
    ">Suites<": ">أجنحة<",
    ">Activities<": ">أنشطة<",
    ">Team<": ">الفريق<",
    "<strong>Sunny Meadows</strong>Supervised outdoor playtime in our\n                            secure green meadows": "<strong>مروج مشمسة</strong>وقت لعب خارجي مراقب في مروجنا الخضراء الآمنة",
    "<strong>Luxury Suite</strong>Cosy premium suite with underfloor\n                            heating and TV": "<strong>جناح فاخر</strong>جناح ممتاز مريح مع تدفئة أرضية وتلفزيون",
    "<strong>Grooming Salon</strong>Professional spa treatments for all\n                            breeds": "<strong>صالون عناية</strong>علاجات سبا احترافية لجميع السلالات",
    "<strong>Indoor Play Barn</strong>Enrichment and fun in the indoor\n                            play area": "<strong>حظيرة اللعب الداخلية</strong>إثراء ومتعة في منطقة اللعب الداخلية",
    "<strong>Forest Walk</strong>Adventures through the beautiful Sai Kung\n                            trails": "<strong>مشية الغابة</strong>مغامرات عبر مسارات ساي كونغ الجميلة",
    "<strong>Veterinary Care</strong>Our 24/7 vet team ready for every\n                            need": "<strong>الرعاية البيطرية</strong>فريقنا البيطري على مدار 24/7 جاهز لكل احتياج",
    "<strong>Sand Digging Pit</strong>Everyone's favourite enrichment\n                            activity": "<strong>حفرة الرمل</strong>نشاط الإثراء المفضل للجميع",
    "<strong>Agility Trail</strong>Keeping every dog fit and active every\n                            day": "<strong>مسار الرشاقة</strong>الحفاظ على كل كلب لائقاً ونشطاً كل يوم",
    "<strong>In-Suite TV</strong>Nature programmes to keep guests calm and\n                            entertained": "<strong>تلفزيون في الجناح</strong>برامج طبيعية لإبقاء الضيوف هادئين ومستمتعين",
    "<strong>Spa Bath</strong>Aromatherapy bath and blowdry treatments": "<strong>حمام سبا</strong>علاجات حمام بالروائح وتجفيف",
    "<strong>Our Amazing Team</strong>30+ dedicated care specialists\n                            committed to your dog": "<strong>فريقنا الرائع</strong>أكثر من 30 متخصصاً في الرعاية مكرسون لكلبك",
    "<strong>Private Lawn</strong>Exclusive grass area for premium guests": "<strong>حديقة خاصة</strong>منطقة عشبية حصرية للضيوف المميزين",
    "See daily snaps on our\n                        social media — follow us for adorable updates!": "شاهد اللقطات اليومية على وسائل التواصل الاجتماعي الخاصة بنا — تابعنا للحصول على تحديثات رائعة!",
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
