import glob

translations = {
    "Loving Homes | Luxury Dog Hotel · Hong Kong": "منازل محبة | فندق كلاب فاخر · هونغ كونغ",
    "Loving Homes — فندق الكلاب الفاخر الرائد في هونغ كونغ. Offering premium boarding, grooming, veterinary care and tailored packages for your beloved pet.": "منازل محبة — فندق الكلاب الفاخر الرائد في هونغ كونغ. نقدم إقامة ممتازة، عناية، رعاية بيطرية وباقات مخصصة لحيوانك الأليف العزيز.",
    "فندق الكلاب الفاخر الرائد في هونغ كونغ — حيث تترك كل طبعة قدم ذكرى. Welcoming dogs and their\n                    families since 2017.": "فندق الكلاب الفاخر الرائد في هونغ كونغ — حيث تترك كل طبعة قدم ذكرى. نرحب بالكلاب وعائلاتها منذ عام 2017.",
    "Welcoming dogs and their families since 2017": "نرحب بالكلاب وعائلاتها منذ عام 2017.",
    "Scroll": "تمرير",
    "فندق الكلاب الفاخر الرائد في هونغ كونغ — حيث تترك كل طبعة قدم ذكرى. Welcoming dogs and their families since 2017.": "فندق الكلاب الفاخر الرائد في هونغ كونغ — حيث تترك كل طبعة قدم ذكرى. نرحب بالكلاب وعائلاتها منذ عام 2017.",
}

html_files = glob.glob('*.html')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for en, ar in translations.items():
        content = content.replace(en, ar)
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Remaining translations applied to all HTML files.")
