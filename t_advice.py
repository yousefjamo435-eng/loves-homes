import os

file = 'advice.html'

translations = {
    "Expert dog care advice from Loving Homes — feeding, enrichment, health, grooming, travel tips and FAQs for dog owners in Hong Kong.": "نصائح خبراء في رعاية الكلاب من منازل محبة — التغذية، الإثراء، الصحة، العناية، ونصائح السفر والأسئلة الشائعة لأصحاب الكلاب في هونغ كونغ.",
    "Pet Advice &amp; FAQ | Loving Homes Dog Hotel · Hong Kong": "نصائح للحيوانات الأليفة والأسئلة الشائعة | فندق منازل محبة للكلاب · هونغ كونغ",
    "Expert Guidance": "إرشادات الخبراء",
    "Pet <em>نصائح</em> &amp; FAQ": "<em>نصائح</em> للحيوانات الأليفة والأسئلة الشائعة",
    "Professional tips and answers from our team of veterinary and animal care\n                    specialists to help you give your dog the best life.": "نصائح وإجابات احترافية من فريقنا المتخصص في الطب البيطري ورعاية الحيوانات لمساعدتك في منح كلبك أفضل حياة.",
    "Caring for Your Dog": "العناية بكلبك",
    "Expert <em>Care Tips</em>": "<em>نصائح رعاية</em> من الخبراء",
    "Nutrition &amp; Feeding": "التغذية والإطعام",
    "A balanced diet is foundational to your dog's health, coat quality, and\n                            energy levels. Consult your vet to find the optimal diet for your dog's breed and age.": "النظام الغذائي المتوازن أساسي لصحة كلبك، وجودة معطفه، ومستويات طاقته. استشر طبيبك البيطري للعثور على النظام الغذائي الأمثل لسلالة كلبك وعمره.",
    "Feed at consistent times daily": "أطعم كلبك في أوقات محددة يومياً",
    "Fresh water always available": "توفير مياه عذبة دائماً",
    "Avoid dangerous foods (onion, grapes, chocolate)": "تجنب الأطعمة الخطرة (البصل، العنب، الشوكولاتة)",
    "Consider breed-specific formulas": "فكر في تركيبات خاصة بالسلالة",
    "Exercise &amp; Activity": "التمرين والنشاط",
    "Regular exercise is essential for physical health and mental wellbeing. The\n                            amount varies by breed, age, and size — but every dog benefits from daily movement.": "التمرين المنتظم ضروري للصحة البدنية والرفاهية العقلية. يختلف المقدار حسب السلالة والعمر والحجم — ولكن كل كلب يستفيد من الحركة اليومية.",
    "At least 30–60 minutes of activity daily": "ما لا يقل عن 30-60 دقيقة من النشاط يومياً",
    "Mix walks with play and off-lead time": "امزج بين النزهات واللعب ووقت الانطلاق بدون مقود",
    "Mental enrichment is as important as physical": "الإثراء العقلي لا يقل أهمية عن البدني",
    "Adjust intensity to age and health": "اضبط الشدة حسب العمر والصحة",
    "Grooming &amp; Hygiene": "العناية والنظافة",
    "Regular grooming keeps your dog comfortable and healthy, and helps you spot\n                            any health concerns early. Routine matters for coat, skin, nails and teeth.": "العناية المنتظمة تحافظ على راحة كلبك وصحته، وتساعدك على اكتشاف أي مشاكل صحية مبكراً. الروتين مهم للمعطف والجلد والأظافر والأسنان.",
    "Brush regularly (frequency by coat type)": "نظف بالفرشاة بانتظام (تختلف الوتيرة حسب نوع المعطف)",
    "Bathe every 4–8 weeks or as needed": "استحم كل 4-8 أسابيع أو عند الحاجة",
    "Trim nails every 3–4 weeks": "قم بقص الأظافر كل 3-4 أسابيع",
    "Brush teeth 2–3 times per week": "نظف الأسنان 2-3 مرات في الأسبوع",
    "Mental Enrichment": "الإثراء العقلي",
    "A mentally stimulated dog is a happy dog. Boredom can lead to anxiety and\n                            destructive behaviour. Enrichment activities keep your dog sharp and fulfilled.": "الكلب المحفز عقلياً هو كلب سعيد. الملل يمكن أن يؤدي إلى القلق والسلوك المدمر. تحافظ أنشطة الإثراء على ذكاء كلبك واكتماله.",
    "Use puzzle feeders and treat toys": "استخدم مغذيات الألغاز وألعاب الحلوى",
    "Teach new tricks and commands": "علم حيل وأوامر جديدة",
    "Introduce new safe scents and materials": "أدخل روائح ومواد آمنة جديدة",
    "Social play with other dogs (supervised)": "اللعب الاجتماعي مع كلاب أخرى (تحت الإشراف)",
    "Preparing for Boarding": "التحضير للإقامة",
    "A little preparation makes a big difference before your dog's stay. Familiar\n                            items and a calm farewell help your dog settle quickly into a new environment.": "القليل من التحضير يحدث فرقاً كبيراً قبل إقامة كلبك. الأشياء المألوفة والوداع الهادئ يساعد كلبك على الاستقرار بسرعة في بيئة جديدة.",
    "Bring a favourite blanket or toy": "أحضر بطانية أو لعبة مفضلة",
    "Provide full vaccination records": "قدم سجلات التطعيم الكاملة",
    "Share feeding and medication routines": "شارك روتين التغذية والأدوية",
    "Keep your farewell calm and brief": "اجعل وداعك هادئاً وموجزاً",
    "Health &amp; Preventive Care": "الصحة والرعاية الوقائية",
    "Preventive veterinary care is the best way to keep your dog healthy\n                            long-term. Stay on top of vaccinations, parasite control, and regular check-ups.": "الرعاية البيطرية الوقائية هي أفضل طريقة للحفاظ على صحة كلبك على المدى الطويل. ابقَ على اطلاع دائم بالتطعيمات والسيطرة على الطفيليات والفحوصات المنتظمة.",
    "Annual vet health checks minimum": "فحوصات صحية بيطرية سنوية كحد أدنى",
    "Keep vaccinations up to date": "حافظ على تحديث التطعيمات",
    "Monthly flea, tick, &amp; worm treatment": "علاج شهري للبراغيث والقراد والديدان",
    "Dental checks every 6–12 months": "فحوصات الأسنان كل 6-12 شهراً",
    "Common Questions": "الأسئلة الشائعة",
    "Frequently Asked <em>Questions</em>": "الأسئلة <em>المتكررة</em>",
    "What packages do you offer, and how do I choose the right one?": "ما هي الباقات التي تقدمونها، وكيف أختار الباقة المناسبة؟",
    "We offer three core packages — Day Stay, Classic, and Premium — each\n                            designed for different needs and budgets. The Day Stay is perfect for working owners who\n                            need daytime supervision. Classic provides overnight boarding with essential care. Premium\n                            delivers the full luxury experience with daily photos, private lawn access, and personalised\n                            rewards. Visit our <a href=\"packages.html\" style=\"color:var(--clr-gold);\">Packages page</a>\n                            or contact us to find the right fit.": "نقدم ثلاث باقات أساسية — الإقامة النهارية، والكلاسيكية، والفاخرة — كل منها مصممة لتلبية احتياجات وميزانيات مختلفة. الإقامة النهارية مثالية للمالكين العاملين الذين يحتاجون إلى إشراف نهاري. الكلاسيكية توفر إقامة ليلية مع الرعاية الأساسية. تقدم الباقة الفاخرة تجربة الرفاهية الكاملة مع صور يومية، ودخول إلى حديقة خاصة، ومكافآت مخصصة. قم بزيارة <a href=\"packages.html\" style=\"color:var(--clr-gold);\">صفحة الباقات</a> الخاصة بنا أو اتصل بنا للعثور على الخيار المناسب.",
    "My dog has special dietary requirements. Can you accommodate this?": "كلبي لديه متطلبات غذائية خاصة. هل يمكنكم تلبية ذلك؟",
    "Absolutely. We accommodate all dietary requirements including raw\n                            feeding, prescription diets, allergies, and food sensitivities. Simply let us know when\n                            booking, and our team will prepare meals according to your dog's specific needs. We can also\n                            administer medications as per your vet's instructions.": "بالتأكيد. يمكننا تلبية جميع المتطلبات الغذائية بما في ذلك التغذية النيئة، والأنظمة الغذائية الطبية، والحساسية، وحساسية الطعام. ما عليك سوى إخبارنا عند الحجز، وسيقوم فريقنا بإعداد الوجبات وفقاً لاحتياجات كلبك المحددة. يمكننا أيضاً إعطاء الأدوية بناءً على تعليمات الطبيب البيطري.",
    "What vaccinations does my dog need before boarding?": "ما هي التطعيمات التي يحتاجها كلبي قبل الإقامة؟",
    "For the safety of all our guests, we require dogs to be up to date\n                            with their core vaccinations: Distemper, Hepatitis, Parvovirus (DHP/DHPPi) and Rabies. We\n                            also strongly recommend Kennel Cough (Bordetella) vaccination at least 2 weeks prior to\n                            their stay. Please bring your dog's vaccination records on the day.": "من أجل سلامة جميع ضيوفنا، نطلب أن تكون الكلاب محدثة في تطعيماتها الأساسية: السل، والتهاب الكبد، وفيروس பாரفو (DHP/DHPPi) وداء الكلب. نوصي بشدة أيضاً بتطعيم سعال الكلاب (Bordetella) قبل أسبوعين على الأقل من الإقامة. يرجى إحضار سجلات تطعيم كلبك في اليوم المحدد.",
    "How will I know how my dog is doing during their stay?": "كيف سأعرف كيف حال كلبي خلال فترة إقامته؟",
    "We pride ourselves on transparent communication. Classic guests\n                            receive photo updates every other day, while Premium guests receive daily photos and videos.\n                            Our team is also available via WhatsApp for any specific questions throughout your dog's\n                            stay. Premium subscribers also have live camera access to suite areas.": "نحن نفخر بالتواصل الشفاف. يتلقى ضيوف الباقة الكلاسيكية تحديثات بالصور كل يومين، بينما يتلقى ضيوف الباقة الفاخرة صوراً ومقاطع فيديو يومية. فريقنا متاح أيضاً عبر الواتساب للإجابة على أي أسئلة محددة طوال فترة إقامة كلبك. كما يتمتع مشتركو الباقة الفاخرة بوصول مباشر لكاميرا الأجنحة.",
    "Can you accommodate anxious or nervous dogs?": "هل يمكنكم استيعاب الكلاب القلقة أو العصبية؟",
    "Yes — we have extensive experience with anxious dogs. Our team\n                            includes certified canine behaviourists who use positive, low-stress techniques. We begin\n                            with gradual introductions, offer quiet spaces, and work closely with owners to understand\n                            triggers and calming strategies. We recommend sharing detailed information about your dog's\n                            history when booking.": "نعم — لدينا خبرة واسعة في التعامل مع الكلاب القلقة. يضم فريقنا متخصصين معتمدين في سلوك الكلاب يستخدمون تقنيات إيجابية ومنخفضة التوتر. نبدأ بتقديم تدريجي، ونوفر مساحات هادئة، ونعمل عن كثب مع المالكين لفهم المحفزات واستراتيجيات التهدئة. نوصي بمشاركة معلومات تفصيلية عن تاريخ كلبك عند الحجز.",
    "Do you offer a pickup and drop-off service?": "هل تقدمون خدمة النقل من وإلى الباب؟",
    "Yes! We offer a comfortable, GPS-tracked door-to-door transport\n                            service across the Hong Kong area. Vehicles are climate-controlled and dog-safe. Simply let\n                            us know your address when booking and we'll arrange convenient pickup and drop-off times.\n                            Additional charges may apply depending on location.": "نعم! نحن نقدم خدمة نقل مريحة من الباب إلى الباب متتبعة عبر نظام تحديد المواقع (GPS) في جميع أنحاء منطقة هونغ كونغ. المركبات مكيفة وآمنة للكلاب. ما عليك سوى إخبارنا بعنوانك عند الحجز وسنرتب أوقات التوصيل والنقل المريحة. قد يتم تطبيق رسوم إضافية حسب الموقع.",
    "What happens in a veterinary emergency during my dog's stay?": "ماذا يحدث في حالة طوارئ بيطرية أثناء إقامة كلبي؟",
    "We have a licensed veterinarian on call 24/7. In the event of any\n                            health concern, our vet assesses the situation immediately. If urgent treatment is needed,\n                            we will contact you right away and arrange transfer to our partnered veterinary clinic. We\n                            request emergency contact details and your vet's contact information at check-in.": "لدينا طبيب بيطري مرخص متاح على مدار الساعة طوال أيام الأسبوع. في حالة حدوث أي مشكلة صحية، يقوم طبيبنا البيطري بتقييم الموقف على الفور. إذا دعت الحاجة إلى علاج عاجل، فسوف نتصل بك على الفور ونرتب النقل إلى العيادة البيطرية الشريكة لنا. نطلب تفاصيل الاتصال في حالات الطوارئ ومعلومات الاتصال بالطبيب البيطري عند تسجيل الدخول.",
    "How do I book a custom package for a long-term stay?": "كيف يمكنني حجز باقة مخصصة لإقامة طويلة الأمد؟",
    "Custom packages are available for extended stays or dogs with\n                            special requirements. Simply <a href=\"contact.html\" style=\"color:var(--clr-gold);\">contact\n                                us</a> with details about your dog's needs, length of stay, and any specific\n                            requirements. Our team will design a bespoke plan and provide a tailored quote within 24\n                            hours.": "تتوفر الباقات المخصصة للإقامات الممتدة أو الكلاب ذات المتطلبات الخاصة. بكل بساطة <a href=\"contact.html\" style=\"color:var(--clr-gold);\">اتصل بنا</a> وازودنا بتفاصيل حول احتياجات كلبك، ومدة الإقامة، وأي متطلبات خاصة. سيقوم فريقنا بتصميم خطة مخصصة بالكامل وتقديم عرض أسعار مناسب خلال 24 ساعة.",
    "Still have questions?\n                        We're happy to help!": "هل لا يزال لديك أسئلة؟\n                        يسعدنا مساعدتك!",
    ">Contact Our Team<": ">اتصل بفريقنا<",
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
