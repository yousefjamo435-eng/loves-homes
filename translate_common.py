import os

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

translations = {
    '<html lang="en">': '<html lang="ar" dir="rtl">',
    'Skip to main content': 'تخطي إلى المحتوى الرئيسي',
    '>Home<': '>الرئيسية<',
    '>About<': '>من نحن<',
    '>Facilities<': '>المرافق<',
    '>Services<': '>الخدمات<',
    '>Packages<': '>الباقات<',
    '>Gallery<': '>المعرض<',
    '>Advice<': '>نصائح<',
    '>Reviews<': '>التقييمات<',
    '>Location<': '>الموقع<',
    '>Book Now<': '>احجز الآن<',
    'aria-label="Main navigation"': 'aria-label="التنقل الرئيسي"',
    'aria-label="Toggle menu"': 'aria-label="تبديل القائمة"',
    'aria-label="Mobile navigation"': 'aria-label="التنقل للجوال"',
    'aria-label="Back to top"': 'aria-label="العودة للأعلى"',
    'Loving <span>Homes</span>': 'منازل <span>محبة</span>',
    '<h4>Explore</h4>': '<h4>استكشف</h4>',
    '<h4>Support</h4>': '<h4>الدعم</h4>',
    '<h4>Contact</h4>': '<h4>تواصل معنا</h4>',
    '>About Us<': '>من نحن<',
    '>Pet Advice<': '>نصائح للحيوانات الأليفة<',
    '>Contact Us<': '>اتصل بنا<',
    'Sai Kung, New Territories, HK': 'ساي كونغ، الأقاليم الجديدة، هونغ كونغ',
    'Sai Kung, Hong Kong': 'ساي كونغ، هونغ كونغ',
    'Open 7 days &middot; 7am&ndash;9pm': 'مفتوح 7 أيام · 7 صباحاً - 9 مساءً',
    'Open 7 days · 7am–9pm': 'مفتوح 7 أيام · 7 صباحاً - 9 مساءً',
    '&copy; 2025 Loving Homes Ltd. All rights reserved.': '© 2025 شركة منازل محبة المحدودة. جميع الحقوق محفوظة.',
    '&copy; 2025 Loving Homes Ltd.': '© 2025 شركة منازل محبة المحدودة.',
    'Made with ❤️ for dogs in Hong Kong': 'صُنع بحب ❤️ من أجل الكلاب في هونغ كونغ',
    'Made with ❤️ for dogs': 'صُنع بحب ❤️ من أجل الكلاب',
    "Hong Kong's premier luxury dog hotel": "فندق الكلاب الفاخر الرائد في هونغ كونغ",
    "— where every paw prints a memory. Welcoming dogs and their families since 2017.": "— حيث تترك كل طبعة قدم ذكرى. نرحب بالكلاب وعائلاتهم منذ عام 2017.",
    "— where every paw prints a memory.": "— حيث تترك كل طبعة قدم ذكرى.",
}

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for en, ar in translations.items():
        content = content.replace(en, ar)
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Common translations applied successfully.")
