"""Clean paper titles from the cover page, with Hindi names."""
import re

SUBJECTS = [  # (pattern, English, Hindi) – first match wins
    (r"general\s*studies.*aptitude", "General Studies & General Aptitude Test", "सामान्य अध्ययन एवं सामान्य अभिक्षमता परीक्षण"),
    (r"general\s*aptitude", "General Aptitude Test (Paper II)", "सामान्य अभिक्षमता परीक्षण (प्रश्नपत्र II)"),
    (r"hindi.*knowledge|knowledge.*hindi|related various", "Hindi, General Knowledge & Uttarakhand", "हिंदी, सामान्य ज्ञान एवं उत्तराखंड"),
    (r"general\s*science.*math", "General Science & Mathematical Ability", "सामान्य विज्ञान एवं गणितीय योग्यता"),
    (r"mental\s*aptitude|general\s*awareness", "General Hindi, General Knowledge & Mental Aptitude", "सामान्य हिंदी, सामान्य ज्ञान एवं मानसिक योग्यता"),
    (r"general\s*studies|general\s*knowledge", "General Studies", "सामान्य अध्ययन"),
    (r"general\s*hindi", "General Hindi", "सामान्य हिंदी"),
    (r"general\s*english", "General English", "सामान्य अंग्रेज़ी"),
    (r"civi?l\s*engin", "Civil Engineering", "सिविल इंजीनियरी"),
    (r"electrical\s*engineer", "Electrical Engineering", "विद्युत इंजीनियरी"),
    (r"mechanical\s*engineer", "Mechanical Engineering", "यांत्रिक इंजीनियरी"),
    (r"agricultur\w*\s*engin", "Agricultural Engineering", "कृषि इंजीनियरी"),
    (r"b\.?\s*ed\.?\s*\(?technical\)?\s*(m[ae]th)", "B.Ed. (Technical) Mathematics", "बी.एड. (तकनीकी) गणित"),
    (r"b\.?\s*ed\.?\s*\(?technical\)?\s*science", "B.Ed. (Technical) Science", "बी.एड. (तकनीकी) विज्ञान"),
    (r"b\.?\s*ed\.?\s*\(?technical\)?\s*hindi", "B.Ed. (Technical) Hindi", "बी.एड. (तकनीकी) हिंदी"),
    (r"b\.?\s*ed\.?\s*\(?technical\)?\s*english", "B.Ed. (Technical) English", "बी.एड. (तकनीकी) अंग्रेज़ी"),
    (r"b\.?\s*ed\.?\s*\(?technical\)?\s*social", "B.Ed. (Technical) Social Science", "बी.एड. (तकनीकी) सामाजिक विज्ञान"),
    (r"business\s*admin", "Bachelor in Business Administration", "व्यवसाय प्रशासन स्नातक (बी.बी.ए.)"),
    (r"computer\s*applic", "Bachelor in Computer Application", "कंप्यूटर अनुप्रयोग स्नातक (बी.सी.ए.)"),
    (r"mass\s*commun", "Mass Communication", "जनसंचार"),
    (r"b\.?\s*sc\.?\s*home", "B.Sc. Home Science", "बी.एससी. गृह विज्ञान"),
    (r"home\s*science", "Home Science", "गृह विज्ञान"),
    (r"drawing|painting", "Drawing and Painting", "चित्रकला"),
    (r"physical\s*education", "Physical Education", "शारीरिक शिक्षा"),
    (r"political", "Political Science", "राजनीति विज्ञान"),
    (r"computer\s*science", "Computer Science", "कंप्यूटर विज्ञान"),
    (r"statistic", "Statistics", "सांख्यिकी"),
    (r"m[ae]th", "Mathematics", "गणित"), (r"chemistry", "Chemistry", "रसायन विज्ञान"), (r"physics", "Physics", "भौतिकी"),
    (r"history", "History", "इतिहास"), (r"geograph", "Geography", "भूगोल"), (r"economic", "Economics", "अर्थशास्त्र"),
    (r"sociolog", "Sociology", "समाजशास्त्र"), (r"psycholog", "Psychology", "मनोविज्ञान"), (r"commerce", "Commerce", "वाणिज्य"),
    (r"education", "Education", "शिक्षाशास्त्र"), (r"music", "Music", "संगीत"), (r"sanskrit", "Sanskrit", "संस्कृत"),
    (r"zoolog", "Zoology", "प्राणि विज्ञान"), (r"botan", "Botany", "वनस्पति विज्ञान"), (r"geolog", "Geology", "भूविज्ञान"),
    (r"\blaw\b", "Law", "विधि"), (r"urdu", "Urdu", "उर्दू"), (r"military|defence\s*stud", "Defence Studies", "रक्षा अध्ययन"),
    (r"anthropolog", "Anthropology", "नृविज्ञान"), (r"forestry", "Forestry", "वानिकी"), (r"^\s*hindi\s*$", "Hindi", "हिंदी"),
    (r"^\s*english\s*$", "English", "अंग्रेज़ी"), (r"philosoph", "Philosophy", "दर्शनशास्त्र"),
]
PAPER = [(r"paper\s*[-–]?\s*(ii|2|il|ll|h|d)\b|second\s*paper|paper\s*[-–]?\s*ll", " – Paper II", " – प्रश्नपत्र II"),
         (r"paper\s*[-–]?\s*(i|1|l)\b|first\s*paper", " – Paper I", " – प्रश्नपत्र I")]


def subject_line(lines):
    """The cover line naming the subject: the last meaningful line before 'Time :'."""
    texts = [l[0].strip() for l in sorted(lines, key=lambda l: (l[2], l[1]))]
    for i, t in enumerate(texts):
        if re.match(r"^Time\b", t, re.I):
            for prev in reversed(texts[max(0, i - 4):i]):
                if re.search(r"[A-Za-z]{4}", prev) and not re.search(r"serial|seal|answer sheet|polythene|^[A-Z]{2,4}\s*-?\s*\d*$", prev, re.I):
                    return prev
    return ""


FALLBACK = {  # exam id -> title when the cover could not be read
    "uk_police_constable": ("Hindi, General Knowledge & Uttarakhand", "हिंदी, सामान्य ज्ञान एवं उत्तराखंड"),
}


def text_layer_line(text):
    """Same as subject_line, but on the PDF's own (English) text layer."""
    lines = [l.strip() for l in (text or "").splitlines() if l.strip()]
    for i, t in enumerate(lines):
        if re.match(r"^Time\b", t, re.I):
            for prev in reversed(lines[max(0, i - 4):i]):
                if re.search(r"(Engineering|Paper|General|Studies|Aptitude|Hindi|English|Knowledge|Science|Mathemat)", prev, re.I) \
                        and not re.search(r"seal|answer sheet|polythene", prev, re.I):
                    return prev
    return ""


def title(pages, fallback, exam="", text=""):
    line = text_layer_line(text)
    for pg in ([] if line else pages[:3]):
        line = subject_line(pg)
        if line:
            break
    line = line or fallback or ""
    low = line.lower()
    for pat, en, hi in SUBJECTS:
        if re.search(pat, low):
            for ppat, pen, phi in PAPER:
                if re.search(ppat, low) and "Paper" not in en and not en.startswith("General"):
                    return en + pen, hi + phi
            return en, hi
    clean = re.sub(r"[()]", "", line).strip().title()
    if not clean and exam in FALLBACK:
        return FALLBACK[exam]
    return (clean or "Question paper", clean or "प्रश्नपत्र")
