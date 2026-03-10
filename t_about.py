import os

file = 'about.html'

translations = {
    "Learn about Loving Homes — Hong Kong's most trusted luxury dog hotel. Our story, mission, values and dedicated team.": "تعرف على منازل محبة — فندق الكلاب الفاخر الأكثر ثقة في هونغ كونغ. قصتنا، مهمتنا، قيمنا وفريقنا المتفاني.",
    "About Us | Loving Homes Dog Hotel · Hong Kong": "من نحن | فندق منازل محبة للكلاب · هونغ كونغ",
    "Our Story": "قصتنا",
    "About <em>Loving Homes</em>": "عن <em>منازل محبة</em>",
    "A family-founded dog hotel built on love, expertise, and an uncompromising\n                    commitment to animal welfare.": "فندق للكلاب تأسس عائلياً مبني على الحب والخبرة والتزام لا هوادة فيه برعاية الحيوان.",
    "Who We Are": "من نحن",
    "Founded on <em>Passion</em>": "تأسسنا بـ <em>شغف</em>",
    "Loving Homes was founded in 2017 by a team of dog lovers and certified animal care\n                            professionals in the heart of Hong Kong. Frustrated by impersonal, cage-based kennels, our\n                            founders envisioned a place where dogs are truly at home — surrounded by warmth,\n                            stimulation, and expert care.": "تأسست منازل محبة في عام 2017 من قبل فريق من محبي الكلاب والمحترفين المعتمدين في رعاية الحيوان في قلب هونغ كونغ. انزعج مؤسسونا من بيوت الكلاب القائمة على الأقفاص غير الشخصية، وتخيلوا مكاناً تشعر فيه الكلاب وكأنها في منزلها حقاً — محاطة بالدفء والتحفيز والرعاية المتخصصة.",
    "Today, Loving Homes is recognised as Hong Kong's premier luxury dog hotel, hosting thousands\n                            of dogs each year across our Sai Kung facility. We combine five-star hospitality with\n                            professional animal care to deliver a truly unique experience.": "اليوم، تُعرف منازل محبة بأنها فندق الكلاب الفاخر الرئيسي في هونغ كونغ، حيث تستضيف آلاف الكلاب كل عام في منشأتنا في ساي كونغ. نحن نجمع بين ضيافة الخمس نجوم والرعاية الحيوانية الاحترافية لتقديم تجربة فريدة حقاً.",
    "HKSPCA Certified": "معتمد من HKSPCA",
    "Licensed Veterinary Partner": "شريك بيطري مرخص",
    "Eco-Friendly Practices": "ممارسات صديقة للبيئة",
    "What We Stand For": "مبادئنا",
    "Our Core <em>Values</em>": "<em>قيمنا</em> الأساسية",
    "Love &amp; Empathy": "الحب والتعاطف",
    "Every dog is treated as a cherished family member — not a number. We\n                            invest emotionally in every guest's wellbeing.": "يُعامل كل كلب كفرد عزيز من العائلة — وليس رقماً. نحن نستثمر عاطفياً في رفاهية كل ضيف.",
    "Professional Expertise": "الخبرات المهنية",
    "Our staff hold internationally recognised certifications in animal\n                            behaviour, nutrition, and first aid.": "يحمل موظفونا شهادات معترف بها دولياً في سلوك الحيوان، والتغذية، والإسعافات الأولية.",
    "Safety First": "السلامة أولاً",
    "From secure meadows to 24/7 monitoring, we maintain the highest safety\n                            standards to protect every dog in our care.": "من المروج الآمنة إلى المراقبة على مدار الساعة، نحافظ على أعلى معايير السلامة لحماية كل كلب في رعايتنا.",
    "Transparency": "الشفافية",
    "We believe in open communication — daily photo updates, health reports,\n                            and always being reachable by parents.": "نحن نؤمن بالتواصل المفتوح — تحديثات يومية بالصور، تقارير صحية، وإمكانية الوصول إلينا دائماً.",
    "Our Journey": "رحلتنا",
    "Milestones &amp;<br /><em>Growth</em>": "معالم مهمة و<br /><em>نمو</em>",
    "From a small home-boarding service to Hong Kong's most awarded dog hotel — here's how we've\n                            grown while keeping love at the centre of everything.": "من خدمة إقامة منزلية صغيرة إلى فندق الكلاب الأكثر حصولاً على جوائز في هونغ كونغ — إليك كيف نَمَوْنا مع الحفاظ على الحب في مركز اهتمامنا.",
    ">Founded<": ">التأسيس<",
    "Loving Homes opens its doors in Sai Kung with 10 suites and a\n                                    small, passionate team of 5.": "فتحت منازل محبة أبوابها في ساي كونغ بـ 10 أجنحة وفريق صغير وشغوف مكون من 5 أفراد.",
    "Vet Partnership": "شراكة بيطرية",
    "Partnered with a licensed HK veterinary clinic to offer 24/7\n                                    on-call medical support.": "عقدنا شراكة مع عيادة بيطرية مرخصة في هونغ كونغ لتقديم دعم طبي عند الطلب على مدار الساعة.",
    "Expansion &amp; New Facilities": "توسعة ومرافق جديدة",
    "Added the grooming salon, forest walk programme, outdoor\n                                    meadows, and pickup/drop-off service.": "تمت إضافة صالون العناية، وبرنامج المشي في الغابة، والمروج الخارجية، وخدمة النقل.",
    "HKSPCA Recognition": "تقدير من جمعية HKSPCA",
    "Recognised by the Hong Kong SPCA for outstanding animal care\n                                    standards and welfare practices.": "الاعتراف بنا من قبل جمعية SPCA في هونغ كونغ لمعايير رعاية الحيوان المتميزة وممارسات الرفاهية.",
    "2,500+ Happy Dogs &amp; Counting": "أكثر من 2,500 كلب سعيد والعدد في ازدياد",
    "Now serving over 2,500 dogs annually with a team of 30\n                                    dedicated care specialists.": "نخدم الآن أكثر من 2,500 كلب سنوياً مع فريق من 30 متخصصاً في الرعاية.",
    "The People Behind the Paws": "الأشخاص الذين يقفون وراء الكواليس",
    "Meet Our <em>Team</em>": "تعرف على <em>فريقنا</em>",
    "Dr. Michelle Chan": "د. ميشيل تشان",
    "Founder &amp; Head of Welfare": "المؤسسة ورئيسة الرفاهية",
    "A lifelong animal advocate with 15 years in veterinary nursing. Michelle's\n                            vision shaped the Loving Homes philosophy.": "مدافعة عن الحيوانات مدى الحياة بخبرة 15 عاماً في التمريض البيطري. شكلت رؤية ميشيل فلسفة منازل محبة.",
    "Kevin Lam": "كيفن لام",
    "Chief Veterinary Officer": "كبير الأطباء البيطريين",
    "Registered vet with expertise in behavioural medicine. Kevin leads our 24/7\n                            health monitoring programme.": "طبيب بيطري مسجل ذو خبرة في الطب السلوكي. يقود كيفن برنامج المراقبة الصحية لدينا على مدار 24/7.",
    "Sophie Wong": "صوفي وونغ",
    "Lead Grooming Specialist": "أخصائية العناية الرئيسية",
    "International grooming champion trained in Seoul, London, and Sydney. Sophie\n                            brings world-class style to our salon.": "بطلة عالمية مدربة في سيول ولندن وسيدني. تجلب صوفي أسلوباً دولياً إلى صالون العناية الخاص بنا.",
    "Daniel Ng": "دانيال نج",
    "Activities &amp; Training Lead": "قائد الأنشطة والتدريب",
    "Certified canine behaviourist who designs our enrichment programmes. Every\n                            walk is an adventure with Daniel!": "خبير معتمد في سلوك الكلاب ومصمم لبرامج الإثراء. كل نزهة هي مغامرة مع دانيال!",
    "Come Meet the <em style=\"color:var(--clr-gold);\">Loving Homes</em> Family": "تعال وتعرف على عائلة <em style=\"color:var(--clr-gold);\">منازل محبة</em>",
    "Schedule a tour of our facility or simply reach out — we'd love to welcome you and your dog.": "حدد موعداً لجولة في منشأتنا أو ببساطة تواصل معنا — نود الترحيب بك وبكلبك.",
    ">See Our Facilities<": ">شاهد مرافقنا<"
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
