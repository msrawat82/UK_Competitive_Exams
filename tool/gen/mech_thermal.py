"""Mechanical engineering, thermal and fluid paper: thermodynamics, fluid machinery,
heat transfer, engines, turbines, power plants, refrigeration and air conditioning.
Formulas are standard textbook results; numeric answers are computed."""
import math

from .common import Bank, new_rng
from .eng import F, facts, group, num

S = "mech_thermal"


def build():
    rng = new_rng(S)
    bank = Bank(S, "emth")

    group(bank, rng, "mt_formulas", "Thermal engineering: formulas", "तापीय इंजीनियरी: सूत्र", [
        F("first law of thermodynamics for a closed system", "बंद निकाय हेतु ऊष्मागतिकी का प्रथम नियम", "Q = ΔU + W"),
        F("ideal gas equation", "आदर्श गैस समीकरण", "PV = mRT"),
        F("efficiency of the Carnot cycle between T₁ (source) and T₂ (sink)", "T₁ (स्रोत) एवं T₂ (सिंक) के बीच कार्नो चक्र की दक्षता", "1 − T₂/T₁"),
        F("COP of a refrigerator working between T_L and T_H (Carnot)", "T_L एवं T_H के बीच कार्यरत (कार्नो) रेफ्रिजरेटर का COP", "T_L/(T_H − T_L)"),
        F("COP of a heat pump working between T_L and T_H (Carnot)", "T_L एवं T_H के बीच कार्यरत (कार्नो) ऊष्मा पंप का COP", "T_H/(T_H − T_L)"),
        F("relation between COP of a heat pump and a refrigerator", "ऊष्मा पंप एवं रेफ्रिजरेटर के COP में संबंध", "COP(HP) = COP(R) + 1"),
        F("Otto cycle efficiency (compression ratio r, ratio of specific heats γ)", "ऑटो चक्र दक्षता (संपीडन अनुपात r, विशिष्ट ऊष्मा अनुपात γ)", "1 − 1/r^(γ−1)"),
        F("relation between Cp, Cv and R for an ideal gas", "आदर्श गैस के लिए Cp, Cv एवं R में संबंध", "Cp − Cv = R"),
        F("Fourier's law of heat conduction", "ऊष्मा चालन का फूरियर नियम", "q = −kA(dT/dx)"),
        F("Newton's law of cooling (convection)", "न्यूटन का शीतलन नियम (संवहन)", "Q = hA(Ts − T∞)"),
        F("Stefan–Boltzmann law for a black body", "कृष्णिका हेतु स्टीफ़न-बोल्ट्ज़मान नियम", "E = σT⁴"),
        F("thermal resistance of a plane wall (thickness L, conductivity k, area A)", "समतल दीवार (मोटाई L, चालकता k, क्षेत्रफल A) का ऊष्मीय प्रतिरोध", "L/(kA)"),
        F("power of a pump (flow Q, head H, density ρ, efficiency η)", "पंप की शक्ति (प्रवाह Q, शीर्ष H, घनत्व ρ, दक्षता η)", "ρgQH/η"),
        F("power developed by a turbine from flow Q at head H", "प्रवाह Q एवं शीर्ष H पर टरबाइन द्वारा उत्पन्न शक्ति", "ρgQHη"),
        F("indicated power of a four-stroke engine (pm mean pressure, L stroke, A area, N rpm, n cylinders)", "चार-स्ट्रोक इंजन की सूचित शक्ति (pm माध्य दाब, L स्ट्रोक, A क्षेत्रफल, N rpm, n सिलिंडर)", "pm L A (N/2) n"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "mt_thermo", "Thermodynamics: laws and cycles", "ऊष्मागतिकी: नियम एवं चक्र", [
        ("The zeroth law of thermodynamics deals with:", "ऊष्मागतिकी का शून्यवाँ नियम संबंधित है:", ("thermal equilibrium and temperature", "ऊष्मीय साम्य एवं तापमान से"), [("conservation of energy", "ऊर्जा संरक्षण से"), ("entropy increase", "एंट्रॉपी वृद्धि से"), ("absolute zero", "परम शून्य से")], "Basis of temperature measurement.", "तापमान मापन का आधार।"),
        ("The Kelvin–Planck statement of the second law denies:", "द्वितीय नियम का केल्विन-प्लांक कथन किसे नकारता है?", ("a heat engine with 100% efficiency", "100% दक्षता वाले ऊष्मा इंजन को"), [("energy conservation", "ऊर्जा संरक्षण को"), ("heat flow from hot to cold", "गर्म से ठंडे में ऊष्मा प्रवाह को"), ("work conversion to heat", "कार्य के ऊष्मा में रूपांतरण को")], "No engine converts all heat to work.", "कोई इंजन सारी ऊष्मा कार्य में नहीं बदलता।"),
        ("The Clausius statement says that heat cannot flow spontaneously from:", "क्लॉसियस कथन के अनुसार ऊष्मा स्वतः नहीं बहती:", ("a cold body to a hot body", "ठंडे पिंड से गर्म पिंड की ओर"), [("a hot body to a cold body", "गर्म पिंड से ठंडे पिंड की ओर"), ("a solid to a liquid", "ठोस से द्रव की ओर"), ("a gas to a solid", "गैस से ठोस की ओर")], "Refrigeration needs work input.", "प्रशीतन में कार्य निवेश चाहिए।"),
        ("The entropy of an isolated system:", "विलगित निकाय की एंट्रॉपी:", ("never decreases", "कभी घटती नहीं"), [("always decreases", "सदैव घटती है"), ("is always zero", "सदैव शून्य रहती है"), ("equals its enthalpy", "एन्थैल्पी के बराबर होती है")], "ΔS ≥ 0 for isolated systems.", "विलगित निकाय में ΔS ≥ 0।"),
        ("Which cycle is the most efficient between two fixed temperature limits?", "दो निश्चित ताप सीमाओं के बीच सर्वाधिक दक्ष चक्र कौन-सा है?", ("Carnot cycle", "कार्नो चक्र"), [("Otto cycle", "ऑटो चक्र"), ("Diesel cycle", "डीज़ल चक्र"), ("Rankine cycle", "रैंकिन चक्र")], "Carnot – reversible limit.", "कार्नो – उत्क्रमणीय सीमा।"),
        ("The Otto cycle consists of:", "ऑटो चक्र में होते हैं:", ("two isentropic and two constant-volume processes", "दो समएन्ट्रॉपिक एवं दो स्थिर-आयतन प्रक्रम"), [("two isentropic and two constant-pressure processes", "दो समएन्ट्रॉपिक एवं दो स्थिर-दाब प्रक्रम"), ("two isothermal and two isentropic processes", "दो समतापी एवं दो समएन्ट्रॉपिक प्रक्रम"), ("four isothermal processes", "चार समतापी प्रक्रम")], "Otto – constant-volume heat addition.", "ऑटो – स्थिर-आयतन पर ऊष्मा संचार।"),
        ("The Diesel cycle has heat addition at:", "डीज़ल चक्र में ऊष्मा संचार होता है:", ("constant pressure", "स्थिर दाब पर"), [("constant volume", "स्थिर आयतन पर"), ("constant temperature", "स्थिर ताप पर"), ("constant entropy", "स्थिर एंट्रॉपी पर")], "Diesel – constant-pressure heat addition.", "डीज़ल – स्थिर दाब पर ऊष्मा संचार।"),
        ("For the same compression ratio, the more efficient cycle is the:", "समान संपीडन अनुपात पर अधिक दक्ष चक्र है:", ("Otto cycle", "ऑटो चक्र"), [("Diesel cycle", "डीज़ल चक्र"), ("They are equal", "दोनों समान"), ("Neither has efficiency", "किसी की दक्षता नहीं")], "Otto > Diesel at equal r.", "समान r पर Otto > Diesel।"),
        ("The Rankine cycle is the ideal cycle of a:", "रैंकिन चक्र किसका आदर्श चक्र है?", ("steam power plant", "भाप विद्युत संयंत्र"), [("petrol engine", "पेट्रोल इंजन"), ("gas turbine", "गैस टरबाइन"), ("refrigerator", "रेफ्रिजरेटर")], "Rankine – steam.", "रैंकिन – भाप।"),
        ("The Brayton cycle is the ideal cycle of a:", "ब्रेटन चक्र किसका आदर्श चक्र है?", ("gas turbine", "गैस टरबाइन"), [("steam turbine", "भाप टरबाइन"), ("diesel engine", "डीज़ल इंजन"), ("vapour compression plant", "वाष्प संपीडन संयंत्र")], "Brayton – gas turbine.", "ब्रेटन – गैस टरबाइन।"),
        ("The critical point of water occurs at about:", "जल का क्रांतिक बिंदु लगभग किस पर होता है?", "374 °C and 221 bar", ["100 °C and 1 bar", "200 °C and 50 bar", "500 °C and 300 bar"], "At the critical point liquid and vapour are indistinguishable.", "क्रांतिक बिंदु पर द्रव एवं वाष्प में अंतर नहीं रहता।"),
        ("The triple point of water is at:", "जल का त्रिक बिंदु है:", "0.01 °C", ["0 °C", "4 °C", "100 °C"], "273.16 K, 0.006 bar.", "273.16 K, 0.006 bar।"),
        ("For a perfect gas undergoing an isothermal process:", "आदर्श गैस के समतापी प्रक्रम में:", ("PV = constant", "PV = नियत"), [("PVᵞ = constant", "PVᵞ = नियत"), ("P/T = constant", "P/T = नियत"), ("V/T = constant", "V/T = नियत")], "Boyle's law.", "बॉयल का नियम।"),
        ("For a reversible adiabatic process of a perfect gas:", "आदर्श गैस के उत्क्रमणीय रुद्धोष्म प्रक्रम में:", ("PVᵞ = constant", "PVᵞ = नियत"), [("PV = constant", "PV = नियत"), ("P/V = constant", "P/V = नियत"), ("PV² = constant", "PV² = नियत")], "γ = Cp/Cv.", "γ = Cp/Cv।"),
    ])

    facts(bank, rng, "mt_fluid_machines", "Fluid mechanics and fluid machinery", "द्रव यांत्रिकी एवं द्रव मशीनें", [
        ("Which turbine is an impulse turbine?", "कौन-सा टरबाइन आवेग (इम्पल्स) टरबाइन है?", ("Pelton wheel", "पेल्टन व्हील"), [("Francis turbine", "फ्रांसिस टरबाइन"), ("Kaplan turbine", "कैप्लान टरबाइन"), ("Propeller turbine", "प्रोपेलर टरबाइन")], "Pelton – high head, impulse.", "पेल्टन – उच्च शीर्ष, आवेग।"),
        ("Which turbine is suitable for low heads and large discharge?", "निम्न शीर्ष एवं अधिक प्रवाह हेतु कौन-सा टरबाइन उपयुक्त है?", ("Kaplan turbine", "कैप्लान टरबाइन"), [("Pelton wheel", "पेल्टन व्हील"), ("Francis turbine at 500 m head", "500 m शीर्ष पर फ्रांसिस टरबाइन"), ("Steam turbine", "भाप टरबाइन")], "Kaplan – axial flow, low head.", "कैप्लान – अक्षीय प्रवाह, निम्न शीर्ष।"),
        ("Which turbine is a mixed-flow reaction turbine?", "कौन-सा मिश्रित-प्रवाह प्रतिक्रिया टरबाइन है?", ("Francis turbine", "फ्रांसिस टरबाइन"), [("Pelton wheel", "पेल्टन व्हील"), ("Kaplan turbine", "कैप्लान टरबाइन"), ("Turgo turbine", "टर्गो टरबाइन")], "Francis – medium head, radial-axial.", "फ्रांसिस – मध्यम शीर्ष, अरीय-अक्षीय।"),
        ("The phenomenon of vapour bubbles forming and collapsing in a pump or turbine is called:", "पंप या टरबाइन में वाष्प बुलबुलों के बनने-फूटने की परिघटना कहलाती है:", ("cavitation", "गुहिकायन (कैविटेशन)"), [("priming", "प्राइमिंग"), ("water hammer", "जल-हथौड़ा"), ("surging", "सर्जिंग")], "Cavitation damages blades.", "कैविटेशन ब्लेड को क्षति पहुँचाता है।"),
        ("A centrifugal pump must be primed before starting to:", "अपकेंद्री पंप चालू करने से पहले प्राइमिंग क्यों आवश्यक है?", ("remove air from the casing and suction pipe", "आवरण एवं चूषण पाइप से हवा निकालने हेतु"), [("increase the speed", "चाल बढ़ाने हेतु"), ("cool the motor", "मोटर ठंडी करने हेतु"), ("reduce delivery head", "निर्गम शीर्ष घटाने हेतु")], "Air-bound pump cannot lift water.", "हवा भरा पंप पानी नहीं उठाता।"),
        ("A reciprocating pump is best suited for:", "प्रत्यागामी पंप किसके लिए सर्वोत्तम है?", ("high head and low discharge", "उच्च शीर्ष एवं कम प्रवाह"), [("low head and high discharge", "निम्न शीर्ष एवं अधिक प्रवाह"), ("very large flow only", "केवल बहुत अधिक प्रवाह"), ("gases only", "केवल गैसों")], "Positive displacement.", "धनात्मक विस्थापन।"),
        ("The specific speed of a turbine is the speed of a geometrically similar turbine that:", "टरबाइन की विशिष्ट चाल उस ज्यामितीय सदृश टरबाइन की चाल है जो:", ("develops unit power under unit head", "इकाई शीर्ष पर इकाई शक्ति उत्पन्न करे"), [("develops unit torque", "इकाई बल-आघूर्ण उत्पन्न करे"), ("has unit diameter", "इकाई व्यास का हो"), ("runs at unit flow", "इकाई प्रवाह पर चले")], "Ns = N√P / H^(5/4).", "Ns = N√P / H^(5/4)।"),
        ("A hydraulic ram works on the principle of:", "हाइड्रॉलिक रैम किस सिद्धांत पर कार्य करता है?", ("water hammer (sudden stoppage of flow)", "जल-हथौड़ा (प्रवाह का अचानक रुकना)"), [("capillary action", "केशिका क्रिया"), ("Bernoulli's equation only", "केवल बर्नूली समीकरण"), ("buoyancy", "उत्प्लावन")], "Uses the pressure surge to lift a small part of the water.", "दाब उछाल से थोड़े जल को ऊपर उठाता है।"),
        ("Pascal's law is the basis of the:", "पास्कल का नियम किसका आधार है?", ("hydraulic press", "हाइड्रॉलिक प्रेस"), [("steam engine", "भाप इंजन"), ("venturimeter", "वेंचुरीमीटर"), ("Pelton wheel", "पेल्टन व्हील")], "Pressure transmitted equally.", "दाब समान रूप से संचरित।"),
    ])

    facts(bank, rng, "mt_engines", "IC engines, power plants and heat transfer", "IC इंजन, विद्युत संयंत्र एवं ऊष्मा अंतरण", [
        ("In a four-stroke engine, one power stroke occurs in how many crankshaft revolutions?", "चार-स्ट्रोक इंजन में एक शक्ति स्ट्रोक कितने क्रैंकशाफ्ट घूर्णन में होता है?", "2", ["1", "4", "0.5"], "4 strokes = 2 revolutions.", "4 स्ट्रोक = 2 घूर्णन।"),
        ("The compression ratio of a petrol engine is typically:", "पेट्रोल इंजन का संपीडन अनुपात सामान्यतः होता है:", "6 to 10", ["14 to 22", "1 to 3", "30 to 40"], "Diesel engines: 14–22.", "डीज़ल इंजन: 14–22।"),
        ("The compression ratio of a diesel engine is typically:", "डीज़ल इंजन का संपीडन अनुपात सामान्यतः होता है:", "14 to 22", ["6 to 10", "2 to 4", "30 to 40"], "Higher ratio ignites the fuel by compression.", "उच्च अनुपात संपीडन से ईंधन जलाता है।"),
        ("The octane number measures the:", "ऑक्टेन संख्या किसे मापती है?", ("knock resistance of petrol", "पेट्रोल का नॉक प्रतिरोध"), [("ignition quality of diesel", "डीज़ल की ज्वलन गुणवत्ता"), ("viscosity of oil", "तेल की श्यानता"), ("flash point", "ज्वलन बिंदु")], "Higher octane – less knock.", "अधिक ऑक्टेन – कम नॉक।"),
        ("The cetane number measures the:", "सीटेन संख्या किसे मापती है?", ("ignition quality of diesel", "डीज़ल की ज्वलन गुणवत्ता"), [("knock resistance of petrol", "पेट्रोल का नॉक प्रतिरोध"), ("density of fuel", "ईंधन का घनत्व"), ("calorific value", "ऊष्मीय मान")], "Higher cetane – shorter ignition delay.", "अधिक सीटेन – कम ज्वलन विलंब।"),
        ("A carburettor is used in:", "कार्बोरेटर किसमें प्रयुक्त होता है?", ("a petrol (SI) engine", "पेट्रोल (SI) इंजन"), [("a diesel (CI) engine", "डीज़ल (CI) इंजन"), ("a steam engine", "भाप इंजन"), ("a gas turbine", "गैस टरबाइन")], "Mixes air and petrol.", "वायु एवं पेट्रोल मिलाता है।"),
        ("Which engine has a fuel injector but no spark plug?", "किस इंजन में फ्यूल इंजेक्टर होता है पर स्पार्क प्लग नहीं?", ("Diesel (CI) engine", "डीज़ल (CI) इंजन"), [("Petrol (SI) engine", "पेट्रोल (SI) इंजन"), ("Wankel engine", "वैंकेल इंजन"), ("Two-stroke petrol engine", "दो-स्ट्रोक पेट्रोल इंजन")], "CI – compression ignition.", "CI – संपीडन ज्वलन।"),
        ("Which working fluid is commonly used in vapour compression refrigeration plants?", "वाष्प संपीडन प्रशीतन संयंत्रों में सामान्यतः कौन-सा कार्यकारी द्रव प्रयुक्त होता है?", ("Refrigerant such as R134a", "R134a जैसा प्रशीतक"), [("Water only", "केवल जल"), ("Air only", "केवल वायु"), ("Steam", "भाप")], "Refrigerants evaporate at low temperature.", "प्रशीतक निम्न ताप पर वाष्पित होते हैं।"),
        ("In a vapour compression refrigerator, heat is absorbed in the:", "वाष्प संपीडन रेफ्रिजरेटर में ऊष्मा कहाँ अवशोषित होती है?", ("evaporator", "वाष्पित्र (इवैपोरेटर)"), [("condenser", "संघनित्र"), ("compressor", "संपीडक"), ("expansion valve", "प्रसार वाल्व")], "Evaporator – cooling effect.", "इवैपोरेटर – शीतलन प्रभाव।"),
        ("One ton of refrigeration is equal to:", "एक टन प्रशीतन बराबर है:", "3.5 kW (about 211 kJ/min)", ["1 kW", "10 kW", "35 kW"], "1 TR = 3.517 kW.", "1 TR = 3.517 kW।"),
        ("The wet bulb temperature is always ___ the dry bulb temperature (unsaturated air).", "असंतृप्त वायु में आर्द्र बल्ब ताप सदैव शुष्क बल्ब ताप से ___ होता है।", ("lower than", "कम"), [("higher than", "अधिक"), ("equal to", "बराबर"), ("double", "दोगुना")], "They are equal only at saturation.", "संतृप्ति पर ही दोनों बराबर होते हैं।"),
        ("In which mode does heat transfer occur without any material medium?", "बिना किसी माध्यम के ऊष्मा अंतरण किस विधि से होता है?", ("Radiation", "विकिरण"), [("Conduction", "चालन"), ("Convection", "संवहन"), ("Condensation", "संघनन")], "Radiation travels through vacuum.", "विकिरण निर्वात में चलता है।"),
        ("The Prandtl number is the ratio of:", "प्रांडटल संख्या किसका अनुपात है?", ("momentum diffusivity to thermal diffusivity", "संवेग विसरणशीलता एवं ऊष्मीय विसरणशीलता"), [("inertia force to viscous force", "जड़त्व बल एवं श्यान बल"), ("convective to conductive heat transfer", "संवहन एवं चालन ऊष्मा अंतरण"), ("buoyancy to viscous force", "उत्प्लावन एवं श्यान बल")], "Pr = μcp/k.", "Pr = μcp/k।"),
        ("The Nusselt number is the ratio of:", "नसेल्ट संख्या किसका अनुपात है?", ("convective to conductive heat transfer", "संवहन एवं चालन ऊष्मा अंतरण"), [("momentum to thermal diffusivity", "संवेग एवं ऊष्मीय विसरणशीलता"), ("inertia to viscous force", "जड़त्व एवं श्यान बल"), ("gravity to viscous force", "गुरुत्व एवं श्यान बल")], "Nu = hL/k.", "Nu = hL/k।"),
        ("In a parallel-flow heat exchanger compared with counter-flow (same area and flow rates):", "समांतर-प्रवाह ऊष्मा विनिमायक की समान क्षेत्रफल एवं प्रवाह पर प्रति-प्रवाह से तुलना में:", ("counter-flow is more effective", "प्रति-प्रवाह अधिक प्रभावी है"), [("parallel flow is more effective", "समांतर प्रवाह अधिक प्रभावी है"), ("both are equal always", "दोनों सदैव बराबर"), ("neither transfers heat", "कोई ऊष्मा अंतरित नहीं करता")], "Counter-flow gives a larger mean temperature difference.", "प्रति-प्रवाह में औसत तापांतर अधिक।"),
        ("A boiler's 'mountings' include the:", "बॉयलर के 'माउंटिंग' में सम्मिलित हैं:", ("safety valve and water level gauge", "सुरक्षा वाल्व एवं जल स्तर सूचक"), [("economiser and superheater", "इकोनॉमाइज़र एवं सुपरहीटर"), ("air pre-heater", "वायु पूर्व-तापक"), ("feed pump only", "केवल फ़ीड पंप")], "Economiser, superheater, air pre-heater are 'accessories'.", "इकोनॉमाइज़र, सुपरहीटर, एयर प्री-हीटर 'सहायक' हैं।"),
    ])

    # ---- Computed questions -----------------------------------------------------------
    for T1, T2 in [(600, 300), (800, 400), (1000, 300), (500, 300), (900, 300), (1200, 300), (700, 350), (1000, 500)]:
        num(bank, rng, f"A Carnot engine works between {T1} K and {T2} K. What is its efficiency in percent?", f"एक कार्नो इंजन {T1} K एवं {T2} K के बीच कार्य करता है। उसकी दक्षता प्रतिशत में क्या है?",
            round((1 - T2 / T1) * 100, 1), "%", "η = 1 − T₂/T₁.", "η = 1 − T₂/T₁।", step=5)
    for TL, TH in [(250, 300), (260, 310), (270, 300), (255, 305), (263, 303), (273, 313)]:
        num(bank, rng, f"A Carnot refrigerator works between {TL} K and {TH} K. What is its COP?", f"एक कार्नो रेफ्रिजरेटर {TL} K एवं {TH} K के बीच कार्य करता है। उसका COP क्या है?",
            round(TL / (TH - TL), 2), "", "COP = T_L/(T_H − T_L).", "COP = T_L/(T_H − T_L)।", step=1)
    for r in (6, 7, 8, 9, 10):
        num(bank, rng, f"What is the air-standard efficiency of an Otto cycle with compression ratio {r} (γ = 1.4)?", f"संपीडन अनुपात {r} वाले ऑटो चक्र की वायु-मानक दक्षता क्या है (γ = 1.4)?",
            round((1 - 1 / r ** 0.4) * 100, 1), "%", "η = 1 − 1/r^(γ−1).", "η = 1 − 1/r^(γ−1)।", step=3)
    for T in (27, 127, 227, 327, 0, 100):
        num(bank, rng, f"Convert {T} °C to kelvin.", f"{T} °C को केल्विन में बदलिए।", T + 273, " K", "T(K) = T(°C) + 273.", "T(K) = T(°C) + 273।", step=10)
    for k, A, dT, L in [(0.8, 10, 30, 0.2), (1.2, 5, 40, 0.1), (50, 0.5, 100, 0.05), (0.04, 20, 20, 0.1), (200, 0.1, 50, 0.02), (0.5, 8, 25, 0.25)]:
        num(bank, rng, f"A plane wall of conductivity {k} W/m·K, area {A} m² and thickness {L} m has a temperature difference of {dT} K. What is the heat flow by conduction?",
            f"{k} W/m·K चालकता, {A} m² क्षेत्रफल एवं {L} m मोटाई की दीवार पर तापांतर {dT} K है। चालन से ऊष्मा प्रवाह क्या है?",
            round(k * A * dT / L, 1), " W", "Q = kAΔT/L.", "Q = kAΔT/L।", step=20)
    for h, A, dT in [(10, 2, 30), (25, 1, 40), (50, 0.5, 60), (100, 0.2, 50), (15, 4, 20), (5, 10, 25)]:
        num(bank, rng, f"A surface of {A} m² with convection coefficient {h} W/m²·K has a surface-to-fluid temperature difference of {dT} K. What is the heat transfer rate?",
            f"{A} m² सतह का संवहन गुणांक {h} W/m²·K है एवं सतह-द्रव तापांतर {dT} K है। ऊष्मा अंतरण दर क्या है?",
            round(h * A * dT, 1), " W", "Q = hAΔT.", "Q = hAΔT।", step=50)
    for Q, H, eta in [(0.05, 20, 0.7), (0.1, 30, 0.75), (0.02, 15, 0.6), (0.2, 10, 0.8), (0.08, 25, 0.65)]:
        num(bank, rng, f"A pump delivers {Q} m³/s of water against a head of {H} m with efficiency {eta}. What input power is required?",
            f"एक पंप {H} m शीर्ष के विरुद्ध {Q} m³/s जल पहुँचाता है एवं उसकी दक्षता {eta} है। आवश्यक निवेश शक्ति क्या है?",
            round(9.81 * Q * H / eta, 2), " kW", "P = ρgQH/η (ρ = 1000 kg/m³).", "P = ρgQH/η (ρ = 1000 kg/m³)।", step=2)
    for pm, L, A_cm2, N, n in [(6, 0.1, 80, 3000, 4), (8, 0.12, 60, 2400, 4), (5, 0.09, 50, 3600, 2), (7, 0.11, 70, 2000, 6)]:
        A = A_cm2 / 1e4
        ip = pm * 1e5 * L * A * (N / 2 / 60) * n / 1000
        num(bank, rng, f"A four-stroke engine has {n} cylinders, mean effective pressure {pm} bar, stroke {L} m, piston area {A_cm2} cm² and speed {N} rpm. What is its indicated power?",
            f"चार-स्ट्रोक इंजन में {n} सिलिंडर, माध्य प्रभावी दाब {pm} bar, स्ट्रोक {L} m, पिस्टन क्षेत्रफल {A_cm2} cm² एवं चाल {N} rpm है। सूचित शक्ति क्या है?",
            round(ip, 2), " kW", "IP = pm L A (N/2) n.", "IP = pm L A (N/2) n।", step=2)
    for cop_load in [(7, 3.5), (3.5, 3.5), (10.5, 3.5), (14, 3.5), (17.5, 3.5), (35, 3.5)]:
        kw, per = cop_load
        num(bank, rng, f"A cooling load of {kw} kW is equal to how many tons of refrigeration (1 TR = {per} kW)?", f"{kw} kW शीतलन भार कितने टन प्रशीतन के बराबर है (1 TR = {per} kW)?",
            round(kw / per, 2), " TR", "TR = kW / 3.5.", "TR = kW / 3.5।", step=1)
    for m, cp, dT in [(2, 4.18, 30), (5, 4.18, 20), (10, 4.18, 10), (1, 1.0, 100), (3, 0.5, 80), (4, 0.9, 50)]:
        num(bank, rng, f"How much heat is needed to raise the temperature of {m} kg of a substance (specific heat {cp} kJ/kg·K) by {dT} K?",
            f"{m} kg पदार्थ (विशिष्ट ऊष्मा {cp} kJ/kg·K) का ताप {dT} K बढ़ाने हेतु कितनी ऊष्मा चाहिए?",
            round(m * cp * dT, 1), " kJ", "Q = m c ΔT.", "Q = m c ΔT।", step=20)
    for P, V, m_T in [(100, 0.5, 300), (200, 0.5, 300), (101.3, 1, 300), (150, 2, 350)]:
        mass = P * V / (0.287 * m_T)
        num(bank, rng, f"What mass of air (R = 0.287 kJ/kg·K) occupies {V} m³ at {P} kPa and {m_T} K?", f"{P} kPa एवं {m_T} K पर {V} m³ आयतन में वायु (R = 0.287 kJ/kg·K) का द्रव्यमान क्या है?",
            round(mass, 3), " kg", "m = PV/RT.", "m = PV/RT।", step=0.2)

    facts(bank, rng, "mt_more", "Steam, nozzles, psychrometry and refrigerants", "भाप, नोज़ल, आर्द्रतामिति एवं प्रशीतक", [
        ("Dryness fraction of steam is the ratio of:", "भाप की शुष्कता भिन्न का अनुपात है:", ("mass of dry vapour to total mass of the mixture", "शुष्क वाष्प का द्रव्यमान एवं मिश्रण का कुल द्रव्यमान"), [("mass of water to mass of vapour", "जल का द्रव्यमान एवं वाष्प का द्रव्यमान"), ("volume of vapour to volume of water", "वाष्प का आयतन एवं जल का आयतन"), ("pressure to temperature", "दाब एवं ताप")], "x = m_vapour / (m_vapour + m_liquid).", "x = m_वाष्प / (m_वाष्प + m_द्रव)।"),
        ("Superheated steam is steam heated:", "अतितप्त (सुपरहीटेड) भाप वह है जो गर्म की गई हो:", ("above its saturation temperature at the same pressure", "समान दाब पर संतृप्ति ताप से ऊपर"), [("below its saturation temperature", "संतृप्ति ताप से नीचे"), ("at its triple point", "त्रिक बिंदु पर"), ("at atmospheric pressure only", "केवल वायुमंडलीय दाब पर")], "Superheat adds sensible heat after full evaporation.", "पूर्ण वाष्पन के बाद संवेद्य ऊष्मा जोड़ी जाती है।"),
        ("A converging nozzle can deliver at most:", "अभिसारी नोज़ल अधिकतम दे सकता है:", ("sonic velocity at its throat (choked flow)", "गले पर ध्वनि वेग (अवरुद्ध प्रवाह)"), [("supersonic velocity", "अति-ध्वनिक वेग"), ("zero velocity", "शून्य वेग"), ("twice the sonic velocity", "ध्वनि वेग का दोगुना")], "Supersonic exit needs a converging-diverging nozzle.", "अति-ध्वनिक निर्गम हेतु अभिसारी-अपसारी नोज़ल चाहिए।"),
        ("In a steam turbine, reheating of steam mainly:", "भाप टरबाइन में पुनःतापन मुख्यतः:", ("reduces moisture at the turbine exit and raises work output", "टरबाइन निर्गम पर नमी घटाता एवं कार्य बढ़ाता है"), [("lowers the boiler pressure", "बॉयलर दाब घटाता है"), ("increases condenser pressure", "संघनित्र दाब बढ़ाता है"), ("removes the need for a pump", "पंप की आवश्यकता हटाता है")], "Reheat cycle.", "पुनःतापन चक्र।"),
        ("The function of a condenser in a steam power plant is to:", "भाप विद्युत संयंत्र में संघनित्र का कार्य है:", ("condense exhaust steam to water at low pressure", "निर्वात भाप को निम्न दाब पर जल में बदलना"), [("heat the feed water", "भरण जल गर्म करना"), ("raise steam pressure", "भाप दाब बढ़ाना"), ("burn the fuel", "ईंधन जलाना")], "Low back pressure raises turbine work.", "निम्न पश्च-दाब से टरबाइन कार्य बढ़ता है।"),
        ("A boiler economiser is used to:", "बॉयलर इकोनॉमाइज़र का उपयोग है:", ("preheat feed water using flue gases", "ग्रिप गैसों से भरण जल पूर्वतप्त करना"), [("superheat steam", "भाप को अतितप्त करना"), ("remove ash", "राख हटाना"), ("measure steam pressure", "भाप दाब मापना")], "Waste heat recovery.", "अपशिष्ट ऊष्मा पुनर्प्राप्ति।"),
        ("The relative humidity of air is the ratio of:", "वायु की आपेक्षिक आर्द्रता का अनुपात है:", ("partial pressure of vapour to saturation pressure at the same temperature", "वाष्प का आंशिक दाब एवं उसी ताप पर संतृप्ति दाब"), [("mass of vapour to mass of air", "वाष्प का द्रव्यमान एवं वायु का द्रव्यमान"), ("wet bulb to dry bulb temperature", "आर्द्र बल्ब एवं शुष्क बल्ब ताप"), ("dew point to wet bulb temperature", "ओस बिंदु एवं आर्द्र बल्ब ताप")], "φ = pv / ps.", "φ = pv / ps।"),
        ("At the dew point temperature, the relative humidity of air is:", "ओस बिंदु ताप पर वायु की आपेक्षिक आर्द्रता होती है:", "100%", ["0%", "50%", "75%"], "Air is just saturated.", "वायु ठीक संतृप्त होती है।"),
        ("Sensible cooling of air changes its:", "वायु के संवेद्य शीतलन में बदलता है:", ("dry bulb temperature at constant humidity ratio", "स्थिर आर्द्रता अनुपात पर शुष्क बल्ब ताप"), [("humidity ratio at constant temperature", "स्थिर ताप पर आर्द्रता अनुपात"), ("dew point only", "केवल ओस बिंदु"), ("pressure only", "केवल दाब")], "Horizontal line on the psychrometric chart.", "आर्द्रतामापी चार्ट पर क्षैतिज रेखा।"),
        ("Which refrigerant is commonly called R-717?", "R-717 किस प्रशीतक को कहते हैं?", ("Ammonia", "अमोनिया"), [("Carbon dioxide", "कार्बन डाइऑक्साइड"), ("Water", "जल"), ("Propane", "प्रोपेन")], "R-717 = NH₃; R-744 = CO₂; R-718 = water.", "R-717 = NH₃; R-744 = CO₂; R-718 = जल।"),
        ("Which refrigerant is called R-744?", "R-744 किस प्रशीतक को कहते हैं?", ("Carbon dioxide", "कार्बन डाइऑक्साइड"), [("Ammonia", "अमोनिया"), ("Water", "जल"), ("Methane", "मेथेन")], "R-744 = CO₂.", "R-744 = CO₂।"),
        ("In a vapour absorption refrigeration system, the compressor is replaced by:", "वाष्प अवशोषण प्रशीतन प्रणाली में संपीडक के स्थान पर होता है:", ("an absorber, pump and generator", "अवशोषक, पंप एवं जनित्र"), [("a larger condenser", "बड़ा संघनित्र"), ("a turbine", "टरबाइन"), ("an air heater", "वायु तापक")], "Heat-driven cycle; typical pair: NH₃–water.", "ऊष्मा-चालित चक्र; सामान्य जोड़ी: NH₃-जल।"),
        ("The expansion valve (throttle) in a refrigeration cycle gives:", "प्रशीतन चक्र में प्रसार वाल्व (थ्रॉटल) देता है:", ("a pressure drop at constant enthalpy", "स्थिर एन्थैल्पी पर दाब पतन"), [("a pressure rise", "दाब वृद्धि"), ("a temperature rise", "ताप वृद्धि"), ("work output", "कार्य निर्गम")], "Isenthalpic throttling.", "समएन्थैल्पिक थ्रॉटलिंग।"),
        ("The SI unit of specific heat capacity is:", "विशिष्ट ऊष्मा धारिता का SI मात्रक है:", "J/kg·K", ["J/kg", "W/m·K", "J/K only"], "c = Q/(m ΔT).", "c = Q/(m ΔT)।"),
        ("The SI unit of thermal conductivity is:", "ऊष्मीय चालकता का SI मात्रक है:", "W/m·K", ["J/kg·K", "W/m²·K", "kJ/kg"], "k in W/m·K.", "k का मात्रक W/m·K।"),
        ("The SI unit of the convection heat transfer coefficient is:", "संवहन ऊष्मा अंतरण गुणांक का SI मात्रक है:", "W/m²·K", ["W/m·K", "J/kg·K", "W/K"], "h in W/m²·K.", "h का मात्रक W/m²·K।"),
        ("The emissivity of a perfect black body is:", "आदर्श कृष्णिका की उत्सर्जकता होती है:", "1", ["0", "0.5", "0.9"], "Black body – perfect absorber and emitter.", "कृष्णिका – पूर्ण अवशोषक एवं उत्सर्जक।"),
        ("The fins on a surface are used to:", "किसी सतह पर पंख (फिन) किसलिए लगाए जाते हैं?", ("increase the area for heat transfer", "ऊष्मा अंतरण का क्षेत्रफल बढ़ाने हेतु"), [("decrease the heat transfer", "ऊष्मा अंतरण घटाने हेतु"), ("reduce the weight only", "केवल भार घटाने हेतु"), ("increase surface temperature only", "केवल सतह ताप बढ़ाने हेतु")], "Extended surfaces.", "विस्तारित सतहें।"),
        ("In a gas turbine plant, the working fluid is:", "गैस टरबाइन संयंत्र में कार्यकारी द्रव है:", ("air and combustion gases", "वायु एवं दहन गैसें"), [("steam only", "केवल भाप"), ("refrigerant", "प्रशीतक"), ("water only", "केवल जल")], "Brayton cycle.", "ब्रेटन चक्र।"),
        ("Which governing method is used for a Pelton wheel?", "पेल्टन व्हील में कौन-सा शासन (गवर्निंग) प्रयुक्त होता है?", ("Spear (needle) valve and deflector", "स्पीयर (सुई) वाल्व एवं विक्षेपक"), [("Guide vanes only", "केवल निर्देशक पंख"), ("Throttle valve in suction", "चूषण में थ्रॉटल वाल्व"), ("Flywheel", "फ्लाईव्हील")], "Jet size is controlled by the spear.", "स्पीयर द्वारा धार का आकार नियंत्रित होता है।"),
        ("A draft tube in a reaction turbine is used to:", "प्रतिक्रिया टरबाइन में ड्राफ्ट ट्यूब किसलिए होती है?", ("discharge water to the tail race and recover head by pressure recovery", "जल को पुच्छ नाली तक छोड़ने एवं दाब पुनर्प्राप्ति से शीर्ष पाने हेतु"), [("increase the speed", "चाल बढ़ाने हेतु"), ("cool the generator", "जनित्र ठंडा करने हेतु"), ("remove silt only", "केवल गाद हटाने हेतु")], "Gradually diverging pipe.", "क्रमशः अपसारी पाइप।"),
        ("The efficiency of a two-stroke engine's scavenging relates to:", "दो-स्ट्रोक इंजन में स्कैवेंजिंग का संबंध है:", ("clearing exhaust gases from the cylinder", "सिलिंडर से निकास गैसें हटाने से"), [("cooling the piston only", "केवल पिस्टन ठंडा करने से"), ("igniting the charge", "आवेश जलाने से"), ("measuring torque", "बल-आघूर्ण मापने से")], "Scavenging – replace burnt gases with fresh charge.", "स्कैवेंजिंग – जली गैसों की जगह ताज़ा आवेश।"),
    ])

    for T1 in (500, 700, 900, 1200, 1500):
        for T2 in (300, 400):
            num(bank, rng, f"A heat engine works as a Carnot engine between {T1} K and {T2} K. What is the efficiency in percent?", f"एक ऊष्मा इंजन {T1} K एवं {T2} K के बीच कार्नो इंजन की तरह कार्य करता है। दक्षता प्रतिशत में क्या है?",
                round((1 - T2 / T1) * 100, 1), "%", "η = 1 − T₂/T₁.", "η = 1 − T₂/T₁।", step=5)
    for TL, TH in [(250, 300), (260, 310), (270, 300), (255, 305), (263, 303), (273, 313)]:
        num(bank, rng, f"A Carnot heat pump works between {TL} K and {TH} K. What is its COP?", f"एक कार्नो ऊष्मा पंप {TL} K एवं {TH} K के बीच कार्य करता है। उसका COP क्या है?",
            round(TH / (TH - TL), 2), "", "COP(HP) = T_H/(T_H − T_L).", "COP(HP) = T_H/(T_H − T_L)।", step=1)
    for T in (300, 400, 500, 600, 1000):
        num(bank, rng, f"A black body is at {T} K. What energy does it emit per unit area per second (σ = 5.67 × 10⁻⁸ W/m²K⁴)?", f"एक कृष्णिका {T} K पर है। प्रति इकाई क्षेत्रफल प्रति सेकंड वह कितनी ऊर्जा उत्सर्जित करती है (σ = 5.67 × 10⁻⁸ W/m²K⁴)?",
            round(5.67e-8 * T ** 4, 1), " W/m²", "E = σT⁴.", "E = σT⁴।", step=max(50, round(5.67e-8 * T ** 4 * 0.1)))
    for Q, H, eta in [(5, 100, 0.9), (10, 80, 0.88), (20, 50, 0.85), (8, 120, 0.9), (15, 60, 0.92)]:
        num(bank, rng, f"A turbine receives {Q} m³/s of water at a net head of {H} m with efficiency {eta}. What power does it develop?", f"एक टरबाइन को {H} m नेट शीर्ष पर {Q} m³/s जल मिलता है और दक्षता {eta} है। वह कितनी शक्ति उत्पन्न करती है?",
            round(9.81 * Q * H * eta, 1), " kW", "P = ρgQHη.", "P = ρgQHη।", step=500)
    for W, Qin in [(30, 100), (40, 120), (25, 80), (200, 500), (150, 450), (60, 150)]:
        num(bank, rng, f"A heat engine does {W} kJ of work for {Qin} kJ of heat supplied. What is its thermal efficiency in percent?", f"एक ऊष्मा इंजन {Qin} kJ ऊष्मा लेकर {W} kJ कार्य करता है। ऊष्मीय दक्षता प्रतिशत में क्या है?",
            round(W / Qin * 100, 1), "%", "η = W/Q.", "η = W/Q।", step=5)
    for P1, V1 in [(100, 1), (200, 0.5), (300, 0.2), (150, 2)]:
        num(bank, rng, f"{V1} m³ of an ideal gas at {P1} kPa expands isothermally to double its volume. What is the work done?", f"{P1} kPa पर {V1} m³ आदर्श गैस समतापीय रूप से अपना आयतन दोगुना कर लेती है। किया गया कार्य क्या है?",
            round(P1 * V1 * math.log(2), 1), " kJ", "W = P₁V₁ ln(V₂/V₁).", "W = P₁V₁ ln(V₂/V₁)।", step=10)
    for r in (5, 11, 12):
        num(bank, rng, f"What is the air-standard efficiency of an Otto cycle with compression ratio {r} (γ = 1.4)?", f"संपीडन अनुपात {r} वाले ऑटो चक्र की वायु-मानक दक्षता क्या है (γ = 1.4)?",
            round((1 - 1 / r ** 0.4) * 100, 1), "%", "η = 1 − 1/r^(γ−1).", "η = 1 − 1/r^(γ−1)।", step=3)

    for m, cp, dT in [(6, 4.18, 15), (8, 4.18, 25), (2, 0.9, 120), (1, 0.5, 200), (7, 1.0, 60), (12, 4.18, 5)]:
        num(bank, rng, f"How much heat is needed to raise {m} kg of a substance (specific heat {cp} kJ/kg·K) through {dT} K?",
            f"{m} kg पदार्थ (विशिष्ट ऊष्मा {cp} kJ/kg·K) का ताप {dT} K बढ़ाने हेतु कितनी ऊष्मा चाहिए?",
            round(m * cp * dT, 1), " kJ", "Q = m c ΔT.", "Q = m c ΔT।", step=20)
    for m_air, T in [(1, 300), (2, 350), (1, 400), (3, 300)]:
        num(bank, rng, f"What is the pressure of {m_air} kg of air (R = 0.287 kJ/kg·K) in a 1 m³ tank at {T} K?",
            f"1 m³ टंकी में {T} K पर {m_air} kg वायु (R = 0.287 kJ/kg·K) का दाब क्या है?",
            round(m_air * 0.287 * T, 1), " kPa", "P = mRT/V.", "P = mRT/V।", step=10)

    # ---- Second round: more computed practice --------------------------------------
    for m, T, P in [(1, 300, 100), (2, 300, 200), (1, 400, 200), (3, 350, 300), (2, 500, 400), (5, 300, 500), (4, 320, 160), (0.5, 600, 150)]:
        num(bank, rng, f"What volume does {m} kg of air (R = 0.287 kJ/kg·K) occupy at {P} kPa and {T} K?", f"{P} kPa एवं {T} K पर {m} kg वायु (R = 0.287 kJ/kg·K) कितना आयतन घेरती है?",
            round(m * 0.287 * T / P, 3), " m³", "V = mRT/P.", "V = mRT/P।", step=0.2)
    for P, T in [(100, 300), (200, 300), (101.3, 288), (500, 350), (300, 400), (150, 273), (250, 320), (1000, 500)]:
        num(bank, rng, f"What is the density of air (R = 0.287 kJ/kg·K) at {P} kPa and {T} K?", f"{P} kPa एवं {T} K पर वायु का घनत्व (R = 0.287 kJ/kg·K) क्या है?",
            round(P / (0.287 * T), 3), " kg/m³", "ρ = P/RT.", "ρ = P/RT।", step=0.3)
    for P1, V1, P2, V2, n in [(500, 0.1, 100, 0.3, 1.3), (600, 0.2, 150, 0.6, 1.25), (800, 0.05, 200, 0.15, 1.3), (400, 0.1, 100, 0.25, 1.2), (1000, 0.1, 200, 0.4, 1.35), (300, 0.5, 100, 1.2, 1.3), (700, 0.1, 100, 0.5, 1.4), (900, 0.2, 300, 0.45, 1.25)]:
        num(bank, rng, f"A gas expands polytropically (n = {n}) from {P1} kPa, {V1} m³ to {P2} kPa, {V2} m³. What is the work done?", f"एक गैस बहुदिशीय (n = {n}) रूप से {P1} kPa, {V1} m³ से {P2} kPa, {V2} m³ तक प्रसारित होती है। किया गया कार्य क्या है?",
            round((P1 * V1 - P2 * V2) / (n - 1), 1), " kJ", "W = (P₁V₁ − P₂V₂)/(n − 1).", "W = (P₁V₁ − P₂V₂)/(n − 1)।", step=10)
    for T1 in (300, 320):
        for r in (4, 6, 8, 10, 16):
            num(bank, rng, f"Air at {T1} K is compressed isentropically through a pressure-volume ratio of {r} (γ = 1.4). What is the final temperature?", f"{T1} K की वायु का समएन्ट्रॉपिक संपीडन आयतन अनुपात {r} तक होता है (γ = 1.4)। अंतिम ताप क्या है?",
                round(T1 * r ** 0.4, 1), " K", "T₂ = T₁ r^(γ−1).", "T₂ = T₁ r^(γ−1)।", step=40)
    for P, dV in [(100, 0.5), (200, 0.3), (150, 1), (300, 0.2), (500, 0.1), (120, 0.75), (250, 0.4), (101.3, 2)]:
        num(bank, rng, f"A gas expands at constant pressure {P} kPa through {dV} m³. What work does it do?", f"एक गैस {P} kPa स्थिर दाब पर {dV} m³ फैलती है। वह कितना कार्य करती है?",
            round(P * dV, 2), " kJ", "W = PΔV.", "W = PΔV।", step=10)
    for m, c, T1, T2 in [(1, 4.18, 300, 350), (2, 4.18, 300, 330), (1, 1.0, 300, 600), (3, 0.5, 400, 800), (2, 4.18, 280, 320), (5, 1.0, 300, 450), (1, 4.18, 290, 370), (4, 0.9, 300, 500)]:
        num(bank, rng, f"{m} kg of a substance (c = {c} kJ/kg·K) is heated from {T1} K to {T2} K. What is the entropy change?", f"{m} kg पदार्थ (c = {c} kJ/kg·K) को {T1} K से {T2} K तक गर्म किया जाता है। एंट्रॉपी परिवर्तन क्या है?",
            round(m * c * math.log(T2 / T1), 3), " kJ/K", "ΔS = m c ln(T₂/T₁).", "ΔS = m c ln(T₂/T₁)।", step=0.2)
    for m in (0.5, 1, 2, 3, 5, 10):
        num(bank, rng, f"How much heat is needed to evaporate {m} kg of water at 100 °C (latent heat 2257 kJ/kg)?", f"100 °C पर {m} kg जल वाष्पित करने हेतु कितनी ऊष्मा चाहिए (गुप्त ऊष्मा 2257 kJ/kg)?",
            round(m * 2257, 1), " kJ", "Q = m L.", "Q = m L।", step=500)
    for x in (0.8, 0.85, 0.9, 0.95, 0.7, 0.6, 0.75, 0.99):
        num(bank, rng, f"At 10 bar, hf = 762.8 kJ/kg and hfg = 2015.3 kJ/kg. What is the enthalpy of wet steam of dryness {x}?", f"10 bar पर hf = 762.8 kJ/kg एवं hfg = 2015.3 kJ/kg है। शुष्कता {x} वाली गीली भाप की एन्थैल्पी क्या है?",
            round(762.8 + x * 2015.3, 1), " kJ/kg", "h = hf + x·hfg.", "h = hf + x·hfg।", step=100)
    for L1, k1, L2, k2, dT in [(0.2, 1.0, 0.1, 0.5, 100), (0.1, 0.8, 0.1, 0.2, 60), (0.23, 0.69, 0.02, 0.8, 40), (0.3, 1.2, 0.05, 0.04, 50), (0.15, 0.5, 0.15, 0.5, 30), (0.2, 2.0, 0.1, 0.1, 80), (0.1, 1.0, 0.2, 0.4, 70), (0.25, 1.5, 0.05, 0.25, 90), (0.12, 0.6, 0.08, 0.2, 45), (0.3, 0.9, 0.1, 0.3, 55), (0.18, 0.9, 0.06, 0.3, 36), (0.2, 0.4, 0.3, 0.6, 20)]:
        num(bank, rng, f"A wall has two layers: {L1} m with k = {k1} W/m·K and {L2} m with k = {k2} W/m·K. For a temperature difference of {dT} K, what is the heat flux?", f"एक दीवार की दो परतें हैं: {L1} m (k = {k1} W/m·K) एवं {L2} m (k = {k2} W/m·K)। तापांतर {dT} K पर ऊष्मा फ्लक्स क्या है?",
            round(dT / (L1 / k1 + L2 / k2), 2), " W/m²", "q = ΔT / (L₁/k₁ + L₂/k₂).", "q = ΔT / (L₁/k₁ + L₂/k₂)।", step=15)
    for U, A, lm in [(500, 2, 30), (800, 5, 40), (300, 10, 25), (1000, 1.5, 50), (600, 3, 35), (250, 8, 20), (900, 4, 45), (700, 6, 30), (400, 12, 15), (1200, 2.5, 60), (150, 20, 25), (550, 7, 28)]:
        num(bank, rng, f"A heat exchanger has U = {U} W/m²·K, area {A} m² and LMTD {lm} K. What is the heat transfer rate?", f"एक ऊष्मा विनिमायक का U = {U} W/m²·K, क्षेत्रफल {A} m² एवं LMTD {lm} K है। ऊष्मा अंतरण दर क्या है?",
            round(U * A * lm / 1000, 2), " kW", "Q = U A LMTD.", "Q = U A LMTD।", step=5)
    for d1, d2 in [(60, 30), (80, 40), (100, 50), (70, 20), (90, 30), (50, 25), (120, 60), (40, 10)]:
        num(bank, rng, f"The temperature differences at the two ends of a heat exchanger are {d1} K and {d2} K. What is the LMTD?", f"ऊष्मा विनिमायक के दोनों सिरों पर तापांतर {d1} K एवं {d2} K हैं। LMTD क्या है?",
            round((d1 - d2) / math.log(d1 / d2), 2), " K", "LMTD = (ΔT₁ − ΔT₂)/ln(ΔT₁/ΔT₂).", "LMTD = (ΔT₁ − ΔT₂)/ln(ΔT₁/ΔT₂)।", step=5)
    for h, L, k in [(20, 0.01, 50), (100, 0.02, 40), (50, 0.05, 200), (10, 0.1, 1), (200, 0.005, 15), (30, 0.03, 0.5), (500, 0.01, 100), (25, 0.04, 20)]:
        num(bank, rng, f"A body has h = {h} W/m²·K, characteristic length {L} m and conductivity {k} W/m·K. What is the Biot number?", f"एक पिंड का h = {h} W/m²·K, अभिलाक्षणिक लंबाई {L} m एवं चालकता {k} W/m·K है। बायट संख्या क्या है?",
            round(h * L / k, 3), "", "Bi = hL/k.", "Bi = hL/k।", step=0.1)
    for V, D in [(1, 0.05), (2, 0.1), (0.5, 0.025), (3, 0.05), (1.5, 0.08), (2.5, 0.04), (1, 0.2), (4, 0.025)]:
        num(bank, rng, f"Water (ρ = 1000 kg/m³, μ = 0.001 Pa·s) flows at {V} m/s in a {D} m pipe. What is the Reynolds number?", f"जल (ρ = 1000 kg/m³, μ = 0.001 Pa·s) {D} m पाइप में {V} m/s से बहता है। रेनॉल्ड्स संख्या क्या है?",
            round(1000 * V * D / 0.001), "", "Re = ρVD/μ.", "Re = ρVD/μ।", step=10000)
    for Nu, k, D in [(50, 0.6, 0.05), (100, 0.6, 0.1), (200, 0.025, 0.05), (80, 0.026, 0.02), (150, 0.6, 0.025), (60, 0.03, 0.04), (30, 0.6, 0.1), (120, 0.026, 0.05), (90, 0.6, 0.06), (40, 0.025, 0.1)]:
        num(bank, rng, f"A pipe of diameter {D} m has Nu = {Nu} and fluid conductivity {k} W/m·K. What is the convection coefficient?", f"{D} m व्यास के पाइप में Nu = {Nu} एवं तरल की चालकता {k} W/m·K है। संवहन गुणांक क्या है?",
            round(Nu * k / D, 1), " W/m²·K", "h = Nu·k/D.", "h = Nu·k/D।", step=50)
    for Cv, H in [(0.98, 100), (0.97, 200), (0.98, 400), (0.96, 50), (0.98, 300), (0.95, 150), (0.97, 80), (0.98, 500)]:
        num(bank, rng, f"A Pelton nozzle with Cv = {Cv} works under a head of {H} m. What is the jet velocity?", f"Cv = {Cv} वाला पेल्टन नोज़ल {H} m शीर्ष पर कार्य करता है। धार का वेग क्या है?",
            round(Cv * math.sqrt(2 * 9.81 * H), 2), " m/s", "V = Cv√(2gH).", "V = Cv√(2gH)।", step=5)
    for d, V in [(0.05, 20), (0.1, 30), (0.08, 25), (0.06, 40), (0.04, 50), (0.1, 15), (0.12, 35), (0.07, 28)]:
        a = math.pi / 4 * d * d
        num(bank, rng, f"A jet of diameter {d} m at {V} m/s strikes a fixed flat plate normally. What force does it exert (ρ = 1000 kg/m³)?", f"{d} m व्यास की धार {V} m/s से स्थिर समतल पट्टी पर अभिलंब टकराती है। वह कितना बल लगाती है (ρ = 1000 kg/m³)?",
            round(1000 * a * V * V, 1), " N", "F = ρ a V².", "F = ρ a V²।", step=100)
    for N, P, H in [(300, 5000, 100), (400, 8000, 150), (500, 20000, 300), (200, 4000, 50), (600, 10000, 200), (250, 2000, 40), (750, 15000, 250), (150, 1000, 20)]:
        num(bank, rng, f"A turbine runs at {N} rpm, develops {P} kW under a head of {H} m. What is its specific speed (Ns = N√P/H^1.25)?", f"टरबाइन {N} rpm पर {H} m शीर्ष में {P} kW शक्ति देती है। विशिष्ट चाल क्या है (Ns = N√P/H^1.25)?",
            round(N * math.sqrt(P) / H ** 1.25, 1), "", "Ns = N√P / H^(5/4).", "Ns = N√P / H^(5/4)।", step=20)
    for Q, H, P_in in [(0.05, 20, 15), (0.1, 30, 45), (0.08, 25, 30), (0.02, 15, 5), (0.2, 10, 30), (0.15, 40, 90), (0.06, 50, 45), (0.12, 18, 30)]:
        num(bank, rng, f"A pump delivers {Q} m³/s against {H} m head using {P_in} kW at the shaft. What is its overall efficiency in percent?", f"पंप {H} m शीर्ष के विरुद्ध {Q} m³/s जल देता है और शाफ्ट पर {P_in} kW लेता है। कुल दक्षता प्रतिशत में क्या है?",
            round(9.81 * Q * H / P_in * 100, 1), "%", "η = ρgQH / shaft power.", "η = ρgQH / शाफ्ट शक्ति।", step=5)
    for f, L, V, D in [(0.02, 100, 2, 0.1), (0.02, 200, 3, 0.15), (0.025, 500, 1.5, 0.2), (0.02, 50, 4, 0.05), (0.03, 300, 2.5, 0.25), (0.02, 1000, 1, 0.3), (0.018, 150, 2, 0.1), (0.02, 400, 3, 0.2), (0.022, 80, 5, 0.1), (0.02, 600, 2, 0.4)]:
        num(bank, rng, f"A pipe (f = {f}, L = {L} m, D = {D} m) carries water at {V} m/s. What is the head loss by Darcy–Weisbach?", f"पाइप (f = {f}, L = {L} m, D = {D} m) में जल {V} m/s से बहता है। डार्सी-वाइसबैक से शीर्ष हानि क्या है?",
            round(f * L * V * V / (2 * 9.81 * D), 2), " m", "hf = fLV²/(2gD).", "hf = fLV²/(2gD)।", step=2)
    for Q1, N1, N2 in [(10, 1000, 1500), (20, 1200, 900), (5, 750, 1500), (15, 1450, 1000), (8, 600, 900), (12, 1500, 1200), (30, 900, 1350), (6, 1000, 800)]:
        num(bank, rng, f"A pump delivers {Q1} L/s at {N1} rpm. What is its discharge at {N2} rpm?", f"पंप {N1} rpm पर {Q1} L/s देता है। {N2} rpm पर उसका निस्सरण क्या होगा?",
            round(Q1 * N2 / N1, 2), " L/s", "Q₂ = Q₁ (N₂/N₁).", "Q₂ = Q₁ (N₂/N₁)।", step=2)
        num(bank, rng, f"A pump gives {Q1} m head at {N1} rpm. What head will it give at {N2} rpm?", f"पंप {N1} rpm पर {Q1} m शीर्ष देता है। {N2} rpm पर शीर्ष क्या होगा?",
            round(Q1 * (N2 / N1) ** 2, 2), " m", "H₂ = H₁ (N₂/N₁)².", "H₂ = H₁ (N₂/N₁)²।", step=3)
        num(bank, rng, f"A pump takes {Q1} kW at {N1} rpm. What power will it take at {N2} rpm?", f"पंप {N1} rpm पर {Q1} kW लेता है। {N2} rpm पर वह कितनी शक्ति लेगा?",
            round(Q1 * (N2 / N1) ** 3, 2), " kW", "P₂ = P₁ (N₂/N₁)³.", "P₂ = P₁ (N₂/N₁)³।", step=3)
    for N, T in [(3000, 40), (2000, 80), (1500, 100), (2500, 60), (4000, 30), (1000, 150), (3600, 35), (1800, 90), (2200, 70), (5000, 25)]:
        num(bank, rng, f"An engine develops {T} N·m torque at {N} rpm. What is its brake power?", f"एक इंजन {N} rpm पर {T} N·m बल-आघूर्ण देता है। उसकी ब्रेक शक्ति क्या है?",
            round(2 * math.pi * N * T / 60000, 2), " kW", "BP = 2πNT/60.", "BP = 2πNT/60।", step=3)
    for bp, mf, cv in [(20, 6, 42000), (30, 8, 43000), (10, 3.5, 42000), (50, 14, 44000), (15, 5, 42500), (25, 7, 43000), (40, 11, 42000), (60, 16, 43500)]:
        num(bank, rng, f"An engine gives {bp} kW using {mf} kg/h of fuel of calorific value {cv:,} kJ/kg. What is its brake thermal efficiency?", f"इंजन {bp} kW देता है और {cv:,} kJ/kg ऊष्मीय मान का {mf} kg/h ईंधन खाता है। ब्रेक ऊष्मीय दक्षता क्या है?",
            round(bp * 3600 / (mf * cv) * 100, 1), "%", "ηbth = BP × 3600 / (ṁf × CV).", "ηbth = BP × 3600 / (ṁf × CV)।", step=5)
    for bp, ip in [(16, 20), (24, 30), (8, 10), (35, 40), (45, 50), (12, 15), (28, 32), (54, 60)]:
        num(bank, rng, f"An engine has brake power {bp} kW and indicated power {ip} kW. What is its mechanical efficiency?", f"एक इंजन की ब्रेक शक्ति {bp} kW एवं सूचित शक्ति {ip} kW है। यांत्रिक दक्षता क्या है?",
            round(bp / ip * 100, 1), "%", "ηm = BP / IP.", "ηm = BP / IP।", step=5)
    for d, L, n in [(8, 9, 4), (7, 8, 1), (10, 11, 2), (6.5, 7.5, 3), (9, 10, 4), (5, 6, 1), (8.5, 9, 6), (7.5, 8.5, 2)]:
        num(bank, rng, f"An engine has {n} cylinders, each with bore {d} cm and stroke {L} cm. What is the total swept volume?", f"एक इंजन में {n} सिलिंडर हैं, प्रत्येक का बोर {d} cm एवं स्ट्रोक {L} cm है। कुल स्वेप्ट आयतन क्या है?",
            round(math.pi / 4 * d * d * L * n, 1), " cm³", "Vs = (π/4)d²L × n.", "Vs = (π/4)d²L × n।", step=50)
    for Vs, Vc in [(400, 50), (450, 50), (500, 60), (360, 40), (700, 50), (630, 70), (540, 60), (800, 50)]:
        num(bank, rng, f"An engine has swept volume {Vs} cm³ and clearance volume {Vc} cm³. What is its compression ratio?", f"इंजन का स्वेप्ट आयतन {Vs} cm³ एवं क्लीयरेंस आयतन {Vc} cm³ है। संपीडन अनुपात क्या है?",
            round((Vs + Vc) / Vc, 2), "", "r = (Vs + Vc)/Vc.", "r = (Vs + Vc)/Vc।", step=1)
    for mf, bp in [(6, 20), (8, 25), (12, 40), (4.5, 15), (9, 30), (3.6, 12), (15, 50), (7.5, 25)]:
        num(bank, rng, f"An engine burns {mf} kg of fuel per hour and delivers {bp} kW. What is its specific fuel consumption?", f"एक इंजन प्रति घंटे {mf} kg ईंधन जलाता है और {bp} kW देता है। विशिष्ट ईंधन खपत क्या है?",
            round(mf / bp, 3), " kg/kWh", "SFC = fuel rate / BP.", "SFC = ईंधन दर / BP।", step=0.05)
    for RE, W in [(3, 1), (6, 2), (7, 2), (10.5, 3), (14, 4), (5, 1.25), (9, 3), (12, 3)]:
        num(bank, rng, f"A refrigerator extracts {RE} kW of heat using {W} kW of work. What is its COP?", f"एक रेफ्रिजरेटर {W} kW कार्य से {RE} kW ऊष्मा निकालता है। COP क्या है?",
            round(RE / W, 2), "", "COP = refrigeration effect / work.", "COP = प्रशीतन प्रभाव / कार्य।", step=1)
    for TR, cop in [(1, 3), (2, 3.5), (1.5, 4), (3, 3), (5, 3.5), (10, 4), (2, 2.5), (0.75, 3)]:
        num(bank, rng, f"A {TR} TR air conditioner has a COP of {cop}. What is the electrical input (1 TR = 3.517 kW)?", f"{TR} TR एयर कंडीशनर का COP {cop} है। विद्युत निवेश क्या है (1 TR = 3.517 kW)?",
            round(TR * 3.517 / cop, 2), " kW", "Input = TR × 3.517 / COP.", "निवेश = TR × 3.517 / COP।", step=0.5)
    return bank
