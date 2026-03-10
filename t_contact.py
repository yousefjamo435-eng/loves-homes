import os

file = 'contact.html'

translations = {
    "Contact Loving Homes dog hotel in Hong Kong. Book a stay, request more information, or get in touch about custom packages and services.": "اتصل بفندق منازل محبة للكلاب في هونغ كونغ. احجز إقامة، اطلب المزيد من المعلومات، أو تواصل معنا بشأن الباقات والخدمات المخصصة.",
    "Contact Us | Loving Homes Dog Hotel · Hong Kong": "اتصل بنا | فندق منازل محبة للكلاب · هونغ كونغ",
    "Let's Talk": "لنتحدث",
    "Contact &amp; <em>Book</em>": "اتصل و<em>احجز</em>",
    "Ready to give your dog an unforgettable stay? Get in touch — we'd love to\n                    welcome your furry family member.": "هل أنت مستعد لمنح كلبك إقامة لا تُنسى؟ تواصل معنا — نود الترحيب بضيفنا من عائلتك ذات الفراء.",
    "Send Us a <em style=\"color:var(--clr-gold);\">Message</em>": "أرسل لنا <em style=\"color:var(--clr-gold);\">رسالة</em>",
    "Fill in the form below and our team will get back to you within a few hours.": "املأ النموذج أدناه وسيقوم فريقنا بالرد عليك في غضون بضع ساعات.",
    "Your Name": "اسمك",
    "e.g. Sarah Lee": "على سبيل المثال: سارة",
    "Email Address": "البريد الإلكتروني",
    "Phone / WhatsApp": "الهاتف / واتساب",
    "Dog's Name": "اسم الكلب",
    "e.g. Biscuit": "على سبيل المثال: بسكويت",
    "Breed": "السلالة",
    "e.g. Golden Retriever": "على سبيل المثال: غولدن ريتريفر",
    "Dog's Age": "عمر الكلب",
    "Select age range": "اختر الفئة العمرية",
    "Puppy (0–1 year)": "جرو (0-1 سنة)",
    "Young (1–3 years)": "شاب (1-3 سنوات)",
    "Adult (3–8 years)": "بالغ (3-8 سنوات)",
    "Senior (8+ years)": "كبير في السن (8+ سنوات)",
    "Preferred Package": "الباقة المفضلة",
    "👑 Premium": "👑 الفاخرة",
    "🎖️ Classic": "🎖️ الكلاسيكية",
    "☀️ Day Stay": "☀️ إقامة نهارية",
    "🎨 Custom": "🎨 مخصصة",
    "Not Sure Yet": "لست متأكداً بعد",
    "Preferred Check-in Date": "تاريخ تسجيل الدخول المفضل",
    "Preferred Check-out Date": "تاريخ المغادرة المفضل",
    "Enquiry Type": "نوع الاستفسار",
    "Select enquiry type": "اختر نوع الاستفسار",
    "Boarding Booking": "حجز إقامة (Boarding)",
    "Day Stay Booking": "حجز إقامة نهارية",
    "Grooming Appointment": "موعد عناية بالكلب (Grooming)",
    "Transport Request": "طلب نقل (Transport)",
    "Custom Package Enquiry": "استفسار عن باقة مخصصة",
    "General Question": "سؤال عام",
    "Special Requirements or Additional Information": "متطلبات خاصة أو معلومات إضافية",
    "Tell us about any dietary needs, health conditions, medication requirements, or anything else we should know about your dog...": "أخبرنا عن أي احتياجات غذائية، أو ظروف صحية، أو متطلبات أدوية، أو أي شيء آخر يجب أن نعرفه عن كلبك...",
    "I would like to enquire about the <strong style=\"color:var(--clr-text);\">pickup\n                                        &amp; drop-off transport service</strong>": "أود الاستفسار عن خدمة <strong style=\"color:var(--clr-text);\">النقل من وإلى الباب</strong>",
    "Send Enquiry 🐾": "إرسال الاستفسار 🐾",
    "✅ Thank you! Your message has been sent. Our team will be in touch within a few hours.": "✅ شكراً لك! تم إرسال رسالتك. سيتواصل معك فريقنا في غضون بضع ساعات.",
    "📞 Quick Contact": "📞 اتصال سريع",
    "Phone": "الهاتف",
    "Email": "البريد الإلكتروني",
    "💬 Chat on WhatsApp": "💬 تواصل عبر واتساب",
    "🕐 Response Hours": "🕐 ساعات الاستجابة",
    "Our team responds to enquiries <strong style=\"color:var(--clr-text);\">7 days a week,\n                                    8am–8pm</strong>.<br /><br />\n                                For urgent matters regarding a dog currently in our care, our 24/7 emergency line is\n                                always available.": "يستجيب فريقنا للاستفسارات <strong style=\"color:var(--clr-text);\">7 أيام في الأسبوع،<br>8 صباحاً - 8 مساءً</strong>.<br /><br />بالنسبة للأمور العاجلة المتعلقة بكلب موجود حالياً في رعايتنا، يتوفر خط الطوارئ الخاص بنا على مدار الساعة 24/7.",
    "Typical Response Time": "متوسط وقت الاستجابة",
    "Within 2–4 hours during business hours": "خلال 2-4 ساعات أثناء أوقات العمل",
    "💬 What to Expect": "💬 ماذا تتوقع",
    "A friendly team member will review your enquiry and\n                                    provide a personalised response": "سيقوم أحد أعضاء الفريق الودودين بمراجعة استفسارك وتقديم استجابة مخصصة لك",
    "We'll confirm availability, discuss your dog's specific\n                                    needs, and suggest the best package": "سنؤكد التوافر، ونناقش الاحتياجات المحددة لكلبك، ونقترح أفضل باقة",
    "You'll receive a transparent quote with no hidden fees": "سوف تتلقى عرض أسعار شفاف بدون رسوم خفية",
    "Your dog's stay is confirmed once a deposit is received": "يتم تأكيد إقامة كلبك بمجرد استلام العربون",
    "🌐 Follow Us": "🌐 تابعنا",
    "See daily\n                                updates and adorable photos of our guests on social media.": "شاهد التحديثات اليومية والصور الرائعة لضيوفنا على وسائل التواصل الاجتماعي."
}

with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

for en, ar in translations.items():
    content = content.replace(en, ar)
    
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"{file} specific translations done.")
