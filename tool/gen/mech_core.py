"""Mechanical engineering, core paper: mechanics, strength of materials, theory of machines,
material science, manufacturing, machine design and industrial engineering.
Formulas are standard textbook results; numeric answers are computed."""
import math

from .common import Bank, new_rng
from .eng import F, facts, group, num

S = "mech_core"


def build():
    rng = new_rng(S)
    bank = Bank(S, "emec")

    group(bank, rng, "mc_formulas", "Mechanics and machines: formulas", "यांत्रिकी एवं मशीनें: सूत्र", [
        F("Lami's theorem for three concurrent forces in equilibrium", "संतुलन में तीन संगामी बलों हेतु लामी प्रमेय", "P/sin α = Q/sin β = R/sin γ"),
        F("limiting friction force", "सीमांत घर्षण बल", "F = μN"),
        F("angle of friction in terms of coefficient of friction", "घर्षण कोण का घर्षण गुणांक से संबंध", "tan φ = μ"),
        F("radius of gyration of a section of area A and moment of inertia I", "क्षेत्रफल A एवं जड़त्व आघूर्ण I वाले परिच्छेद की घूर्णन त्रिज्या", "k = √(I/A)"),
        F("centroid of a triangle from its base", "त्रिभुज का आधार से केंद्रक", "h/3"),
        F("centroid of a semicircle from its diameter (radius r)", "अर्धवृत्त का व्यास से केंद्रक (त्रिज्या r)", "4r/(3π)"),
        F("kinetic energy of a body rotating about an axis", "अक्ष के सापेक्ष घूमते पिंड की गतिज ऊर्जा", "½Iω²"),
        F("centripetal acceleration of a body moving in a circle", "वृत्त में गतिशील पिंड का अभिकेंद्र त्वरण", "ω²r = v²/r"),
        F("velocity ratio of a simple screw jack (pitch p, handle radius l)", "सरल स्क्रू जैक का वेग अनुपात (पिच p, हैंडल त्रिज्या l)", "2πl/p"),
        F("mechanical advantage in terms of load W and effort P", "भार W एवं प्रयास P के पदों में यांत्रिक लाभ", "W/P"),
        F("efficiency of a machine in terms of MA and VR", "MA एवं VR के पदों में मशीन की दक्षता", "MA/VR"),
        F("power transmitted by a shaft (torque T, speed N rpm)", "शाफ्ट द्वारा संचारित शक्ति (बल-आघूर्ण T, चाल N rpm)", "2πNT/60"),
        F("torque transmitted by a solid shaft of diameter d and shear stress τ", "व्यास d एवं अपरूपण प्रतिबल τ वाले ठोस शाफ्ट द्वारा संचारित बल-आघूर्ण", "(π/16) τ d³"),
        F("hoop (circumferential) stress in a thin cylinder (pressure p, diameter d, thickness t)", "पतले बेलन में घेरा (परिधीय) प्रतिबल (दाब p, व्यास d, मोटाई t)", "pd/(2t)"),
        F("longitudinal stress in a thin cylinder", "पतले बेलन में अनुदैर्ध्य प्रतिबल", "pd/(4t)"),
        F("Young's modulus of elasticity", "यंग प्रत्यास्थता गुणांक", "E = stress/strain"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "mc_mechanics", "Mechanics and strength of materials: facts", "यांत्रिकी एवं पदार्थ सामर्थ्य: तथ्य", [
        ("The ratio of the hoop stress to the longitudinal stress in a thin cylindrical shell is:", "पतले बेलनाकार कोश में घेरा प्रतिबल एवं अनुदैर्ध्य प्रतिबल का अनुपात है:", "2", ["1", "1/2", "4"], "pd/2t ÷ pd/4t = 2.", "pd/2t ÷ pd/4t = 2।"),
        ("Poisson's ratio is the ratio of:", "प्वासों अनुपात किसका अनुपात है?", ("lateral strain to longitudinal strain", "पार्श्व विकृति एवं अनुदैर्ध्य विकृति"), [("longitudinal strain to lateral strain", "अनुदैर्ध्य विकृति एवं पार्श्व विकृति"), ("stress to strain", "प्रतिबल एवं विकृति"), ("shear stress to normal stress", "अपरूपण प्रतिबल एवं अभिलंब प्रतिबल")], "μ = lateral strain / longitudinal strain.", "μ = पार्श्व विकृति / अनुदैर्ध्य विकृति।"),
        ("The point on a stress–strain curve beyond which permanent deformation occurs is the:", "प्रतिबल-विकृति वक्र का वह बिंदु जिसके बाद स्थायी विरूपण होता है:", ("elastic limit (yield point)", "प्रत्यास्थता सीमा (यील्ड बिंदु)"), [("proportional limit only", "केवल आनुपातिक सीमा"), ("breaking point", "भंजन बिंदु"), ("endurance limit", "सहन सीमा")], "Beyond yield, deformation is plastic.", "यील्ड के बाद विरूपण प्लास्टिक होता है।"),
        ("Which material shows a distinct yield point?", "किस पदार्थ में स्पष्ट यील्ड बिंदु दिखता है?", ("Mild steel", "मृदु इस्पात"), [("Cast iron", "ढलवाँ लोहा"), ("Concrete", "कंक्रीट"), ("Glass", "काँच")], "Mild steel – upper and lower yield points.", "मृदु इस्पात – ऊपरी एवं निचला यील्ड बिंदु।"),
        ("The maximum shear stress theory of failure is attributed to:", "विफलता का अधिकतम अपरूपण प्रतिबल सिद्धांत किसके नाम है?", ("Tresca", "ट्रेस्का"), [("Rankine", "रैंकिन"), ("Von Mises", "वॉन माइसेस"), ("St. Venant", "सेंट वेनेंट")], "Tresca – maximum shear stress; Rankine – maximum principal stress.", "ट्रेस्का – अधिकतम अपरूपण; रैंकिन – अधिकतम मुख्य प्रतिबल।"),
        ("The maximum principal stress theory of failure is attributed to:", "विफलता का अधिकतम मुख्य प्रतिबल सिद्धांत किसके नाम है?", ("Rankine", "रैंकिन"), [("Tresca", "ट्रेस्का"), ("Von Mises", "वॉन माइसेस"), ("Guest", "गेस्ट")], "Rankine's theory suits brittle materials.", "रैंकिन सिद्धांत भंगुर पदार्थों हेतु उपयुक्त।"),
        ("A beam bends so that the top fibres are in compression and bottom fibres in tension. This is:", "कोई बीम इस प्रकार झुकती है कि ऊपरी तंतु संपीडित एवं निचले तंतु तनित हैं। यह है:", ("sagging", "सैगिंग (नीचे झुकाव)"), [("hogging", "हॉगिंग (ऊपर झुकाव)"), ("buckling", "बकलिंग"), ("torsion", "ऐंठन")], "Positive (sagging) bending moment.", "धनात्मक (सैगिंग) बंकन आघूर्ण।"),
        ("At a point of contraflexure in a beam:", "बीम में प्रतिनति बिंदु पर:", ("the bending moment is zero and changes sign", "बंकन आघूर्ण शून्य होता है एवं चिह्न बदलता है"), [("the shear force is maximum", "अपरूपण बल अधिकतम होता है"), ("the deflection is maximum", "विक्षेप अधिकतम होता है"), ("the slope is always zero", "ढाल सदैव शून्य होता है")], "Contraflexure – BM changes sign.", "प्रतिनति – BM चिह्न बदलता है।"),
        ("Where does the bending moment of a beam have an extreme value?", "बीम का बंकन आघूर्ण कहाँ चरम मान लेता है?", ("where the shear force is zero", "जहाँ अपरूपण बल शून्य हो"), [("where the shear force is maximum", "जहाँ अपरूपण बल अधिकतम हो"), ("at the supports always", "सदैव आधारों पर"), ("where the deflection is zero", "जहाँ विक्षेप शून्य हो")], "dM/dx = V.", "dM/dx = V।"),
        ("Resilience is the:", "प्रत्यास्थ ऊर्जा (रेज़िलिएंस) है:", ("strain energy stored within the elastic limit", "प्रत्यास्थ सीमा तक संचित विकृति ऊर्जा"), [("ability to resist fracture", "भंजन सहने की क्षमता"), ("ability to be drawn into wires", "तार खींचे जाने की क्षमता"), ("hardness of a material", "पदार्थ की कठोरता")], "Modulus of resilience = σ²/2E.", "रेज़िलिएंस मापांक = σ²/2E।"),
        ("The endurance limit of a material is related to:", "पदार्थ की सहन सीमा संबंधित है:", ("fatigue failure under cyclic loading", "चक्रीय भारण में श्रांति विफलता से"), [("creep at high temperature", "उच्च ताप पर क्रीप से"), ("impact toughness", "आघात दृढ़ता से"), ("hardness only", "केवल कठोरता से")], "Endurance limit – stress below which fatigue does not occur.", "सहन सीमा – वह प्रतिबल जिसके नीचे श्रांति नहीं होती।"),
        ("Creep is the slow deformation of a material under:", "क्रीप किसके अंतर्गत पदार्थ का धीमा विरूपण है?", ("constant stress at high temperature", "उच्च ताप पर स्थिर प्रतिबल"), [("varying stress at low temperature", "निम्न ताप पर परिवर्ती प्रतिबल"), ("impact loading", "आघात भारण"), ("zero stress", "शून्य प्रतिबल")], "Creep – time-dependent strain.", "क्रीप – समय-निर्भर विकृति।"),
    ])

    facts(bank, rng, "mc_machines", "Theory of machines and machine design", "मशीनों का सिद्धांत एवं मशीन अभिकल्प", [
        ("A four-bar chain has how many links and turning pairs?", "चार-छड़ श्रृंखला में कितनी कड़ियाँ एवं घूर्णी युग्म होते हैं?", ("4 links and 4 turning pairs", "4 कड़ियाँ एवं 4 घूर्णी युग्म"), [("3 links and 3 turning pairs", "3 कड़ियाँ एवं 3 घूर्णी युग्म"), ("4 links and 3 turning pairs", "4 कड़ियाँ एवं 3 घूर्णी युग्म"), ("5 links and 4 turning pairs", "5 कड़ियाँ एवं 4 घूर्णी युग्म")], "Four-bar chain – 4 links, 4 pairs.", "चार-छड़ श्रृंखला – 4 कड़ियाँ, 4 युग्म।"),
        ("The number of degrees of freedom of a planar rigid body is:", "समतलीय दृढ़ पिंड की स्वातंत्र्य कोटि है:", "3", ["1", "2", "6"], "Two translations and one rotation.", "दो स्थानांतरण एवं एक घूर्णन।"),
        ("A governor is used to control:", "गवर्नर किसे नियंत्रित करने हेतु प्रयुक्त होता है?", ("the mean speed of an engine under varying load", "परिवर्ती लोड में इंजन की औसत चाल"), [("the temperature of an engine", "इंजन का तापमान"), ("the fuel quality", "ईंधन की गुणवत्ता"), ("the engine vibration only", "केवल इंजन कंपन")], "Governor – speed control.", "गवर्नर – चाल नियंत्रण।"),
        ("A flywheel is used to:", "फ्लाईव्हील का उपयोग किसलिए होता है?", ("smooth out fluctuations of speed during a cycle", "चक्र में चाल के उतार-चढ़ाव को सुचारू करने हेतु"), [("control the mean speed", "औसत चाल नियंत्रित करने हेतु"), ("increase the engine power", "इंजन शक्ति बढ़ाने हेतु"), ("reduce fuel use only", "केवल ईंधन घटाने हेतु")], "Flywheel stores and releases energy.", "फ्लाईव्हील ऊर्जा संचित एवं मुक्त करता है।"),
        ("In a gear pair, the condition of correct meshing requires the gears to have the same:", "गियर युग्म के सही संलग्न होने हेतु गियरों का समान होना आवश्यक है:", ("module (or diametral pitch)", "मॉड्यूल (या व्यासीय पिच)"), [("number of teeth", "दाँतों की संख्या"), ("face width", "फलक चौड़ाई"), ("material", "पदार्थ")], "Equal module/pitch are needed.", "समान मॉड्यूल/पिच आवश्यक है।"),
        ("The standard pressure angle of involute gear teeth is commonly:", "इनवॉल्यूट गियर दाँतों का मानक दाब कोण सामान्यतः है:", "20°", ["10°", "30°", "45°"], "20° full-depth is standard (14.5° older).", "20° पूर्ण-गहराई मानक (14.5° पुराना)।"),
        ("The module of a gear is defined as:", "गियर का मॉड्यूल परिभाषित है:", ("pitch circle diameter / number of teeth", "पिच वृत्त व्यास / दाँतों की संख्या"), [("number of teeth / pitch circle diameter", "दाँतों की संख्या / पिच वृत्त व्यास"), ("pitch circle diameter × teeth", "पिच वृत्त व्यास × दाँत"), ("addendum / dedendum", "एडेंडम / डेडेंडम")], "m = D/T.", "m = D/T।"),
        ("Which gear is used to transmit power between two non-parallel, non-intersecting shafts?", "दो असमांतर, अप्रतिच्छेदी शाफ्टों के बीच शक्ति संचरण हेतु कौन-सा गियर प्रयुक्त होता है?", ("Worm gear", "कृमि (वर्म) गियर"), [("Spur gear", "स्पर गियर"), ("Helical gear on parallel shafts", "समांतर शाफ्ट पर हेलिकल गियर"), ("Rack and pinion on one shaft", "एक शाफ्ट पर रैक-पिनियन")], "Worm gear – shafts at 90°, non-intersecting.", "वर्म गियर – 90° पर, अप्रतिच्छेदी शाफ्ट।"),
        ("A key is used to:", "कीलक (की) का उपयोग किसलिए होता है?", ("prevent relative rotation between a shaft and a hub", "शाफ्ट एवं हब के बीच सापेक्ष घूर्णन रोकने हेतु"), [("increase the shaft diameter", "शाफ्ट का व्यास बढ़ाने हेतु"), ("reduce friction", "घर्षण घटाने हेतु"), ("lubricate bearings", "बेयरिंग चिकनाने हेतु")], "Key – torque transmission.", "की – बल-आघूर्ण संचरण।"),
        ("Which belt drive has no slip and gives a positive drive?", "किस पट्टा चालन में फिसलन नहीं होती और धनात्मक चालन मिलता है?", ("Timing (toothed) belt", "टाइमिंग (दंतुर) पट्टा"), [("Flat belt", "चपटा पट्टा"), ("V-belt", "V-पट्टा"), ("Rope drive", "रस्सी चालन")], "Toothed belts engage like gears.", "दंतुर पट्टे गियर की तरह जुड़ते हैं।"),
        ("The factor of safety is defined as the ratio of:", "सुरक्षा गुणांक का अनुपात है:", ("ultimate (or yield) stress to working stress", "चरम (या यील्ड) प्रतिबल एवं कार्यकारी प्रतिबल"), [("working stress to ultimate stress", "कार्यकारी प्रतिबल एवं चरम प्रतिबल"), ("yield stress to ultimate stress", "यील्ड प्रतिबल एवं चरम प्रतिबल"), ("load to area", "भार एवं क्षेत्रफल")], "FoS = ultimate stress / working stress.", "FoS = चरम प्रतिबल / कार्यकारी प्रतिबल।"),
        ("Rolling-contact bearings compared with sliding bearings have:", "लोटनी (रोलिंग) बेयरिंग की सरकन (स्लाइडिंग) बेयरिंग से तुलना में होता है:", ("lower starting friction", "कम प्रारंभिक घर्षण"), [("higher starting friction", "अधिक प्रारंभिक घर्षण"), ("no noise at high speed", "उच्च चाल पर कोई शोर नहीं"), ("unlimited life", "असीमित आयु")], "Ball/roller bearings – low starting friction.", "बॉल/रोलर बेयरिंग – कम प्रारंभिक घर्षण।"),
    ])

    facts(bank, rng, "mc_materials", "Material science and manufacturing", "पदार्थ विज्ञान एवं विनिर्माण", [
        ("Steel is an alloy of iron with carbon of up to about:", "इस्पात लोहे एवं कार्बन का मिश्रधातु है, कार्बन लगभग तक:", "2%", ["0.02%", "5%", "10%"], "Steel < 2% C; cast iron 2–4.5% C.", "इस्पात < 2% C; ढलवाँ लोहा 2–4.5% C।"),
        ("Which iron has the highest carbon content?", "किस लोहे में कार्बन सर्वाधिक होता है?", ("Cast iron", "ढलवाँ लोहा"), [("Wrought iron", "पिटवाँ लोहा"), ("Mild steel", "मृदु इस्पात"), ("Pure iron", "शुद्ध लोहा")], "Cast iron – 2 to 4.5% carbon.", "ढलवाँ लोहा – 2 से 4.5% कार्बन।"),
        ("Brass is an alloy of:", "पीतल किसका मिश्रधातु है?", ("copper and zinc", "ताँबा एवं जस्ता"), [("copper and tin", "ताँबा एवं टिन"), ("copper and nickel", "ताँबा एवं निकेल"), ("zinc and tin", "जस्ता एवं टिन")], "Brass – Cu + Zn; bronze – Cu + Sn.", "पीतल – Cu + Zn; काँसा – Cu + Sn।"),
        ("Bronze is an alloy of:", "काँसा किसका मिश्रधातु है?", ("copper and tin", "ताँबा एवं टिन"), [("copper and zinc", "ताँबा एवं जस्ता"), ("iron and carbon", "लोहा एवं कार्बन"), ("lead and tin", "सीसा एवं टिन")], "Bronze – Cu + Sn.", "काँसा – Cu + Sn।"),
        ("Stainless steel contains at least about this share of chromium:", "स्टेनलेस स्टील में क्रोमियम कम से कम लगभग कितना होता है?", "10.5%", ["1%", "5%", "25%"], "≥ 10.5% Cr forms a passive oxide layer.", "≥ 10.5% Cr निष्क्रिय ऑक्साइड परत बनाता है।"),
        ("Heat treatment that softens steel and relieves internal stresses is:", "इस्पात को नरम करने एवं आंतरिक प्रतिबल हटाने वाली ऊष्मा उपचार प्रक्रिया है:", ("annealing", "एनीलन"), [("quenching", "क्वेंचिंग"), ("case hardening", "केस कठोरीकरण"), ("tempering only", "केवल टेम्परिंग")], "Annealing – slow cooling.", "एनीलन – धीमा शीतलन।"),
        ("Rapid cooling of heated steel in water or oil is called:", "तप्त इस्पात को जल या तेल में तेज़ी से ठंडा करना कहलाता है:", ("quenching", "क्वेंचिंग"), [("annealing", "एनीलन"), ("normalising", "नॉर्मलाइज़िंग"), ("sintering", "सिन्टरिंग")], "Quenching gives high hardness and brittleness.", "क्वेंचिंग से कठोरता एवं भंगुरता बढ़ती है।"),
        ("Tempering is done after hardening to:", "कठोरीकरण के बाद टेम्परिंग किसलिए की जाती है?", ("reduce brittleness and improve toughness", "भंगुरता घटाने एवं दृढ़ता बढ़ाने हेतु"), [("increase hardness further", "कठोरता और बढ़ाने हेतु"), ("melt the steel", "इस्पात पिघलाने हेतु"), ("remove all carbon", "सारा कार्बन हटाने हेतु")], "Tempering – reheating below the critical temperature.", "टेम्परिंग – क्रांतिक ताप से नीचे पुनः तापन।"),
        ("Which hardness test uses a steel ball indenter?", "कौन-सा कठोरता परीक्षण स्टील बॉल इंडेंटर प्रयोग करता है?", ("Brinell test", "ब्रिनेल परीक्षण"), [("Vickers test", "विकर्स परीक्षण"), ("Rockwell C test", "रॉकवेल C परीक्षण"), ("Mohs test", "मोह्स परीक्षण")], "Brinell – hardened steel/tungsten ball.", "ब्रिनेल – कठोर स्टील/टंगस्टन बॉल।"),
        ("Which hardness test uses a diamond pyramid indenter?", "कौन-सा कठोरता परीक्षण हीरे के पिरामिड इंडेंटर का प्रयोग करता है?", ("Vickers test", "विकर्स परीक्षण"), [("Brinell test", "ब्रिनेल परीक्षण"), ("Charpy test", "चार्पी परीक्षण"), ("Izod test", "इज़ोड परीक्षण")], "Vickers – 136° diamond pyramid.", "विकर्स – 136° हीरक पिरामिड।"),
        ("The Charpy and Izod tests measure:", "चार्पी एवं इज़ोड परीक्षण मापते हैं:", ("impact toughness", "आघात दृढ़ता"), [("hardness", "कठोरता"), ("fatigue life", "श्रांति आयु"), ("creep rate", "क्रीप दर")], "Impact energy absorbed.", "अवशोषित आघात ऊर्जा।"),
        ("Which welding process uses a non-consumable tungsten electrode with an inert gas?", "किस वेल्डिंग में अनुपभोज्य टंगस्टन इलेक्ट्रोड एवं अक्रिय गैस प्रयुक्त होती है?", ("TIG (GTAW) welding", "TIG (GTAW) वेल्डिंग"), [("MIG welding", "MIG वेल्डिंग"), ("Submerged arc welding", "निमज्जित चाप वेल्डिंग"), ("Gas welding", "गैस वेल्डिंग")], "TIG – tungsten inert gas.", "TIG – टंगस्टन अक्रिय गैस।"),
        ("Which gas mixture is used in oxy-acetylene welding?", "ऑक्सी-एसिटिलीन वेल्डिंग में कौन-सी गैस मिश्रण प्रयुक्त होता है?", ("Oxygen and acetylene", "ऑक्सीजन एवं एसिटिलीन"), [("Oxygen and hydrogen", "ऑक्सीजन एवं हाइड्रोजन"), ("Nitrogen and acetylene", "नाइट्रोजन एवं एसिटिलीन"), ("Argon and CO₂", "आर्गन एवं CO₂")], "Flame temperature about 3200 °C.", "ज्वाला ताप लगभग 3200 °C।"),
        ("In casting, a riser is provided to:", "ढलाई में राइज़र किसलिए दिया जाता है?", ("compensate for shrinkage by feeding molten metal", "पिघली धातु देकर सिकुड़न की क्षतिपूर्ति हेतु"), [("let the pattern be removed", "पैटर्न निकालने हेतु"), ("form the core", "कोर बनाने हेतु"), ("cool the mould quickly", "साँचे को शीघ्र ठंडा करने हेतु")], "Riser – feed reservoir.", "राइज़र – पूरक भंडार।"),
        ("Which process produces long, uniform cross-section products by forcing metal through a die?", "डाई से धातु को बलपूर्वक निकालकर लंबे, एकसमान परिच्छेद उत्पाद किस प्रक्रिया से बनते हैं?", ("Extrusion", "एक्सट्रूज़न"), [("Forging", "फोर्जिंग"), ("Casting", "ढलाई"), ("Machining", "मशीनिंग")], "Extrusion – tubes, rods, sections.", "एक्सट्रूज़न – ट्यूब, छड़, खंड।"),
        ("Which machine tool is mainly used to produce flat surfaces with a multi-tooth rotating cutter?", "बहु-दंत घूर्णी कटर से समतल सतह मुख्यतः किस मशीन टूल से बनती है?", ("Milling machine", "मिलिंग मशीन"), [("Lathe", "खराद"), ("Shaper", "शेपर"), ("Drilling machine", "ड्रिलिंग मशीन")], "Milling – rotating multi-point cutter.", "मिलिंग – घूर्णी बहु-बिंदु कटर।"),
        ("In a lathe, the cutting speed is expressed as:", "खराद में कर्तन चाल व्यक्त होती है:", ("πDN/1000 m/min", "πDN/1000 m/min"), [("DN/π m/min", "DN/π m/min"), ("πD/N m/min", "πD/N m/min"), ("N/πD m/min", "N/πD m/min")], "V = πDN/1000 (D in mm, N in rpm).", "V = πDN/1000 (D mm, N rpm)।"),
        ("Taylor's tool life equation is:", "टेलर की औज़ार-आयु समीकरण है:", "VTⁿ = C", ["V/Tⁿ = C", "V + Tⁿ = C", "VⁿT = C"], "V – cutting speed, T – tool life.", "V – कर्तन चाल, T – औज़ार आयु।"),
    ])

    facts(bank, rng, "mc_industrial", "Industrial engineering and production management", "औद्योगिक इंजीनियरी एवं उत्पादन प्रबंधन", [
        ("The economic order quantity (EOQ) formula is:", "आर्थिक आदेश मात्रा (EOQ) सूत्र है:", "√(2DS/H)", ["√(DS/2H)", "2DS/H", "√(2H/DS)"], "D – demand, S – ordering cost, H – holding cost.", "D – मांग, S – आदेश लागत, H – धारण लागत।"),
        ("In ABC analysis of inventory, 'A' items are:", "सूची के ABC विश्लेषण में 'A' मदें हैं:", ("few in number but high in value", "संख्या में कम पर मूल्य में अधिक"), [("many in number and low in value", "संख्या में अधिक, मूल्य में कम"), ("equal in number and value", "संख्या एवं मूल्य में समान"), ("zero-value items", "शून्य मूल्य मदें")], "A: ~10–20% items, ~70% value.", "A: ~10–20% मदें, ~70% मूल्य।"),
        ("Work study consists of:", "कार्य अध्ययन में सम्मिलित हैं:", ("method study and work measurement", "विधि अध्ययन एवं कार्य मापन"), [("inventory control and costing", "सूची नियंत्रण एवं लागत"), ("quality control and maintenance", "गुणवत्ता नियंत्रण एवं रखरखाव"), ("job evaluation and wage plans", "कार्य मूल्यांकन एवं मजदूरी योजनाएँ")], "Work study = method study + time study.", "कार्य अध्ययन = विधि अध्ययन + समय अध्ययन।"),
        ("The Gantt chart is mainly used for:", "गैंट चार्ट मुख्यतः किसके लिए प्रयुक्त होता है?", ("scheduling and progress tracking", "समय-निर्धारण एवं प्रगति अनुवर्तन"), [("finding the break-even point", "सम-विच्छेद बिंदु ज्ञात करने"), ("calculating machine design stress", "मशीन अभिकल्प प्रतिबल निकालने"), ("plotting stress–strain", "प्रतिबल-विकृति आलेख")], "Bar chart against time.", "समय के विरुद्ध पट्टी आलेख।"),
        ("The break-even point is where:", "सम-विच्छेद बिंदु वह है जहाँ:", ("total revenue equals total cost", "कुल आय = कुल लागत"), [("profit is maximum", "लाभ अधिकतम"), ("fixed cost is zero", "स्थिर लागत शून्य"), ("variable cost equals fixed cost", "परिवर्ती लागत = स्थिर लागत")], "No profit, no loss.", "न लाभ, न हानि।"),
        ("Which control chart is used for the number of defects per unit?", "प्रति इकाई दोषों की संख्या हेतु कौन-सा नियंत्रण चार्ट प्रयुक्त होता है?", ("c-chart", "c-चार्ट"), [("X-bar chart", "X-बार चार्ट"), ("R-chart", "R-चार्ट"), ("p-chart", "p-चार्ट")], "c-chart – count of defects.", "c-चार्ट – दोषों की गिनती।"),
        ("The Just-In-Time (JIT) system originated in:", "जस्ट-इन-टाइम (JIT) प्रणाली किस देश में विकसित हुई?", ("Japan (Toyota)", "जापान (टोयोटा)"), [("Germany", "जर्मनी"), ("USA (Ford)", "अमेरिका (फोर्ड)"), ("India", "भारत")], "Toyota Production System.", "टोयोटा उत्पादन प्रणाली।"),
        ("Value engineering mainly aims to:", "मूल्य इंजीनियरी का मुख्य उद्देश्य है:", ("reduce cost while keeping the required function", "आवश्यक कार्य बनाए रखकर लागत घटाना"), [("increase product price", "उत्पाद मूल्य बढ़ाना"), ("reduce quality", "गुणवत्ता घटाना"), ("increase inventory", "सूची बढ़ाना")], "Function at lowest cost.", "न्यूनतम लागत पर कार्य।"),
    ])

    # ---- Computed questions -----------------------------------------------------------
    for N in (100, 300, 500, 1000, 1500):
        for T in (50, 100, 200):
            num(bank, rng, f"A shaft transmits a torque of {T} N·m at {N} rpm. What power does it transmit?", f"एक शाफ्ट {N} rpm पर {T} N·m बल-आघूर्ण संचारित करता है। वह कितनी शक्ति संचारित करता है?",
                round(2 * math.pi * N * T / 60 / 1000, 2), " kW", "P = 2πNT/60.", "P = 2πNT/60।", step=1)
    for d in (20, 30, 40, 50):
        for tau in (40, 60, 80):
            num(bank, rng, f"A solid shaft of diameter {d} mm has a permissible shear stress of {tau} MPa. What torque can it transmit?",
                f"{d} mm व्यास के ठोस शाफ्ट का अनुमेय अपरूपण प्रतिबल {tau} MPa है। वह कितना बल-आघूर्ण संचारित कर सकता है?",
                round(math.pi / 16 * tau * d ** 3 / 1000, 1), " N·m", "T = (π/16)τd³.", "T = (π/16)τd³।", step=20)
    for p, d, t in [(1, 500, 10), (2, 600, 12), (1.5, 400, 8), (2, 1000, 20), (3, 800, 16), (1, 1200, 15)]:
        num(bank, rng, f"A thin cylinder has internal pressure {p} MPa, diameter {d} mm and wall thickness {t} mm. What is the hoop stress?",
            f"पतले बेलन में आंतरिक दाब {p} MPa, व्यास {d} mm एवं दीवार मोटाई {t} mm है। घेरा प्रतिबल क्या है?",
            round(p * d / (2 * t), 2), " MPa", "σ = pd/2t.", "σ = pd/2t।", step=5)
    for mu_deg in (0.2, 0.3, 0.4, 0.5):
        for N in (100, 200, 500):
            num(bank, rng, f"A block with coefficient of friction {mu_deg} rests on a horizontal surface with a normal reaction of {N} N. What is the limiting friction?",
                f"घर्षण गुणांक {mu_deg} वाला ब्लॉक क्षैतिज सतह पर है जिस पर अभिलंब प्रतिक्रिया {N} N है। सीमांत घर्षण क्या है?",
                round(mu_deg * N, 1), " N", "F = μN.", "F = μN।", step=10)
    for D, T in [(60, 20), (80, 40), (100, 25), (120, 30), (150, 50), (200, 40)]:
        num(bank, rng, f"A gear has a pitch circle diameter of {D} mm and {T} teeth. What is its module?", f"एक गियर का पिच वृत्त व्यास {D} mm एवं दाँत {T} हैं। उसका मॉड्यूल क्या है?",
            round(D / T, 2), " mm", "m = D/T.", "m = D/T।", step=1)
    for T1, T2 in [(20, 40), (20, 60), (25, 75), (30, 90), (40, 80), (15, 60)]:
        num(bank, rng, f"A pinion of {T1} teeth drives a gear of {T2} teeth. What is the gear ratio?", f"{T1} दाँतों का पिनियन {T2} दाँतों के गियर को चलाता है। गियर अनुपात क्या है?",
            round(T2 / T1, 2), "", "Gear ratio = T2/T1.", "गियर अनुपात = T2/T1।", step=1)
    for D, N in [(50, 500), (100, 300), (200, 150), (100, 800), (25, 1200), (60, 600)]:
        num(bank, rng, f"A lathe job of diameter {D} mm rotates at {N} rpm. What is the cutting speed?", f"{D} mm व्यास का जॉब {N} rpm पर घूमता है। कर्तन चाल क्या है?",
            round(math.pi * D * N / 1000, 2), " m/min", "V = πDN/1000.", "V = πDN/1000।", step=10)
    for D, S_, H in [(1000, 100, 2), (2000, 50, 4), (1600, 25, 2), (400, 100, 8), (1200, 200, 6), (500, 40, 5)]:
        num(bank, rng, f"Annual demand is {D} units, ordering cost ₹{S_} per order and holding cost ₹{H} per unit per year. What is the EOQ?",
            f"वार्षिक मांग {D} इकाई, आदेश लागत ₹{S_} प्रति आदेश एवं धारण लागत ₹{H} प्रति इकाई प्रति वर्ष है। EOQ क्या है?",
            round(math.sqrt(2 * D * S_ / H)), " units", "EOQ = √(2DS/H).", "EOQ = √(2DS/H)।", step=20, unit_hi=" इकाई")
    for F_, V, P in [(100000, 50, 150), (200000, 100, 200), (60000, 20, 50), (150000, 30, 80)]:
        num(bank, rng, f"Fixed cost is ₹{F_:,}, variable cost ₹{V} per unit and selling price ₹{P} per unit. What is the break-even quantity?",
            f"स्थिर लागत ₹{F_:,}, परिवर्ती लागत ₹{V} प्रति इकाई एवं विक्रय मूल्य ₹{P} प्रति इकाई है। सम-विच्छेद मात्रा क्या है?",
            round(F_ / (P - V)), " units", "BEP = Fixed cost / (price − variable cost).", "BEP = स्थिर लागत / (मूल्य − परिवर्ती लागत)।", step=200, unit_hi=" इकाई")
    for W, P in [(500, 50), (1000, 100), (800, 40), (600, 75), (1200, 100)]:
        num(bank, rng, f"A machine lifts a load of {W} N with an effort of {P} N. What is its mechanical advantage?", f"एक मशीन {P} N प्रयास से {W} N भार उठाती है। उसका यांत्रिक लाभ क्या है?",
            round(W / P, 2), "", "MA = W/P.", "MA = W/P।", step=1)
    for h in (30, 60, 90, 120):
        num(bank, rng, f"A triangle has a height of {h} mm. How far is its centroid from the base?", f"एक त्रिभुज की ऊँचाई {h} mm है। उसका केंद्रक आधार से कितनी दूरी पर है?",
            round(h / 3, 2), " mm", "ȳ = h/3.", "ȳ = h/3।", step=5)

    facts(bank, rng, "mc_more", "More on production, materials and design", "उत्पादन, पदार्थ एवं अभिकल्प पर और", [
        ("Which machine tool is used to produce internal cylindrical surfaces by a rotating multi-point tool called a reamer?", "रीमर नामक घूर्णी बहु-बिंदु औज़ार से आंतरिक बेलनाकार सतह किस मशीन टूल पर बनती है?", ("Drilling machine", "ड्रिलिंग मशीन"), [("Shaper", "शेपर"), ("Planer", "प्लेनर"), ("Hacksaw", "हैकसॉ")], "Reaming finishes a drilled hole.", "रीमिंग से ड्रिल किया छेद परिष्कृत होता है।"),
        ("In grinding, the abrasive commonly used for hardened steel is:", "कठोर इस्पात की ग्राइंडिंग में सामान्यतः प्रयुक्त अपघर्षक है:", ("aluminium oxide", "ऐल्युमिनियम ऑक्साइड"), [("silicon carbide for steel only", "केवल इस्पात हेतु सिलिकॉन कार्बाइड"), ("sand", "रेत"), ("chalk", "चाक")], "Alumina suits steel; SiC suits cast iron and non-ferrous.", "ऐल्युमिना इस्पात हेतु; SiC ढलवाँ लोहा व अलौह हेतु।"),
        ("Which process produces parts from metal powders by compacting and heating?", "धातु चूर्ण को दबाकर एवं गर्म करके पुर्जे किस प्रक्रिया से बनते हैं?", ("Powder metallurgy (sintering)", "चूर्ण धातुकर्म (सिन्टरिंग)"), [("Forging", "फोर्जिंग"), ("Die casting", "डाई कास्टिंग"), ("Rolling", "रोलिंग")], "Sintering bonds the particles.", "सिन्टरिंग कणों को जोड़ती है।"),
        ("In forging, a metal is shaped by:", "फोर्जिंग में धातु का आकार बनता है:", ("compressive forces (hammering or pressing)", "संपीडन बल (हथौड़ा या प्रेस) से"), [("melting and pouring", "पिघलाकर उड़ेलने से"), ("cutting chips", "चिप काटकर"), ("welding sheets", "चादरें वेल्ड कर")], "Hot or cold working.", "तप्त या शीत कार्य।"),
        ("The temperature above which metal is hot worked is its:", "जिस ताप से ऊपर धातु का तप्त कार्य होता है वह है:", ("recrystallisation temperature", "पुनर्क्रिस्टलन ताप"), [("melting temperature", "गलनांक"), ("boiling temperature", "क्वथनांक"), ("room temperature", "कमरे का ताप")], "Hot work – above recrystallisation.", "तप्त कार्य – पुनर्क्रिस्टलन से ऊपर।"),
        ("A fit with a clearance always between the shaft and the hole is a:", "शाफ्ट एवं छेद के बीच सदैव ढिलाई वाला फिट कहलाता है:", ("clearance fit", "क्लियरेंस फिट"), [("interference fit", "अवरोध फिट"), ("transition fit", "संक्रमण फिट"), ("press fit", "प्रेस फिट")], "Running fits are clearance fits.", "चालू फिट क्लियरेंस फिट होते हैं।"),
        ("The hole-basis system keeps the following constant:", "छिद्र-आधार प्रणाली में स्थिर रखा जाता है:", ("the hole size (its lower deviation is zero)", "छिद्र का आकार (निचला विचलन शून्य)"), [("the shaft size", "शाफ्ट का आकार"), ("the clearance", "ढिलाई"), ("the tolerance of the shaft", "शाफ्ट की सहनशीलता")], "H-hole basis.", "H-छिद्र आधार।"),
        ("Which measuring instrument gives accuracy of 0.01 mm using a screw principle?", "पेंच सिद्धांत से 0.01 mm सटीकता कौन-सा यंत्र देता है?", ("Micrometer", "माइक्रोमीटर"), [("Steel rule", "इस्पात पैमाना"), ("Vernier caliper (0.02 mm)", "वर्नियर कैलिपर (0.02 mm)"), ("Dial gauge only", "केवल डायल गेज")], "Micrometer least count 0.01 mm.", "माइक्रोमीटर अल्पतमांक 0.01 mm।"),
        ("The least count of a vernier caliper is:", "वर्नियर कैलिपर का अल्पतमांक है:", "Value of one main scale division − one vernier scale division", ["Value of one main scale division only", "Half the main scale division", "Twice the vernier division"], "LC = 1 MSD − 1 VSD.", "LC = 1 MSD − 1 VSD।"),
        ("The strongest type of welded joint for tension is a:", "तनन हेतु सर्वाधिक सुदृढ़ वेल्ड जोड़ है:", ("full-penetration butt joint", "पूर्ण-भेदन बट जोड़"), [("fillet lap joint", "फिलेट लैप जोड़"), ("spot weld", "स्पॉट वेल्ड"), ("tack weld", "टैक वेल्ड")], "Butt welds transmit load directly.", "बट वेल्ड सीधे भार संचरित करते हैं।"),
        ("Which law relates the volume change of a gas at constant temperature to its pressure?", "स्थिर ताप पर गैस के आयतन एवं दाब का संबंध कौन-सा नियम बताता है?", ("Boyle's law", "बॉयल का नियम"), [("Charles's law", "चार्ल्स का नियम"), ("Gay-Lussac's law", "गे-लुसाक का नियम"), ("Avogadro's law", "अवोगाद्रो का नियम")], "PV = constant.", "PV = नियत।"),
        ("Friction force is independent of the area of contact. This is a law of:", "घर्षण बल संपर्क क्षेत्रफल पर निर्भर नहीं करता। यह किसका नियम है?", ("dry (Coulomb) friction", "शुष्क (कूलॉम) घर्षण"), [("viscous friction", "श्यान घर्षण"), ("rolling friction only", "केवल लोटन घर्षण"), ("fluid friction", "तरल घर्षण")], "Coulomb friction laws.", "कूलॉम घर्षण नियम।"),
        ("The angle of repose is the maximum angle of an inclined plane at which a body:", "विश्राम कोण आनत तल का वह अधिकतम कोण है जिस पर पिंड:", ("just remains at rest without sliding", "बिना फिसले ठीक विश्राम में रहता है"), [("slides with acceleration", "त्वरण से फिसलता है"), ("rolls freely", "स्वतंत्र लुढ़कता है"), ("starts floating", "तैरने लगता है")], "Angle of repose = angle of friction.", "विश्राम कोण = घर्षण कोण।"),
        ("A body is in equilibrium when the resultant force and resultant moment on it are:", "किसी पिंड पर परिणामी बल एवं परिणामी आघूर्ण कब होने पर वह संतुलन में है?", ("both zero", "दोनों शून्य"), [("both maximum", "दोनों अधिकतम"), ("equal to each other but non-zero", "परस्पर बराबर पर अशून्य"), ("only the force zero", "केवल बल शून्य")], "ΣF = 0 and ΣM = 0.", "ΣF = 0 एवं ΣM = 0।"),
    ])

    for P, A in [(10, 100), (20, 200), (50, 250), (100, 500), (60, 300), (200, 400)]:
        num(bank, rng, f"A bar of cross-section {A} mm² carries an axial load of {P} kN. What is the stress?", f"{A} mm² परिच्छेद की छड़ पर {P} kN अक्षीय भार है। प्रतिबल क्या है?",
            round(P * 1000 / A, 2), " MPa", "σ = P/A.", "σ = P/A।", step=10)
    for M, d in [(200, 40), (400, 50), (600, 60), (1000, 80), (150, 30)]:
        num(bank, rng, f"A circular beam of diameter {d} mm carries a bending moment of {M} N·m. What is the maximum bending stress?", f"{d} mm व्यास की वृत्ताकार बीम पर बंकन आघूर्ण {M} N·m है। अधिकतम बंकन प्रतिबल क्या है?",
            round(32 * M * 1000 / (math.pi * d ** 3), 2), " MPa", "σ = 32M/(πd³).", "σ = 32M/(πd³)।", step=10)
    for d1, d2 in [(100, 300), (150, 450), (200, 400), (250, 500), (120, 360), (100, 500)]:
        num(bank, rng, f"A belt drive has a driver pulley of {d1} mm and a driven pulley of {d2} mm (no slip). What is the speed ratio N₁/N₂?", f"पट्टा चालन में चालक पुली {d1} mm एवं चालित पुली {d2} mm है (फिसलन नहीं)। चाल अनुपात N₁/N₂ क्या है?",
            round(d2 / d1, 2), "", "N₁/N₂ = d₂/d₁.", "N₁/N₂ = d₂/d₁।", step=1)
    for N1, T1, T2 in [(1500, 20, 60), (1200, 25, 50), (1800, 30, 90), (900, 20, 80), (1440, 24, 72), (1000, 15, 45)]:
        num(bank, rng, f"A pinion of {T1} teeth runs at {N1} rpm and drives a gear of {T2} teeth. What is the gear speed?", f"{T1} दाँतों का पिनियन {N1} rpm पर चलकर {T2} दाँतों के गियर को चलाता है। गियर की चाल क्या है?",
            round(N1 * T1 / T2, 1), " rpm", "N₂ = N₁ × T₁/T₂.", "N₂ = N₁ × T₁/T₂।", step=50)
    for W, mu in [(200, 0.2), (400, 0.25), (500, 0.3), (1000, 0.1), (800, 0.35), (600, 0.15)]:
        num(bank, rng, f"A body of weight {W} N rests on a rough horizontal plane with μ = {mu}. What horizontal force is needed to just move it?", f"{W} N भार का पिंड μ = {mu} वाले खुरदरे क्षैतिज तल पर रखा है। उसे चलाने हेतु कितना क्षैतिज बल चाहिए?",
            round(W * mu, 1), " N", "F = μW.", "F = μW।", step=10)
    for mass, v in [(2, 3), (5, 4), (10, 2), (4, 5), (3, 6)]:
        num(bank, rng, f"What is the kinetic energy of a {mass} kg body moving at {v} m/s?", f"{v} m/s से गतिशील {mass} kg पिंड की गतिज ऊर्जा क्या है?",
            0.5 * mass * v * v, " J", "KE = ½mv².", "KE = ½mv²।", step=5)
    for I, w in [(2, 10), (5, 20), (10, 30), (1, 100), (4, 15)]:
        num(bank, rng, f"A flywheel of moment of inertia {I} kg·m² rotates at {w} rad/s. What is its kinetic energy?", f"{I} kg·m² जड़त्व आघूर्ण का फ्लाईव्हील {w} rad/s से घूमता है। उसकी गतिज ऊर्जा क्या है?",
            0.5 * I * w * w, " J", "KE = ½Iω².", "KE = ½Iω²।", step=50)

    # ---- Second round: more computed practice --------------------------------------
    for P in (50, 100, 200):
        for L in (1, 2, 3):
            for A in (250, 500):
                num(bank, rng, f"A steel rod ({A} mm², E = 200 GPa) of length {L} m carries a pull of {P} kN. What is its extension?", f"इस्पात छड़ ({A} mm², E = 200 GPa) की लंबाई {L} m है और उस पर {P} kN खिंचाव है। इसका प्रसार क्या है?",
                    round(P * 1000 * L * 1000 / (A * 200000), 3), " mm", "δ = PL/AE.", "δ = PL/AE।", step=0.5)
    for T, d in [(100, 20), (200, 30), (300, 40), (500, 50), (150, 25), (400, 35), (250, 30), (800, 60), (120, 20), (600, 45), (350, 40), (1000, 70)]:
        num(bank, rng, f"A solid shaft of diameter {d} mm carries a torque of {T} N·m. What is the maximum shear stress?", f"{d} mm व्यास के ठोस शाफ्ट पर {T} N·m बल-आघूर्ण है। अधिकतम अपरूपण प्रतिबल क्या है?",
            round(16 * T * 1000 / (math.pi * d ** 3), 2), " MPa", "τ = 16T/(πd³).", "τ = 16T/(πd³)।", step=10)
    for M, b, d in [(2, 50, 100), (4, 60, 120), (6, 80, 150), (3, 40, 100), (5, 100, 150), (8, 100, 200), (1.5, 30, 80), (10, 120, 220), (2.5, 50, 120), (12, 150, 250), (7, 70, 160), (9, 90, 180)]:
        num(bank, rng, f"A rectangular beam {b} mm × {d} mm carries a bending moment of {M} kN·m. What is the maximum bending stress?", f"{b} mm × {d} mm आयताकार बीम पर बंकन आघूर्ण {M} kN·m है। अधिकतम बंकन प्रतिबल क्या है?",
            round(6 * M * 1e6 / (b * d * d), 2), " MPa", "σ = 6M/(bd²).", "σ = 6M/(bd²)।", step=10)
    for d in (20, 40, 50, 60, 80, 100):
        num(bank, rng, f"What is the moment of inertia of a solid circular section of diameter {d} mm about its diameter?", f"{d} mm व्यास के ठोस वृत्ताकार परिच्छेद का व्यास के सापेक्ष जड़त्व आघूर्ण क्या है?",
            round(math.pi * d ** 4 / 64), " mm⁴", "I = πd⁴/64.", "I = πd⁴/64।", step=max(1000, round(math.pi * d ** 4 / 64 * 0.2)))
    for W, k in [(100, 20), (200, 25), (50, 10), (300, 60), (150, 30), (80, 16), (500, 100), (120, 40)]:
        num(bank, rng, f"A spring of stiffness {k} N/mm carries a load of {W} N. What is its deflection?", f"{k} N/mm कठोरता का स्प्रिंग {W} N भार वहन करता है। उसका विक्षेप क्या है?",
            round(W / k, 2), " mm", "δ = W/k.", "δ = W/k।", step=1)
    for k1, k2 in [(10, 10), (20, 30), (5, 20), (40, 60), (15, 10), (12, 4), (30, 30), (8, 24)]:
        num(bank, rng, f"Two springs of stiffness {k1} N/mm and {k2} N/mm are in parallel. What is the equivalent stiffness?", f"{k1} N/mm एवं {k2} N/mm के दो स्प्रिंग समांतर में हैं। तुल्य कठोरता क्या है?",
            k1 + k2, " N/mm", "k = k₁ + k₂.", "k = k₁ + k₂।", step=5)
        num(bank, rng, f"Two springs of stiffness {k1} N/mm and {k2} N/mm are in series. What is the equivalent stiffness?", f"{k1} N/mm एवं {k2} N/mm के दो स्प्रिंग श्रेणी में हैं। तुल्य कठोरता क्या है?",
            round(k1 * k2 / (k1 + k2), 2), " N/mm", "k = k₁k₂/(k₁ + k₂).", "k = k₁k₂/(k₁ + k₂)।", step=2)
    for D, N in [(0.2, 1000), (0.3, 600), (0.5, 300), (0.4, 750), (0.1, 1440), (0.25, 960), (0.6, 400), (0.15, 1200), (0.35, 500), (0.45, 800), (0.8, 250), (0.12, 1500)]:
        num(bank, rng, f"A pulley of diameter {D} m rotates at {N} rpm. What is the belt speed?", f"{D} m व्यास की पुली {N} rpm पर घूमती है। पट्टे की चाल क्या है?",
            round(math.pi * D * N / 60, 2), " m/s", "v = πDN/60.", "v = πDN/60।", step=2)
    for T1, T2, v in [(1000, 400, 10), (800, 300, 12), (1500, 500, 8), (600, 200, 15), (2000, 800, 10), (1200, 450, 9), (900, 300, 20), (700, 250, 6)]:
        num(bank, rng, f"A belt has tight-side tension {T1} N, slack-side tension {T2} N and speed {v} m/s. What power does it transmit?", f"पट्टे में कसी ओर तनाव {T1} N, ढीली ओर {T2} N एवं चाल {v} m/s है। वह कितनी शक्ति संचारित करता है?",
            round((T1 - T2) * v / 1000, 2), " kW", "P = (T₁ − T₂)v.", "P = (T₁ − T₂)v।", step=1)
    for m, r, N in [(2, 0.5, 60), (5, 0.4, 120), (1, 1, 30), (3, 0.3, 300), (10, 0.2, 100), (4, 0.6, 90), (2, 0.25, 600), (6, 0.5, 60), (8, 0.1, 500), (1.5, 0.8, 45), (7, 0.35, 200), (12, 0.15, 150)]:
        w = 2 * math.pi * N / 60
        num(bank, rng, f"A mass of {m} kg moves in a circle of radius {r} m at {N} rpm. What is the centrifugal force?", f"{m} kg का द्रव्यमान {r} m त्रिज्या के वृत्त में {N} rpm पर घूमता है। अपकेंद्री बल क्या है?",
            round(m * w * w * r, 1), " N", "F = mω²r.", "F = mω²r।", step=max(5, round(m * w * w * r * 0.2)))
    for F_, v in [(100, 5), (200, 3), (500, 2), (50, 10), (1000, 1.5), (300, 4), (80, 8), (250, 6)]:
        num(bank, rng, f"A force of {F_} N moves a body at a steady {v} m/s. What power is developed?", f"{F_} N बल एक पिंड को {v} m/s की समान चाल से चलाता है। कितनी शक्ति उत्पन्न होती है?",
            F_ * v, " W", "P = F × v.", "P = F × v।", step=50)
    for out, inp in [(8, 10), (45, 50), (30, 40), (72, 90), (60, 75), (9, 12), (36, 48), (15, 20)]:
        num(bank, rng, f"A machine takes {inp} kW of input and gives {out} kW of output. What is its efficiency in percent?", f"एक मशीन {inp} kW निवेश लेकर {out} kW निर्गत देती है। दक्षता प्रतिशत में क्या है?",
            round(out / inp * 100, 1), "%", "η = output/input × 100.", "η = निर्गत/निवेश × 100।", step=5)
    for u, a, s in [(0, 2, 25), (10, 1, 50), (5, 3, 16), (0, 5, 40), (20, 2, 84), (8, 4, 18), (0, 10, 45), (15, 3, 30)]:
        num(bank, rng, f"A body starts with {u} m/s and accelerates at {a} m/s² over {s} m. What is its final velocity?", f"एक पिंड {u} m/s से चलकर {a} m/s² त्वरण से {s} m चलता है। अंतिम वेग क्या है?",
            round(math.sqrt(u * u + 2 * a * s), 2), " m/s", "v² = u² + 2as.", "v² = u² + 2as।", step=2)
    for u, a, t in [(0, 2, 5), (10, 2, 4), (5, 3, 6), (0, 4, 10), (20, 1, 8), (2, 5, 3), (15, 2, 10), (0, 9.81, 3)]:
        num(bank, rng, f"A body with initial speed {u} m/s accelerates at {a} m/s² for {t} s. What distance does it cover?", f"{u} m/s प्रारंभिक चाल वाला पिंड {a} m/s² से {t} s तक त्वरित होता है। वह कितनी दूरी तय करता है?",
            round(u * t + 0.5 * a * t * t, 2), " m", "s = ut + ½at².", "s = ut + ½at²।", step=5)
    for m, a in [(2, 5), (10, 2), (5, 4), (50, 0.5), (1.5, 8), (20, 3), (100, 0.2), (7, 6)]:
        num(bank, rng, f"What force accelerates a {m} kg body at {a} m/s²?", f"{m} kg के पिंड को {a} m/s² से त्वरित करने हेतु कितना बल चाहिए?",
            round(m * a, 2), " N", "F = ma.", "F = ma।", step=5)
    for L, f, N in [(100, 0.2, 500), (200, 0.25, 400), (150, 0.3, 300), (60, 0.1, 600), (300, 0.5, 250), (120, 0.2, 480), (90, 0.15, 450), (240, 0.4, 300), (50, 0.25, 200), (180, 0.3, 600), (75, 0.2, 750), (400, 0.5, 400)]:
        num(bank, rng, f"A job of length {L} mm is turned with feed {f} mm/rev at {N} rpm. How long does one cut take?", f"{L} mm लंबे जॉब की {f} mm/रेव फीड एवं {N} rpm पर टर्निंग की जाती है। एक कट में कितना समय लगता है?",
            round(L / (f * N), 3), " min", "t = L/(f × N).", "t = L/(f × N)।", step=0.2)
    for V, D in [(60, 50), (80, 100), (100, 40), (120, 60), (40, 25), (90, 75), (50, 80), (70, 120), (30, 20), (150, 100), (45, 30), (110, 90)]:
        num(bank, rng, f"What spindle speed gives a cutting speed of {V} m/min on a {D} mm diameter job?", f"{D} mm व्यास के जॉब पर {V} m/min कर्तन चाल हेतु स्पिंडल चाल क्या होगी?",
            round(1000 * V / (math.pi * D)), " rpm", "N = 1000V/(πD).", "N = 1000V/(πD)।", step=100)
    for V1, T1, V2 in [(60, 90, 80), (50, 120, 70), (100, 30, 120), (80, 60, 100), (40, 200, 60), (70, 100, 90), (120, 20, 150), (90, 45, 110)]:
        num(bank, rng, f"With Taylor's n = 0.25, a tool lasts {T1} min at {V1} m/min. What life will it have at {V2} m/min?", f"टेलर के n = 0.25 के साथ औज़ार {V1} m/min पर {T1} min चलता है। {V2} m/min पर उसकी आयु क्या होगी?",
            round(T1 * (V1 / V2) ** 4, 1), " min", "V₁T₁ⁿ = V₂T₂ⁿ.", "V₁T₁ⁿ = V₂T₂ⁿ।", step=10)
    for V, I, v in [(20, 200, 4), (24, 250, 5), (30, 300, 6), (18, 180, 3), (22, 220, 5), (28, 280, 7), (25, 150, 5), (15, 100, 2)]:
        num(bank, rng, f"An arc welder works at {V} V, {I} A with a travel speed of {v} mm/s. What is the heat input per unit length?", f"आर्क वेल्डर {V} V, {I} A पर {v} mm/s यात्रा चाल से कार्य करता है। प्रति इकाई लंबाई ऊष्मा निवेश क्या है?",
            round(V * I / v / 1000, 3), " kJ/mm", "H = VI/v.", "H = VI/v।", step=0.2)
    for y, w in [(250, 50), (300, 100), (400, 200), (350, 70), (500, 250), (280, 40), (600, 300), (240, 120), (360, 90), (420, 140), (450, 150), (320, 80)]:
        num(bank, rng, f"A member has yield stress {y} MPa and working stress {w} MPa. What is the factor of safety?", f"किसी अवयव का यील्ड प्रतिबल {y} MPa एवं कार्यकारी प्रतिबल {w} MPa है। सुरक्षा गुणांक क्या है?",
            round(y / w, 2), "", "FoS = yield stress / working stress.", "FoS = यील्ड प्रतिबल / कार्यकारी प्रतिबल।", step=0.5)
    for y, fos in [(250, 2), (300, 3), (400, 4), (500, 2.5), (350, 1.75), (600, 3), (240, 1.5), (450, 2.25)]:
        num(bank, rng, f"A material has yield stress {y} MPa and the factor of safety is {fos}. What is the allowable stress?", f"किसी पदार्थ का यील्ड प्रतिबल {y} MPa एवं सुरक्षा गुणांक {fos} है। अनुमेय प्रतिबल क्या है?",
            round(y / fos, 2), " MPa", "Allowable stress = yield / FoS.", "अनुमेय प्रतिबल = यील्ड / FoS।", step=10)
    for n, d, tau in [(2, 20, 60), (3, 16, 70), (4, 20, 50), (2, 25, 80), (5, 12, 60), (3, 20, 65), (6, 16, 55), (4, 25, 75)]:
        num(bank, rng, f"A riveted joint has {n} rivets of {d} mm diameter, each with shear strength {tau} MPa. What load can it carry in shear?", f"रिवेट जोड़ में {d} mm व्यास के {n} रिवेट हैं, प्रत्येक की अपरूपण सामर्थ्य {tau} MPa है। अपरूपण में वह कितना भार सह सकता है?",
            round(n * math.pi / 4 * d * d * tau / 1000, 2), " kN", "P = n × (π/4)d² × τ.", "P = n × (π/4)d² × τ।", step=10)
    for cyc, in_ in [(2, 0), (3, 0), (5, 0), (1.5, 0), (4, 0), (0.5, 0), (6, 0), (2.5, 0)]:
        num(bank, rng, f"A machine has a cycle time of {cyc} minutes per piece. How many pieces does it produce in an 8-hour shift?", f"एक मशीन का चक्र समय {cyc} मिनट प्रति पीस है। 8 घंटे की पाली में वह कितने पीस बनाती है?",
            round(480 / cyc), "", "Output = shift minutes / cycle time.", "उत्पादन = पाली मिनट / चक्र समय।", step=20, unit_hi="")
    for nt, al in [(10, 10), (12, 15), (8, 20), (15, 12), (20, 5), (6, 25), (9, 8), (14, 10)]:
        num(bank, rng, f"The normal time of a job is {nt} min and the allowance is {al}%. What is the standard time?", f"किसी कार्य का सामान्य समय {nt} min एवं भत्ता {al}% है। मानक समय क्या है?",
            round(nt * (1 + al / 100), 2), " min", "Standard time = normal time × (1 + allowance).", "मानक समय = सामान्य समय × (1 + भत्ता)।", step=1)
    for d, L, SS in [(50, 7, 5), (40, 10, 10), (30, 5, 20), (100, 3, 8), (25, 15, 5), (60, 4, 12), (80, 6, 9), (20, 20, 3)]:
        num(bank, rng, f"Daily demand is {d} units, lead time {L} days and safety stock {SS} units. What is the reorder point?", f"दैनिक मांग {d} इकाई, पूर्ति समय {L} दिन एवं सुरक्षा भंडार {SS} इकाई है। पुनःआदेश बिंदु क्या है?",
            d * L + SS, " units", "ROP = demand × lead time + safety stock.", "ROP = मांग × पूर्ति समय + सुरक्षा भंडार।", step=20, unit_hi=" इकाई")
    return bank
