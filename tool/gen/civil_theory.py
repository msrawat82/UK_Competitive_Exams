"""Civil engineering, theory papers: strength of materials, structures, RCC and steel
design (IS 456, IS 800), fluid mechanics and hydraulics, soil mechanics.
Formulas are standard textbook results; numeric answers are computed."""
import math

from .common import Bank, new_rng
from .eng import F, facts, group, num

S = "civil_theory"


def build():
    rng = new_rng(S)
    bank = Bank(S, "ecvt")

    # ---- Strength of materials and structures -----------------------------------------
    group(bank, rng, "ct_beams", "Beams: bending moment and deflection", "बीम: बंकन आघूर्ण एवं विक्षेप", [
        F("maximum bending moment of a simply supported beam (span L) with a central point load W", "L विस्तार की सरल आधारित बीम पर मध्य में बिंदु भार W से अधिकतम बंकन आघूर्ण", "WL/4"),
        F("maximum bending moment of a simply supported beam (span L) with a UDL w per unit length", "L विस्तार की सरल आधारित बीम पर समान वितरित भार w से अधिकतम बंकन आघूर्ण", "wL²/8"),
        F("maximum bending moment of a cantilever (length L) with a point load W at the free end", "L लंबाई की कैंटिलीवर पर मुक्त सिरे पर भार W से अधिकतम बंकन आघूर्ण", "WL"),
        F("maximum bending moment of a cantilever (length L) with a UDL w per unit length", "L लंबाई की कैंटिलीवर पर समान वितरित भार w से अधिकतम बंकन आघूर्ण", "wL²/2"),
        F("maximum deflection of a simply supported beam with a central point load W", "मध्य में भार W वाली सरल आधारित बीम का अधिकतम विक्षेप", "WL³/(48EI)"),
        F("maximum deflection of a simply supported beam with a UDL w per unit length", "समान वितरित भार w वाली सरल आधारित बीम का अधिकतम विक्षेप", "5wL⁴/(384EI)"),
        F("maximum deflection of a cantilever with a point load W at the free end", "मुक्त सिरे पर भार W वाली कैंटिलीवर का अधिकतम विक्षेप", "WL³/(3EI)"),
        F("maximum deflection of a cantilever with a UDL w per unit length", "समान वितरित भार w वाली कैंटिलीवर का अधिकतम विक्षेप", "wL⁴/(8EI)"),
        F("fixed end moment of a fixed beam with a central point load W", "मध्य में भार W वाली दृढ़ बीम का दृढ़ सिरा आघूर्ण", "WL/8"),
        F("fixed end moment of a fixed beam with a UDL w per unit length", "समान वितरित भार w वाली दृढ़ बीम का दृढ़ सिरा आघूर्ण", "wL²/12"),
        F("reaction at each support of a simply supported beam with a UDL w over span L", "L विस्तार पर समान वितरित भार w वाली सरल आधारित बीम की प्रत्येक आधार पर प्रतिक्रिया", "wL/2"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?", area=None)

    group(bank, rng, "ct_sections", "Section properties and stresses", "परिच्छेद गुण एवं प्रतिबल", [
        F("section modulus of a rectangular section (width b, depth d)", "आयताकार परिच्छेद (चौड़ाई b, गहराई d) का परिच्छेद मापांक", "bd²/6"),
        F("moment of inertia of a rectangle about its centroidal axis", "आयत का केंद्रक अक्ष के सापेक्ष जड़त्व आघूर्ण", "bd³/12"),
        F("moment of inertia of a circle (diameter d) about a diameter", "वृत्त (व्यास d) का व्यास के सापेक्ष जड़त्व आघूर्ण", "πd⁴/64"),
        F("polar moment of inertia of a solid circular shaft (diameter d)", "ठोस वृत्ताकार शाफ्ट (व्यास d) का ध्रुवीय जड़त्व आघूर्ण", "πd⁴/32"),
        F("moment of inertia of a triangle about its base", "त्रिभुज का आधार के सापेक्ष जड़त्व आघूर्ण", "bh³/12"),
        F("bending equation", "बंकन समीकरण", "M/I = σ/y = E/R"),
        F("torsion equation", "ऐंठन (टॉर्शन) समीकरण", "T/J = τ/r = Gθ/L"),
        F("strain energy stored per unit volume in a linear elastic bar", "रैखिक प्रत्यास्थ छड़ में प्रति इकाई आयतन संचित विकृति ऊर्जा", "σ²/(2E)"),
        F("relation between Young's modulus E, modulus of rigidity G and Poisson's ratio μ", "यंग गुणांक E, दृढ़ता गुणांक G एवं प्वासों अनुपात μ में संबंध", "E = 2G(1 + μ)"),
        F("relation between Young's modulus E, bulk modulus K and Poisson's ratio μ", "यंग गुणांक E, आयतन गुणांक K एवं प्वासों अनुपात μ में संबंध", "E = 3K(1 − 2μ)"),
        F("parallel axis theorem", "समांतर अक्ष प्रमेय", "I = I_G + Ah²"),
        F("perpendicular axis theorem", "लंबवत अक्ष प्रमेय", "I_z = I_x + I_y"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    group(bank, rng, "ct_columns", "Columns and indeterminate structures", "स्तंभ एवं अनिर्धार्य संरचनाएँ", [
        F("Euler's crippling load of a column with both ends hinged", "दोनों सिरे कीलकित स्तंभ का यूलर भंजन भार", "π²EI/L²"),
        F("Euler's crippling load of a column with both ends fixed", "दोनों सिरे दृढ़ स्तंभ का यूलर भंजन भार", "4π²EI/L²"),
        F("Euler's crippling load of a column with one end fixed and the other free", "एक सिरा दृढ़ एवं दूसरा मुक्त स्तंभ का यूलर भंजन भार", "π²EI/(4L²)"),
        F("Euler's crippling load of a column with one end fixed and the other hinged", "एक सिरा दृढ़ एवं दूसरा कीलकित स्तंभ का यूलर भंजन भार", "2π²EI/L²"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    group(bank, rng, "ct_methods", "Methods of structural analysis", "संरचनात्मक विश्लेषण की विधियाँ", [
        ("Moment distribution method", "आघूर्ण वितरण विधि", "Hardy Cross", "हार्डी क्रॉस"),
        ("Slope deflection method", "ढाल-विक्षेप विधि", "G. A. Maney", "जी. ए. मैनी"),
        ("Three-moment equation", "त्रि-आघूर्ण समीकरण", "Clapeyron", "क्लैपेरॉन"),
        ("Reciprocal theorem for deflections", "विक्षेपों का व्युत्क्रम प्रमेय", "Maxwell", "मैक्सवेल"),
        ("Theorem relating strain energy to load (first theorem)", "विकृति ऊर्जा एवं भार संबंधी प्रथम प्रमेय", "Castigliano", "कैस्टिग्लियानो"),
        ("Theory of the elastic column buckling load", "स्तंभ के बकलिंग भार का सिद्धांत", "Euler", "यूलर"),
    ], "The {a} is associated with:", "{ah} किससे संबंधित है?", reverse=("'{b}' is associated with:", "'{bh}' किससे संबंधित है?"),
        exp_en="{a} – {b}.", exp_hi="{ah} – {bh}।", head=("Method / theorem", "विधि / प्रमेय"), val=("Associated with", "संबंधित"))

    # ---- RCC design (IS 456:2000) -----------------------------------------------------
    group(bank, rng, "ct_rcc_factors", "RCC: factors and strains (IS 456)", "आरसीसी: गुणांक एवं विकृति (IS 456)", [
        F("partial safety factor for concrete (limit state design)", "कंक्रीट के लिए आंशिक सुरक्षा गुणांक (सीमा अवस्था अभिकल्प)", "1.5"),
        F("partial safety factor for reinforcing steel", "प्रबलन इस्पात के लिए आंशिक सुरक्षा गुणांक", "1.15"),
        F("partial safety factor for dead and live loads in the usual combination", "सामान्य संयोजन में मृत एवं जीवित भार के लिए भार गुणांक", "1.5"),
        F("maximum compressive strain in concrete in bending", "बंकन में कंक्रीट में अधिकतम संपीडन विकृति", "0.0035"),
        F("modulus of elasticity of concrete Ec in MPa (fck in MPa)", "कंक्रीट का प्रत्यास्थता गुणांक Ec (MPa में, fck MPa में)", "5000√fck"),
        F("flexural strength (modulus of rupture) of concrete in MPa", "कंक्रीट की नमन सामर्थ्य (मॉड्यूलस ऑफ रप्चर) MPa में", "0.7√fck"),
    ], "In IS 456:2000, the {a} is:", "IS 456:2000 में {ah} है:")

    group(bank, rng, "ct_rcc_xu", "RCC: limiting neutral axis depth", "आरसीसी: सीमांत उदासीन अक्ष गहराई", [
        F("limiting value of xu,max/d for Fe 250 steel", "Fe 250 इस्पात के लिए xu,max/d का सीमांत मान", "0.53"),
        F("limiting value of xu,max/d for Fe 415 steel", "Fe 415 इस्पात के लिए xu,max/d का सीमांत मान", "0.48"),
        F("limiting value of xu,max/d for Fe 500 steel", "Fe 500 इस्पात के लिए xu,max/d का सीमांत मान", "0.46"),
        F("limiting value of xu,max/d for Fe 550 steel", "Fe 550 इस्पात के लिए xu,max/d का सीमांत मान", "0.44"),
    ], "In IS 456:2000, the {a} is:", "IS 456:2000 में {ah} है:")

    group(bank, rng, "ct_rcc_steel", "RCC: reinforcement limits", "आरसीसी: प्रबलन सीमाएँ", [
        F("minimum tension reinforcement in a beam, As/bd", "बीम में न्यूनतम तनन प्रबलन, As/bd", "0.85/fy"),
        F("maximum tension reinforcement in a beam as a share of bD", "बीम में bD के अनुपात में अधिकतम तनन प्रबलन", "4%"),
        F("minimum longitudinal reinforcement in a column as a share of gross area", "स्तंभ में सकल क्षेत्रफल के अनुपात में न्यूनतम अनुदैर्ध्य प्रबलन", "0.8%"),
        F("maximum longitudinal reinforcement in a column as a share of gross area", "स्तंभ में सकल क्षेत्रफल के अनुपात में अधिकतम अनुदैर्ध्य प्रबलन", "6%"),
        F("minimum reinforcement in a slab with high-yield strength bars (Fe 415/500)", "उच्च-सामर्थ्य छड़ों (Fe 415/500) वाले स्लैब में न्यूनतम प्रबलन", "0.12%"),
        F("minimum reinforcement in a slab with mild steel bars", "मृदु इस्पात छड़ों वाले स्लैब में न्यूनतम प्रबलन", "0.15%"),
    ], "In IS 456:2000, the {a} is:", "IS 456:2000 में {ah} है:")

    facts(bank, rng, "ct_rcc_detail", "RCC: detailing rules (IS 456)", "आरसीसी: विवरण नियम (IS 456)", [
        ("What is the minimum number of longitudinal bars in a rectangular RCC column?", "आयताकार आरसीसी स्तंभ में अनुदैर्ध्य छड़ों की न्यूनतम संख्या कितनी है?", "4", ["2", "3", "6"], "IS 456: at least 4 bars in a rectangular column.", "IS 456: आयताकार स्तंभ में कम से कम 4 छड़ें।"),
        ("What is the minimum number of longitudinal bars in a circular RCC column?", "वृत्ताकार आरसीसी स्तंभ में अनुदैर्ध्य छड़ों की न्यूनतम संख्या कितनी है?", "6", ["4", "8", "3"], "IS 456: at least 6 bars in a circular column.", "IS 456: वृत्ताकार स्तंभ में कम से कम 6 छड़ें।"),
        ("What is the minimum diameter of longitudinal bars in an RCC column?", "आरसीसी स्तंभ में अनुदैर्ध्य छड़ों का न्यूनतम व्यास कितना है?", "12 mm", ["6 mm", "8 mm", "16 mm"], "IS 456: 12 mm minimum.", "IS 456: न्यूनतम 12 mm।"),
        ("The maximum spacing of stirrups in a beam is the lesser of 300 mm and:", "बीम में रिंग (स्टिरप) की अधिकतम दूरी 300 mm या इनमें से कम होती है:", "0.75d", ["0.5d", "d", "1.5d"], "Spacing ≤ 0.75d or 300 mm.", "दूरी ≤ 0.75d या 300 mm।"),
        ("A slab is designed as a one-way slab when ly/lx is greater than:", "स्लैब एकदिशीय तब माना जाता है जब ly/lx इससे अधिक हो:", "2", ["1", "1.5", "3"], "ly/lx > 2 – one-way action.", "ly/lx > 2 – एकदिशीय क्रिया।"),
        ("A column is a short column if its effective length divided by least lateral dimension is less than:", "स्तंभ लघु तब है जब प्रभावी लंबाई/न्यूनतम पार्श्व माप इससे कम हो:", "12", ["6", "10", "20"], "Le/D < 12 – short column.", "Le/D < 12 – लघु स्तंभ।"),
        ("What is the size of the standard concrete cube used for the compressive strength test?", "संपीडन सामर्थ्य परीक्षण में प्रयुक्त मानक कंक्रीट घन का आकार क्या है?", "150 mm", ["100 mm", "200 mm", "250 mm"], "Standard cube: 150 mm.", "मानक घन: 150 mm।"),
        ("At what age is the characteristic strength of concrete specified?", "कंक्रीट की अभिलाक्षणिक सामर्थ्य किस आयु पर बताई जाती है?", ("28 days", "28 दिन"), [("7 days", "7 दिन"), ("14 days", "14 दिन"), ("56 days", "56 दिन")], "Strength is specified at 28 days.", "सामर्थ्य 28 दिन पर बताई जाती है।"),
        ("What is the minimum curing period for ordinary Portland cement concrete?", "साधारण पोर्टलैंड सीमेंट कंक्रीट की न्यूनतम तराई अवधि क्या है?", ("7 days", "7 दिन"), [("3 days", "3 दिन"), ("14 days", "14 दिन"), ("28 days", "28 दिन")], "IS 456: at least 7 days (10 days with mineral admixtures).", "IS 456: कम से कम 7 दिन (खनिज मिश्रण में 10 दिन)।"),
        ("The development length Ld of a bar of diameter φ with stress σs and design bond stress τbd is:", "φ व्यास की छड़, प्रतिबल σs एवं अभिकल्प आसंजन प्रतिबल τbd हेतु विकास लंबाई Ld है:", "φσs/(4τbd)", ["φσs/(2τbd)", "4φσs/τbd", "φτbd/(4σs)"], "Ld = φσs/(4τbd).", "Ld = φσs/(4τbd)।"),
        ("Characteristic strength of concrete is the strength below which not more than this share of test results are expected to fall:", "कंक्रीट की अभिलाक्षणिक सामर्थ्य वह है जिससे कम परिणाम अधिकतम इतने प्रतिशत अपेक्षित हों:", "5%", ["1%", "10%", "50%"], "Characteristic strength – 5% fractile.", "अभिलाक्षणिक सामर्थ्य – 5% से कम नहीं।"),
    ])

    group(bank, rng, "ct_cover", "Nominal cover by exposure (IS 456)", "एक्सपोज़र अनुसार नामित आवरण (IS 456)", [
        ("mild", "मृदु", "20 mm", "20 mm"), ("moderate", "मध्यम", "30 mm", "30 mm"), ("severe", "गंभीर", "45 mm", "45 mm"),
        ("very severe", "अति गंभीर", "50 mm", "50 mm"), ("extreme", "चरम", "75 mm", "75 mm"),
    ], "Nominal cover to reinforcement for '{a}' exposure is:", "'{ah}' एक्सपोज़र में प्रबलन का नामित आवरण है:",
        head=("Exposure", "एक्सपोज़र"), val=("Nominal cover", "नामित आवरण"), exp_en="{a} exposure – {b}.", exp_hi="{ah} एक्सपोज़र – {bh}।")

    # ---- Steel design (IS 800:2007) ---------------------------------------------------
    group(bank, rng, "ct_steel", "Steel design (IS 800)", "इस्पात अभिकल्प (IS 800)", [
        F("partial safety factor for steel yielding and buckling (γm0)", "इस्पात के यील्डिंग एवं बकलिंग हेतु आंशिक सुरक्षा गुणांक (γm0)", "1.10"),
        F("yield stress of structural steel grade E250", "संरचनात्मक इस्पात ग्रेड E250 का यील्ड प्रतिबल", "250 MPa"),
        F("modulus of elasticity of structural steel", "संरचनात्मक इस्पात का प्रत्यास्थता गुणांक", "2 × 10⁵ MPa"),
        F("Poisson's ratio of structural steel", "संरचनात्मक इस्पात का प्वासों अनुपात", "0.3"),
        F("density of structural steel", "संरचनात्मक इस्पात का घनत्व", "7850 kg/m³"),
        F("maximum slenderness ratio of a compression member carrying dead and live load", "मृत एवं जीवित भार वहन करने वाले संपीडन सदस्य का अधिकतम तनुता अनुपात", "180"),
        F("maximum slenderness ratio of a tension member not subject to load reversal", "भार-उत्क्रमण रहित तनन सदस्य का अधिकतम तनुता अनुपात", "400"),
        F("minimum pitch of bolts (d = nominal diameter)", "बोल्टों की न्यूनतम पिच (d = नाममात्र व्यास)", "2.5d"),
    ], "In steel design, the {a} is:", "इस्पात अभिकल्प में {ah} है:")

    # ---- Fluid mechanics and hydraulics -----------------------------------------------
    group(bank, rng, "ct_fluid", "Fluid mechanics: key relations", "द्रव यांत्रिकी: प्रमुख संबंध", [
        F("Bernoulli's equation (per unit weight, ideal flow)", "बर्नूली समीकरण (प्रति इकाई भार, आदर्श प्रवाह)", "p/ρg + v²/2g + z = constant"),
        F("continuity equation for steady incompressible flow", "स्थायी असंपीड्य प्रवाह के लिए सांतत्य समीकरण", "A₁V₁ = A₂V₂"),
        F("Darcy–Weisbach head loss in a pipe", "पाइप में डार्सी-वाइसबैक शीर्ष हानि", "fLV²/(2gD)"),
        F("friction factor f for laminar flow in a pipe", "पाइप में स्तरीय प्रवाह के लिए घर्षण गुणांक f", "64/Re"),
        F("Reynolds number", "रेनॉल्ड्स संख्या", "ρVD/μ"),
        F("Froude number", "फ्राउड संख्या", "V/√(gD)"),
        F("Chezy's formula for velocity in open channel", "खुली नहर में वेग के लिए शेजी सूत्र", "V = C√(RS)"),
        F("Manning's formula for velocity in open channel", "खुली नहर में वेग के लिए मैनिंग सूत्र", "V = (1/n)R^(2/3)S^(1/2)"),
        F("discharge over a rectangular notch", "आयताकार नॉच से निस्सरण", "(2/3)Cd L √(2g) H^(3/2)"),
        F("discharge over a triangular (V) notch", "त्रिकोणीय (V) नॉच से निस्सरण", "(8/15)Cd tan(θ/2) √(2g) H^(5/2)"),
        F("hydraulic mean depth (hydraulic radius) of a channel", "नहर की जलीय माध्य गहराई (हाइड्रोलिक त्रिज्या)", "A/P"),
        F("specific energy of flow in an open channel", "खुली नहर में प्रवाह की विशिष्ट ऊर्जा", "y + V²/2g"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "ct_fluid_facts", "Fluid mechanics: facts and limits", "द्रव यांत्रिकी: तथ्य एवं सीमाएँ", [
        ("Pipe flow is laminar when the Reynolds number is below about:", "पाइप में प्रवाह स्तरीय होता है जब रेनॉल्ड्स संख्या लगभग इससे कम हो:", "2000", ["500", "4000", "10000"], "Laminar: Re < 2000.", "स्तरीय: Re < 2000।"),
        ("Pipe flow is fully turbulent when the Reynolds number is above about:", "पाइप में प्रवाह पूर्णतः विक्षुब्ध होता है जब रेनॉल्ड्स संख्या लगभग इससे अधिक हो:", "4000", ["1000", "2000", "500"], "Turbulent: Re > 4000.", "विक्षुब्ध: Re > 4000।"),
        ("Open-channel flow is critical when the Froude number equals:", "खुली नहर में प्रवाह क्रांतिक तब होता है जब फ्राउड संख्या बराबर हो:", "1", ["0", "0.5", "2"], "Fr = 1 – critical flow.", "Fr = 1 – क्रांतिक प्रवाह।"),
        ("What is the specific gravity of mercury?", "पारे का विशिष्ट गुरुत्व क्या है?", "13.6", ["11.3", "7.8", "1.36"], "Mercury: 13.6.", "पारा: 13.6।"),
        ("The most economical rectangular channel section has width b equal to:", "सबसे किफ़ायती आयताकार नहर परिच्छेद में चौड़ाई b बराबर होती है:", ("2y (twice the depth)", "2y (गहराई की दोगुनी)"), [("y (the depth)", "y (गहराई)"), ("3y", "3y"), ("y/2", "y/2")], "Best rectangular section: b = 2y, R = y/2.", "श्रेष्ठ आयताकार परिच्छेद: b = 2y, R = y/2।"),
        ("The minimum specific energy of flow in a rectangular channel equals:", "आयताकार नहर में प्रवाह की न्यूनतम विशिष्ट ऊर्जा बराबर है:", ("1.5 × critical depth", "1.5 × क्रांतिक गहराई"), [("critical depth", "क्रांतिक गहराई"), ("2 × critical depth", "2 × क्रांतिक गहराई"), ("0.5 × critical depth", "0.5 × क्रांतिक गहराई")], "Emin = 1.5 yc.", "Emin = 1.5 yc।"),
        ("Which instrument measures the velocity at a point using stagnation pressure?", "स्टैग्नेशन दाब से किसी बिंदु पर वेग कौन-सा यंत्र मापता है?", ("Pitot tube", "पिटॉट नली"), [("Venturimeter", "वेंचुरीमीटर"), ("Piezometer", "पीज़ोमीटर"), ("Orifice plate", "छिद्र पट्टिका")], "Pitot tube – point velocity.", "पिटॉट नली – बिंदु वेग।"),
        ("Which device measures discharge in a pipe using a converging-diverging section?", "अभिसारी-अपसारी भाग से पाइप में निस्सरण कौन-सा यंत्र मापता है?", ("Venturimeter", "वेंचुरीमीटर"), [("Pitot tube", "पिटॉट नली"), ("Piezometer", "पीज़ोमीटर"), ("Current meter", "धारामापी")], "Venturimeter – pipe discharge.", "वेंचुरीमीटर – पाइप निस्सरण।"),
        ("What is the SI unit of dynamic viscosity?", "गतिक श्यानता का SI मात्रक क्या है?", "Pa·s", ["m²/s", "N/m", "kg/m³"], "Dynamic viscosity: Pa·s.", "गतिक श्यानता: Pa·s।"),
        ("What is the SI unit of kinematic viscosity?", "शुद्धगतिक श्यानता का SI मात्रक क्या है?", "m²/s", ["Pa·s", "N/m²", "m³/s"], "Kinematic viscosity: m²/s.", "शुद्धगतिक श्यानता: m²/s।"),
        ("A floating body is in stable equilibrium when its metacentre lies:", "तैरता पिंड स्थायी साम्यावस्था में तब होता है जब मेटासेंटर स्थित हो:", ("above the centre of gravity", "गुरुत्व केंद्र के ऊपर"), [("below the centre of gravity", "गुरुत्व केंद्र के नीचे"), ("at the centre of gravity", "गुरुत्व केंद्र पर"), ("at the centre of buoyancy", "उत्प्लावन केंद्र पर")], "M above G → GM positive → stable.", "M, G से ऊपर → GM धनात्मक → स्थायी।"),
    ])

    # ---- Soil mechanics and foundations -----------------------------------------------
    group(bank, rng, "ct_soil_rel", "Soil mechanics: relations", "मृदा यांत्रिकी: संबंध", [
        F("void ratio e", "रिक्ति अनुपात e", "Vv/Vs"),
        F("porosity n", "सरंध्रता n", "Vv/V"),
        F("relation between porosity n and void ratio e", "सरंध्रता n एवं रिक्ति अनुपात e में संबंध", "n = e/(1 + e)"),
        F("relation among degree of saturation S, void ratio e, water content w and specific gravity G", "संतृप्ति मात्रा S, रिक्ति अनुपात e, जल अंश w एवं विशिष्ट गुरुत्व G में संबंध", "Se = wG"),
        F("dry density of soil in terms of G, e and γw", "G, e एवं γw के पदों में मृदा का शुष्क घनत्व", "Gγw/(1 + e)"),
        F("plasticity index", "प्लास्टिकता सूचकांक", "LL − PL"),
        F("coefficient of uniformity Cu", "एकरूपता गुणांक Cu", "D60/D10"),
        F("coefficient of curvature Cc", "वक्रता गुणांक Cc", "D30²/(D10 × D60)"),
        F("Terzaghi's effective stress", "टरज़ाघी का प्रभावी प्रतिबल", "σ' = σ − u"),
        F("Mohr–Coulomb failure envelope", "मोहर-कूलॉम विफलता आवरण", "τ = c + σ tan φ"),
        F("Rankine's coefficient of active earth pressure Ka", "रैंकिन का सक्रिय मृदा दाब गुणांक Ka", "(1 − sin φ)/(1 + sin φ)"),
        F("Darcy's law of flow through soil", "मृदा में प्रवाह का डार्सी नियम", "v = k i"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "ct_soil_facts", "Soil mechanics: tests and classification", "मृदा यांत्रिकी: परीक्षण एवं वर्गीकरण", [
        ("The liquid limit is the water content at which the groove closes after how many blows in the Casagrande device?", "कैसाग्रांडे उपकरण में तरल सीमा वह जल अंश है जिस पर खाँचा इतनी चोटों में बंद होता है:", "25", ["10", "15", "50"], "Liquid limit – 25 blows.", "तरल सीमा – 25 चोटें।"),
        ("What is the rammer mass in the standard (light) Proctor compaction test?", "मानक (हल्के) प्रॉक्टर संघनन परीक्षण में रैमर का द्रव्यमान कितना है?", "2.6 kg", ["4.9 kg", "5.5 kg", "1.5 kg"], "Light compaction – 2.6 kg rammer.", "हल्का संघनन – 2.6 kg रैमर।"),
        ("What is the rammer mass in the modified Proctor compaction test?", "संशोधित प्रॉक्टर संघनन परीक्षण में रैमर का द्रव्यमान कितना है?", "4.9 kg", ["2.6 kg", "6.5 kg", "3.5 kg"], "Heavy compaction – 4.9 kg rammer.", "भारी संघनन – 4.9 kg रैमर।"),
        ("What is the hammer mass in the Standard Penetration Test (SPT)?", "मानक प्रवेश परीक्षण (SPT) में हथौड़े का द्रव्यमान कितना है?", "63.5 kg", ["50 kg", "75 kg", "100 kg"], "SPT hammer – 63.5 kg, 750 mm fall.", "SPT हथौड़ा – 63.5 kg, 750 mm गिरावट।"),
        ("What is the free fall of the hammer in the SPT?", "SPT में हथौड़े की मुक्त गिरावट कितनी है?", "750 mm", ["300 mm", "450 mm", "1000 mm"], "SPT: 63.5 kg dropped 750 mm.", "SPT: 63.5 kg, 750 mm।"),
        ("Which test finds the in-situ bearing capacity of soil using a loaded plate?", "भार रखी प्लेट से मृदा की स्थल पर वहन क्षमता कौन-सा परीक्षण बताता है?", ("Plate load test", "प्लेट भार परीक्षण"), [("Vane shear test", "वेन अपरूपण परीक्षण"), ("Triaxial test", "त्रि-अक्षीय परीक्षण"), ("Proctor test", "प्रॉक्टर परीक्षण")], "Plate load test.", "प्लेट भार परीक्षण।"),
        ("Which law is used in the hydrometer (sedimentation) analysis of fine soil particles?", "सूक्ष्म मृदा कणों के हाइड्रोमीटर (अवसादन) विश्लेषण में कौन-सा नियम प्रयुक्त होता है?", ("Stokes' law", "स्टोक्स का नियम"), [("Darcy's law", "डार्सी का नियम"), ("Boyle's law", "बॉयल का नियम"), ("Hooke's law", "हुक का नियम")], "Stokes' law gives settling velocity.", "स्टोक्स का नियम अवसादन वेग देता है।"),
        ("Who proposed the theory of one-dimensional consolidation of soil?", "मृदा के एकविमीय समेकन का सिद्धांत किसने दिया?", ("Terzaghi", "टरज़ाघी"), [("Rankine", "रैंकिन"), ("Coulomb", "कूलॉम"), ("Casagrande", "कैसाग्रांडे")], "Terzaghi – consolidation theory.", "टरज़ाघी – समेकन सिद्धांत।"),
        ("What is the Unified Soil Classification symbol for well-graded gravel?", "सुगठित बजरी का एकीकृत वर्गीकरण संकेत क्या है?", "GW", ["GP", "SW", "GC"], "GW – well-graded gravel.", "GW – सुगठित बजरी।"),
        ("What is the Unified Soil Classification symbol for clay of high plasticity?", "उच्च प्लास्टिकता वाली मृत्तिका का एकीकृत वर्गीकरण संकेत क्या है?", "CH", ["CL", "MH", "OH"], "CH – high plasticity clay.", "CH – उच्च प्लास्टिकता मृत्तिका।"),
        ("What is the Unified Soil Classification symbol for silty sand?", "सिल्टी रेत का एकीकृत वर्गीकरण संकेत क्या है?", "SM", ["SC", "SW", "ML"], "SM – silty sand.", "SM – सिल्टी रेत।"),
        ("In the IS classification, which particle size separates sand from silt?", "IS वर्गीकरण में रेत एवं सिल्ट को कौन-सा कण आकार अलग करता है?", "0.075 mm", ["2 mm", "0.425 mm", "0.002 mm"], "Sand > 0.075 mm, silt below it.", "रेत > 0.075 mm, सिल्ट उससे कम।"),
    ])

    # ---- Computed questions -----------------------------------------------------------
    for w in (10, 12, 20, 24, 30):
        for L in (4, 6, 8, 10):
            num(bank, rng, f"A simply supported beam of span {L} m carries a UDL of {w} kN/m. What is the maximum bending moment?",
                f"{L} m विस्तार की सरल आधारित बीम पर {w} kN/m का समान वितरित भार है। अधिकतम बंकन आघूर्ण क्या है?",
                w * L * L / 8, " kN·m", f"wL²/8 = {w} × {L}² / 8.", f"wL²/8 = {w} × {L}² / 8।")
    for W in (20, 40, 60, 80, 100):
        for L in (4, 6, 8):
            num(bank, rng, f"A simply supported beam of span {L} m carries a central point load of {W} kN. What is the maximum bending moment?",
                f"{L} m विस्तार की सरल आधारित बीम के मध्य में {W} kN का बिंदु भार है। अधिकतम बंकन आघूर्ण क्या है?",
                W * L / 4, " kN·m", f"WL/4 = {W} × {L} / 4.", f"WL/4 = {W} × {L} / 4।")
    for W in (5, 10, 15, 20):
        for L in (2, 3, 4):
            num(bank, rng, f"A cantilever of length {L} m has a {W} kN load at its free end. What is the bending moment at the fixed end?",
                f"{L} m लंबी कैंटिलीवर के मुक्त सिरे पर {W} kN भार है। दृढ़ सिरे पर बंकन आघूर्ण क्या है?",
                W * L, " kN·m", f"M = W × L = {W} × {L}.", f"M = W × L = {W} × {L}।")
    for b in (150, 300, 450):
        for d in (200, 300, 400, 600):
            num(bank, rng, f"What is the section modulus of a rectangular section {b} mm wide and {d} mm deep?",
                f"{b} mm चौड़े एवं {d} mm गहरे आयताकार परिच्छेद का परिच्छेद मापांक क्या है?",
                b * d * d / 6, " mm³", f"Z = bd²/6 = {b} × {d}² / 6.", f"Z = bd²/6 = {b} × {d}² / 6।")
    for b in (120, 180, 240, 300):
        for d in (200, 300, 400):
            num(bank, rng, f"What is the moment of inertia of a rectangular section {b} mm wide and {d} mm deep about its centroidal axis?",
                f"{b} mm चौड़े एवं {d} mm गहरे आयताकार परिच्छेद का केंद्रक अक्ष के सापेक्ष जड़त्व आघूर्ण क्या है?",
                b * d ** 3 / 12, " mm⁴", f"I = bd³/12 = {b} × {d}³ / 12.", f"I = bd³/12 = {b} × {d}³ / 12।")
    for P in (50, 100, 150, 200):
        for L in (1, 2, 3):
            for A in (500, 1000):
                num(bank, rng, f"A steel bar of length {L} m and area {A} mm² carries an axial pull of {P} kN (E = 200 GPa). What is its elongation?",
                    f"{L} m लंबी एवं {A} mm² क्षेत्रफल की इस्पात छड़ पर {P} kN अक्षीय खिंचाव है (E = 200 GPa)। इसका प्रसार कितना है?",
                    P * 1000 * L * 1000 / (A * 200000), " mm", "δ = PL/AE.", "δ = PL/AE।")
    for h in (2, 5, 10, 15, 20, 30):
        num(bank, rng, f"What is the water pressure at a depth of {h} m (take g = 9.81 m/s², ρ = 1000 kg/m³)?",
            f"{h} m की गहराई पर जल दाब क्या है (g = 9.81 m/s², ρ = 1000 kg/m³ लें)?",
            9.81 * h, " kPa", "p = ρgh.", "p = ρgh।")
    for D in (0.2, 0.3, 0.4, 0.5):
        for V in (1, 2, 3):
            num(bank, rng, f"Water flows at {V} m/s through a pipe of diameter {D} m. What is the discharge?",
                f"{D} m व्यास के पाइप में जल {V} m/s से बहता है। निस्सरण क्या है?",
                math.pi * D * D / 4 * V * 1000, " litre/s", "Q = A × V = (π/4)D² × V.", "Q = A × V = (π/4)D² × V।")
    for V in (0.5, 1, 2):
        for D in (0.05, 0.1, 0.2):
            num(bank, rng, f"Water (ν = 10⁻⁶ m²/s) flows at {V} m/s in a pipe of diameter {D} m. What is the Reynolds number?",
                f"जल (ν = 10⁻⁶ m²/s) {D} m व्यास के पाइप में {V} m/s से बहता है। रेनॉल्ड्स संख्या क्या है?",
                round(V * D / 1e-6), "", "Re = VD/ν.", "Re = VD/ν।")
    for n in (0.012, 0.015, 0.02):
        for S_ in (0.0001, 0.0004, 0.0009):
            v = (1 / n) * (1.0 ** (2 / 3)) * math.sqrt(S_)
            num(bank, rng, f"By Manning's formula, find the velocity in a channel with n = {n}, hydraulic radius 1 m and slope {S_}.",
                f"मैनिंग सूत्र से n = {n}, जलीय त्रिज्या 1 m एवं ढाल {S_} वाली नहर में वेग ज्ञात कीजिए।",
                round(v, 2), " m/s", "V = (1/n) R^(2/3) S^(1/2).", "V = (1/n) R^(2/3) S^(1/2)।")
    for n in (0.25, 0.3, 0.4, 0.5):
        num(bank, rng, f"A soil has porosity {n}. What is its void ratio?", f"एक मृदा की सरंध्रता {n} है। उसका रिक्ति अनुपात क्या है?",
            round(n / (1 - n), 2), "", "e = n/(1 − n).", "e = n/(1 − n)।")
    for G in (2.6, 2.65, 2.7):
        for e in (0.5, 0.6, 0.8):
            num(bank, rng, f"Find the dry unit weight of a soil with G = {G} and e = {e} (γw = 9.81 kN/m³).",
                f"G = {G} एवं e = {e} वाली मृदा का शुष्क इकाई भार ज्ञात कीजिए (γw = 9.81 kN/m³)।",
                round(G * 9.81 / (1 + e), 2), " kN/m³", "γd = Gγw/(1 + e).", "γd = Gγw/(1 + e)।")
    for LL in (40, 45, 50, 60, 70):
        for PL in (20, 25, 30):
            num(bank, rng, f"A soil has liquid limit {LL}% and plastic limit {PL}%. What is its plasticity index?",
                f"एक मृदा की तरल सीमा {LL}% एवं प्लास्टिक सीमा {PL}% है। उसका प्लास्टिकता सूचकांक क्या है?",
                LL - PL, "%", "PI = LL − PL.", "PI = LL − PL।", step=2)
    for phi in (20, 25, 30, 35, 40):
        s = math.sin(math.radians(phi))
        num(bank, rng, f"What is Rankine's active earth pressure coefficient for φ = {phi}°?",
            f"φ = {phi}° के लिए रैंकिन का सक्रिय मृदा दाब गुणांक क्या है?",
            round((1 - s) / (1 + s), 2), "", "Ka = (1 − sin φ)/(1 + sin φ).", "Ka = (1 − sin φ)/(1 + sin φ)।", step=0.05)
    for sig in (100, 150, 200, 300):
        for u in (20, 30, 50):
            num(bank, rng, f"The total stress at a point in soil is {sig} kPa and the pore water pressure is {u} kPa. What is the effective stress?",
                f"मृदा में किसी बिंदु पर कुल प्रतिबल {sig} kPa एवं रंध्र जल दाब {u} kPa है। प्रभावी प्रतिबल क्या है?",
                sig - u, " kPa", "σ' = σ − u.", "σ' = σ − u।", step=5)
    for fck in (20, 25, 30, 35, 40):
        num(bank, rng, f"By IS 456, what is the modulus of elasticity of M{fck} concrete?", f"IS 456 के अनुसार M{fck} कंक्रीट का प्रत्यास्थता गुणांक क्या है?",
            round(5000 * math.sqrt(fck)), " MPa", "Ec = 5000√fck.", "Ec = 5000√fck।", step=2000)
    for mu in (0.25, 0.3):
        for E in (200, 210):
            num(bank, rng, f"For a steel with E = {E} GPa and Poisson's ratio {mu}, what is the modulus of rigidity?",
                f"E = {E} GPa एवं प्वासों अनुपात {mu} वाले इस्पात का दृढ़ता गुणांक क्या है?",
                round(E / (2 * (1 + mu)), 2), " GPa", "G = E / 2(1 + μ).", "G = E / 2(1 + μ)।", step=5)

    # ---- Second round: more computed practice --------------------------------------
    for E_gpa, alpha, dT in [(200, 12, 20), (200, 12, 40), (200, 12, 60), (70, 23, 30), (70, 23, 50), (110, 17, 40)]:
        num(bank, rng, f"A bar with E = {E_gpa} GPa and α = {alpha} × 10⁻⁶ per °C is fully restrained and heated by {dT} °C. What is the thermal stress?",
            f"E = {E_gpa} GPa एवं α = {alpha} × 10⁻⁶ प्रति °C की छड़ पूर्णतः अवरुद्ध है और {dT} °C गर्म की जाती है। तापीय प्रतिबल क्या है?",
            round(E_gpa * 1000 * alpha * 1e-6 * dT, 1), " MPa", "σ = EαΔT.", "σ = EαΔT।", step=10)
    for I_cm4, L in [(1000, 3), (2000, 3), (2000, 4), (5000, 5), (8000, 4), (10000, 6)]:
        num(bank, rng, f"A steel column (E = 200 GPa) hinged at both ends has I = {I_cm4} cm⁴ and length {L} m. What is Euler's crippling load?",
            f"दोनों सिरे कीलकित इस्पात स्तंभ (E = 200 GPa) का I = {I_cm4} cm⁴ एवं लंबाई {L} m है। यूलर भंजन भार क्या है?",
            round(math.pi ** 2 * 200e9 * I_cm4 * 1e-8 / L ** 2 / 1000, 1), " kN", "Pcr = π²EI/L².", "Pcr = π²EI/L²।", step=20)
    for V, b, d in [(30, 100, 200), (60, 150, 300), (90, 200, 300), (120, 200, 400), (45, 100, 300), (150, 250, 400)]:
        num(bank, rng, f"A rectangular beam {b} mm × {d} mm carries a shear force of {V} kN. What is the maximum shear stress?",
            f"{b} mm × {d} mm आयताकार बीम पर अपरूपण बल {V} kN है। अधिकतम अपरूपण प्रतिबल क्या है?",
            round(1.5 * V * 1000 / (b * d), 2), " MPa", "τmax = 1.5 V/(bd).", "τmax = 1.5 V/(bd)।", step=0.3)
    for h, b in [(2, 1), (3, 1), (4, 1), (2, 2), (3, 2), (4, 3)]:
        num(bank, rng, f"Water stands {h} m deep against a vertical wall {b} m wide. What is the total hydrostatic force (g = 9.81, ρ = 1000)?",
            f"{b} m चौड़ी ऊर्ध्वाधर दीवार के सामने जल {h} m गहरा है। कुल द्रवस्थैतिक बल क्या है (g = 9.81, ρ = 1000)?",
            round(0.5 * 9.81 * h * h * b, 2), " kN", "F = ½ρgh²b.", "F = ½ρgh²b।", step=5)
    for h in (1, 2, 5, 10, 20):
        num(bank, rng, f"What is the velocity of water flowing freely under a head of {h} m (take g = 9.81 m/s²)?",
            f"{h} m शीर्ष के अंतर्गत मुक्त बहते जल का वेग क्या है (g = 9.81 m/s²)?",
            round(math.sqrt(2 * 9.81 * h), 2), " m/s", "v = √(2gh).", "v = √(2gh)।", step=1)
    for W, a, L in [(30, 2, 10), (50, 4, 10), (60, 3, 6), (80, 2, 8), (100, 5, 10), (40, 1, 4)]:
        num(bank, rng, f"A simply supported beam of span {L} m has a point load of {W} kN at {a} m from the left support. What is the reaction at the right support?",
            f"{L} m विस्तार की सरल आधारित बीम पर बाएँ आधार से {a} m पर {W} kN भार है। दायें आधार की प्रतिक्रिया क्या है?",
            round(W * a / L, 2), " kN", "R_B = W × a / L.", "R_B = W × a / L।", step=2)
    for dL, L in [(0.5, 1000), (1, 2000), (2, 4000), (0.2, 500), (1.5, 3000)]:
        num(bank, rng, f"A bar of original length {L} mm stretches by {dL} mm. What is the strain (× 10⁻⁴)?",
            f"{L} mm लंबी छड़ {dL} mm खिंचती है। विकृति (× 10⁻⁴ में) क्या है?",
            round(dL / L * 1e4, 1), " × 10⁻⁴", "ε = δL/L.", "ε = δL/L।", step=1)
    for L, D in [(3, 0.1), (5, 0.2), (8, 0.15), (10, 0.3)]:
        num(bank, rng, f"What is the slenderness ratio of a hinged circular column of length {L} m and diameter {D} m (r = d/4)?",
            f"{L} m लंबे एवं {D} m व्यास वाले कीलकित वृत्ताकार स्तंभ का तनुता अनुपात क्या है (r = d/4)?",
            round(L / (D / 4)), "", "λ = Le/r, r = d/4.", "λ = Le/r, r = d/4।", step=20)
    for fck, fy in [(20, 415), (25, 415), (25, 500), (30, 500), (20, 250), (30, 415)]:
        num(bank, rng, f"By IS 456, what is the minimum tension steel ratio As/bd (in %) for a beam using Fe {fy}?",
            f"IS 456 के अनुसार Fe {fy} वाली बीम के लिए न्यूनतम तनन इस्पात अनुपात As/bd (% में) क्या है?",
            round(85 / fy, 2), "%", "As/bd = 0.85/fy.", "As/bd = 0.85/fy।", step=0.1)

    for W, L in [(10, 3), (12, 5), (16, 6), (25, 4), (30, 5), (18, 8)]:
        num(bank, rng, f"A simply supported beam of span {L} m carries a UDL of {W} kN/m. What is the reaction at each support?",
            f"{L} m विस्तार की सरल आधारित बीम पर {W} kN/m समान वितरित भार है। प्रत्येक आधार की प्रतिक्रिया क्या है?",
            W * L / 2, " kN", "R = wL/2.", "R = wL/2।", step=5)
    return bank
