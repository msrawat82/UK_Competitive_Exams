"""Computer knowledge from fact tables."""
from . import more_geo_eco_sci
from . import round3_ped_sci_comp
from .common import Bank, new_rng

FULL = [("CPU", "Central Processing Unit"), ("RAM", "Random Access Memory"), ("ROM", "Read Only Memory"), ("ALU", "Arithmetic Logic Unit"),
        ("URL", "Uniform Resource Locator"), ("HTTP", "HyperText Transfer Protocol"), ("WWW", "World Wide Web"), ("PDF", "Portable Document Format"),
        ("USB", "Universal Serial Bus"), ("LAN", "Local Area Network"), ("WAN", "Wide Area Network"), ("MAN", "Metropolitan Area Network"),
        ("IP", "Internet Protocol"), ("DNS", "Domain Name System"), ("BIOS", "Basic Input Output System"), ("GUI", "Graphical User Interface"),
        ("SSD", "Solid State Drive"), ("HDD", "Hard Disk Drive"), ("ISP", "Internet Service Provider"), ("OTP", "One Time Password"),
        ("UPI", "Unified Payments Interface"), ("GPS", "Global Positioning System"), ("LCD", "Liquid Crystal Display"), ("LED", "Light Emitting Diode"),
        ("DVD", "Digital Versatile Disc"), ("PIN", "Personal Identification Number"), ("ATM", "Automated Teller Machine"), ("OS", "Operating System")]

SHORTCUTS = [("Ctrl + C", "Copy", "कॉपी"), ("Ctrl + X", "Cut", "कट"), ("Ctrl + V", "Paste", "पेस्ट"), ("Ctrl + Z", "Undo", "अनडू"),
             ("Ctrl + Y", "Redo", "रीडू"), ("Ctrl + A", "Select all", "सभी चुनें"), ("Ctrl + S", "Save", "सेव"), ("Ctrl + P", "Print", "प्रिंट"),
             ("Ctrl + F", "Find", "खोजें"), ("Ctrl + B", "Bold", "बोल्ड"), ("Ctrl + I", "Italic", "इटैलिक"), ("Ctrl + U", "Underline", "अंडरलाइन"),
             ("Ctrl + N", "New file", "नई फ़ाइल"), ("Ctrl + O", "Open file", "फ़ाइल खोलें"), ("Alt + F4", "Close window", "विंडो बंद"), ("F2", "Rename", "नाम बदलें"),
             ("F5 (PowerPoint)", "Start slide show", "स्लाइड शो शुरू"), ("Windows + D", "Show desktop", "डेस्कटॉप दिखाएँ")]

EXT = [(".docx", "Word document", "वर्ड दस्तावेज़"), (".xlsx", "Excel spreadsheet", "एक्सेल स्प्रेडशीट"), (".pptx", "PowerPoint presentation", "पावरपॉइंट प्रस्तुति"),
       (".pdf", "Portable document", "पोर्टेबल दस्तावेज़"), (".jpg", "Image", "चित्र"), (".mp3", "Audio", "ऑडियो"), (".mp4", "Video", "वीडियो"), (".exe", "Program (Windows)", "प्रोग्राम (विंडोज़)")]

UNITS = [("1 nibble", "1 निबल", "4 bits", "4 बिट"), ("1 byte", "1 बाइट", "8 bits", "8 बिट"), ("1 KB", "1 KB", "1024 bytes", "1024 बाइट"),
         ("1 MB", "1 MB", "1024 KB", "1024 KB"), ("1 GB", "1 GB", "1024 MB", "1024 MB"), ("1 TB", "1 TB", "1024 GB", "1024 GB")]

GENERATIONS = [("First generation", "पहली पीढ़ी", "Vacuum tubes", "वैक्यूम ट्यूब"), ("Second generation", "दूसरी पीढ़ी", "Transistors", "ट्रांज़िस्टर"),
               ("Third generation", "तीसरी पीढ़ी", "Integrated circuits", "एकीकृत परिपथ"), ("Fourth generation", "चौथी पीढ़ी", "Microprocessors", "माइक्रोप्रोसेसर"),
               ("Fifth generation", "पाँचवीं पीढ़ी", "Artificial intelligence", "कृत्रिम बुद्धिमत्ता")]

INPUT = [("Keyboard", "कीबोर्ड"), ("Mouse", "माउस"), ("Scanner", "स्कैनर"), ("Microphone", "माइक्रोफ़ोन"), ("Webcam", "वेबकैम"), ("Barcode reader", "बारकोड रीडर"), ("Joystick", "जॉयस्टिक")]
OUTPUT = [("Monitor", "मॉनिटर"), ("Printer", "प्रिंटर"), ("Speaker", "स्पीकर"), ("Projector", "प्रोजेक्टर"), ("Plotter", "प्लॉटर"), ("Headphones", "हेडफ़ोन")]

PEOPLE = [("Charles Babbage", "चार्ल्स बैबेज", "Father of the computer", "कंप्यूटर के जनक"), ("Tim Berners-Lee", "टिम बर्नर्स-ली", "Invented the World Wide Web", "वर्ल्ड वाइड वेब का आविष्कार"),
          ("Ada Lovelace", "एडा लवलेस", "First computer programmer", "पहली कंप्यूटर प्रोग्रामर"), ("PARAM 8000", "परम 8000", "India's first supercomputer (C-DAC)", "भारत का पहला सुपरकंप्यूटर (सी-डैक)")]


def build():
    rng = new_rng("computer")
    bank = Bank("computer", "gcom")
    rows = [(a, a, b, b) for a, b in FULL]
    bank.area = "c_abbrev"
    bank.pairs(rng, rows, "What is the full form of {a}?", "{a} का पूर्ण रूप क्या है?")
    bank.area = "c_abbrev"
    bank.reverse_pairs(rng, rows, "'{b}' is abbreviated as:", "'{b}' का संक्षिप्त रूप क्या है?")
    srows = [(k, k, en, hi) for k, en, hi in SHORTCUTS]
    bank.area = "c_shortcuts"
    bank.pairs(rng, srows, "What does {a} do?", "{a} दबाने से क्या होता है?")
    bank.area = "c_shortcuts"
    bank.reverse_pairs(rng, srows, "Which shortcut is used to {b}?", "'{bh}' का शॉर्टकट कौन-सा है?")
    erows = [(e, e, en, hi) for e, en, hi in EXT]
    bank.area = "c_files"
    bank.pairs(rng, erows, "A file with the extension {a} is a:", "{a} एक्सटेंशन वाली फ़ाइल क्या है?")
    bank.area = "c_files"
    bank.pairs(rng, UNITS, "{a} equals:", "{ah} कितने के बराबर है?")
    bank.area = "c_files"
    bank.pairs(rng, GENERATIONS, "{a} computers used:", "{ah} के कंप्यूटरों में क्या प्रयुक्त हुआ?")
    for dev in INPUT:
        bank.area = "c_devices"
        bank.add(rng, "Which of these is an input device?", "इनमें से कौन-सा इनपुट उपकरण है?", dev, OUTPUT,
                 f"{dev[0]} is an input device.", f"{dev[1]} इनपुट उपकरण है।")
    for dev in OUTPUT:
        bank.area = "c_devices"
        bank.add(rng, "Which of these is an output device?", "इनमें से कौन-सा आउटपुट उपकरण है?", dev, INPUT,
                 f"{dev[0]} is an output device.", f"{dev[1]} आउटपुट उपकरण है।")
    bank.area = "c_people"
    bank.pairs(rng, PEOPLE, "{a} is known as / for:", "{ah} किसके लिए प्रसिद्ध है?")

    H = lambda en, hi: (en, hi)  # noqa: E731
    bank.topic("comp_tables", "Fact file: full forms, shortcuts & units", "तथ्य संग्रह: पूर्ण रूप, शॉर्टकट एवं इकाइयाँ", [
        ("Full forms", "पूर्ण रूप", [H("Short", "संक्षिप्त"), H("Full form", "पूर्ण रूप")], rows),
        ("Keyboard shortcuts", "कीबोर्ड शॉर्टकट", [H("Keys", "कुंजियाँ"), H("Action", "कार्य")], srows),
        ("File extensions", "फ़ाइल एक्सटेंशन", [H("Extension", "एक्सटेंशन"), H("File type", "फ़ाइल प्रकार")], erows),
        ("Memory units", "मेमोरी इकाइयाँ", [H("Unit", "इकाई"), H("Equals", "बराबर")], UNITS),
        ("Generations", "पीढ़ियाँ", [H("Generation", "पीढ़ी"), H("Technology", "तकनीक")], GENERATIONS),
        ("Input and output devices", "इनपुट एवं आउटपुट उपकरण", [H("Type", "प्रकार"), H("Examples", "उदाहरण")],
         [("Input", "इनपुट", ", ".join(d[0] for d in INPUT), ", ".join(d[1] for d in INPUT)),
          ("Output", "आउटपुट", ", ".join(d[0] for d in OUTPUT), ", ".join(d[1] for d in OUTPUT))]),
        ("People and firsts", "व्यक्ति एवं प्रथम", [H("Name", "नाम"), H("Known for", "प्रसिद्धि")], PEOPLE),
    ])
    more_geo_eco_sci.computer(bank, rng)
    round3_ped_sci_comp.computer(bank, rng)
    return bank
