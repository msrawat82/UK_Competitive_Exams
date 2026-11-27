"""Electrical engineering, systems paper: electronics, digital electronics,
microprocessors, control systems, protection, power electronics and drives,
utilisation, installation and energy management."""
import math

from .common import Bank, new_rng
from .eng import F, facts, group, num

S = "elec_systems"


def build():
    rng = new_rng(S)
    bank = Bank(S, "elsy")

    group(bank, rng, "es_formulas", "Electronics and control: formulas", "इलेक्ट्रॉनिक्स एवं नियंत्रण: सूत्र", [
        F("average output of a full-wave rectifier with peak input Vm", "शिखर निवेश Vm वाले पूर्ण-तरंग दिष्टकारी का औसत निर्गत", "2Vm/π"),
        F("average output of a half-wave rectifier with peak input Vm", "शिखर निवेश Vm वाले अर्ध-तरंग दिष्टकारी का औसत निर्गत", "Vm/π"),
        F("voltage gain of an inverting op-amp amplifier", "प्रतिलोम ऑप-एम्प प्रवर्धक का वोल्टता लाभ", "−Rf/R₁"),
        F("voltage gain of a non-inverting op-amp amplifier", "अप्रतिलोम ऑप-एम्प प्रवर्धक का वोल्टता लाभ", "1 + Rf/R₁"),
        F("relation between α and β of a transistor", "ट्रांजिस्टर के α एवं β में संबंध", "α = β/(1 + β)"),
        F("closed-loop transfer function with negative feedback", "ऋणात्मक पुनर्भरण वाले बंद-लूप तंत्र का स्थानांतरण फलन", "G/(1 + GH)"),
        F("peak overshoot of a second-order underdamped system", "द्वितीय कोटि अल्प-अवमंदित तंत्र का शिखर अतिक्रमण", "e^(−πζ/√(1−ζ²))"),
        F("2% settling time of a second-order system", "द्वितीय कोटि तंत्र का 2% स्थापन समय", "4/(ζωn)"),
        F("illuminance at distance d from a point source of intensity I (normal incidence)", "तीव्रता I के बिंदु स्रोत से दूरी d पर प्रदीप्ति (अभिलंब आपतन)", "E = I/d²"),
        F("average output of a single-phase fully controlled bridge rectifier (firing angle α)", "एकल कला पूर्ण-नियंत्रित सेतु दिष्टकारी का औसत निर्गत (फायरिंग कोण α)", "(2Vm/π) cos α"),
        F("output voltage of a DC chopper with duty ratio D and supply Vs", "कर्तव्य अनुपात D एवं आपूर्ति Vs वाले DC चॉपर की निर्गत वोल्टता", "D × Vs"),
        F("Barkhausen criterion for sustained oscillations", "सतत दोलन हेतु बार्कहाउज़न मापदंड", "|Aβ| = 1 and phase shift 0° (or 360°)"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "es_electronics", "Analog electronics", "एनालॉग इलेक्ट्रॉनिक्स", [
        ("What is the approximate forward voltage drop of a silicon diode?", "सिलिकॉन डायोड का अग्र वोल्टता पतन लगभग कितना होता है?", "0.7 V", ["0.3 V", "1.5 V", "2.0 V"], "Si ≈ 0.7 V; Ge ≈ 0.3 V.", "Si ≈ 0.7 V; Ge ≈ 0.3 V।"),
        ("A Zener diode is normally operated in:", "ज़ेनर डायोड सामान्यतः किस अवस्था में चलाया जाता है?", ("reverse breakdown region", "उत्क्रम भंजन क्षेत्र"), [("forward region", "अग्र क्षेत्र"), ("cut-off only", "केवल कट-ऑफ"), ("saturation", "संतृप्ति")], "Zener – voltage regulation in reverse breakdown.", "ज़ेनर – उत्क्रम भंजन में वोल्टता नियमन।"),
        ("The maximum efficiency of a half-wave rectifier is:", "अर्ध-तरंग दिष्टकारी की अधिकतम दक्षता है:", "40.6%", ["81.2%", "50%", "100%"], "Half-wave: 40.6%; full-wave: 81.2%.", "अर्ध-तरंग: 40.6%; पूर्ण-तरंग: 81.2%।"),
        ("The maximum efficiency of a full-wave rectifier is:", "पूर्ण-तरंग दिष्टकारी की अधिकतम दक्षता है:", "81.2%", ["40.6%", "50%", "78.5%"], "Full-wave: 81.2%.", "पूर्ण-तरंग: 81.2%।"),
        ("Which transistor configuration has a voltage gain close to one and a high input impedance?", "किस ट्रांजिस्टर विन्यास का वोल्टता लाभ लगभग एक एवं निवेश प्रतिबाधा उच्च होती है?", ("Common collector (emitter follower)", "उभयनिष्ठ संग्राहक (एमिटर फॉलोअर)"), [("Common emitter", "उभयनिष्ठ उत्सर्जक"), ("Common base", "उभयनिष्ठ आधार"), ("Cascode only", "केवल कैस्कोड")], "Emitter follower – buffer.", "एमिटर फॉलोअर – बफर।"),
        ("Which transistor configuration gives the highest power gain?", "किस ट्रांजिस्टर विन्यास में शक्ति लाभ सर्वाधिक होता है?", ("Common emitter", "उभयनिष्ठ उत्सर्जक"), [("Common base", "उभयनिष्ठ आधार"), ("Common collector", "उभयनिष्ठ संग्राहक"), ("They are all equal", "सभी समान")], "CE has high voltage and current gain.", "CE में वोल्टता एवं धारा लाभ दोनों उच्च।"),
        ("A transistor used as a switch operates between:", "स्विच के रूप में प्रयुक्त ट्रांजिस्टर किन दो अवस्थाओं में चलता है?", ("cut-off and saturation", "कट-ऑफ एवं संतृप्ति"), [("active and breakdown", "सक्रिय एवं भंजन"), ("active and cut-off", "सक्रिय एवं कट-ऑफ"), ("saturation and breakdown", "संतृप्ति एवं भंजन")], "Switch: OFF in cut-off, ON in saturation.", "स्विच: कट-ऑफ में OFF, संतृप्ति में ON।"),
        ("Which amplifier class conducts for the full 360° of the input cycle?", "कौन-सा प्रवर्धक वर्ग निवेश चक्र के पूरे 360° में चालन करता है?", ("Class A", "वर्ग A"), [("Class B", "वर्ग B"), ("Class C", "वर्ग C"), ("Class AB", "वर्ग AB")], "Class A – 360°; B – 180°.", "वर्ग A – 360°; B – 180°।"),
        ("What is the theoretical maximum efficiency of a Class B push-pull amplifier?", "वर्ग B पुश-पुल प्रवर्धक की सैद्धांतिक अधिकतम दक्षता क्या है?", "78.5%", ["25%", "50%", "100%"], "Class B – π/4 = 78.5%.", "वर्ग B – π/4 = 78.5%।"),
        ("In an ideal op-amp, the input impedance is:", "आदर्श ऑप-एम्प में निवेश प्रतिबाधा होती है:", ("infinite", "अनंत"), [("zero", "शून्य"), ("1 kΩ", "1 kΩ"), ("equal to output impedance", "निर्गत प्रतिबाधा के बराबर")], "Ideal op-amp: Zin = ∞, Zout = 0, gain = ∞.", "आदर्श ऑप-एम्प: Zin = ∞, Zout = 0, लाभ = ∞।"),
        ("In an ideal op-amp, the output impedance is:", "आदर्श ऑप-एम्प में निर्गत प्रतिबाधा होती है:", ("zero", "शून्य"), [("infinite", "अनंत"), ("100 Ω", "100 Ω"), ("equal to input impedance", "निवेश प्रतिबाधा के बराबर")], "Ideal op-amp: Zout = 0.", "आदर्श ऑप-एम्प: Zout = 0।"),
        ("Which oscillator uses two capacitors and one inductor in its tank circuit?", "किस दोलित्र के टैंक परिपथ में दो संधारित्र एवं एक प्रेरक होता है?", ("Colpitts oscillator", "कोलपिट्स दोलित्र"), [("Hartley oscillator", "हार्टले दोलित्र"), ("Wien bridge oscillator", "वीन सेतु दोलित्र"), ("RC phase-shift oscillator", "RC कला-विस्थापन दोलित्र")], "Colpitts – two capacitors; Hartley – two inductors.", "कोलपिट्स – दो संधारित्र; हार्टले – दो प्रेरक।"),
        ("Which oscillator has the best frequency stability?", "किस दोलित्र की आवृत्ति स्थिरता सर्वश्रेष्ठ होती है?", ("Crystal oscillator", "क्रिस्टल दोलित्र"), [("RC phase-shift oscillator", "RC कला-विस्थापन दोलित्र"), ("Hartley oscillator", "हार्टले दोलित्र"), ("Colpitts oscillator", "कोलपिट्स दोलित्र")], "Quartz crystal – very stable.", "क्वार्ट्ज़ क्रिस्टल – अत्यंत स्थिर।"),
        ("A Schmitt trigger is a comparator with:", "श्मिट ट्रिगर एक तुलनित्र है जिसमें होता है:", ("hysteresis", "शैथिल्य (हिस्टेरेसिस)"), [("no feedback", "कोई पुनर्भरण नहीं"), ("negative feedback only", "केवल ऋणात्मक पुनर्भरण"), ("unity gain", "इकाई लाभ")], "Positive feedback gives two thresholds.", "धनात्मक पुनर्भरण दो देहली देता है।"),
    ])

    facts(bank, rng, "es_digital", "Digital electronics and microprocessors", "डिजिटल इलेक्ट्रॉनिक्स एवं माइक्रोप्रोसेसर", [
        ("Which gates are called universal gates?", "कौन-से गेट सार्वत्रिक गेट कहलाते हैं?", ("NAND and NOR", "NAND एवं NOR"), [("AND and OR", "AND एवं OR"), ("XOR and XNOR", "XOR एवं XNOR"), ("NOT and AND", "NOT एवं AND")], "Any logic can be built from NAND or NOR alone.", "NAND या NOR अकेले से कोई भी तर्क बन सकता है।"),
        ("In a half adder, the sum output is given by:", "अर्ध योजक में योग निर्गत किससे प्राप्त होता है?", ("XOR of the inputs", "निवेशों का XOR"), [("AND of the inputs", "निवेशों का AND"), ("OR of the inputs", "निवेशों का OR"), ("NAND of the inputs", "निवेशों का NAND")], "Sum = A ⊕ B; Carry = A·B.", "योग = A ⊕ B; कैरी = A·B।"),
        ("In a half adder, the carry output is given by:", "अर्ध योजक में कैरी निर्गत किससे प्राप्त होता है?", ("AND of the inputs", "निवेशों का AND"), [("XOR of the inputs", "निवेशों का XOR"), ("OR of the inputs", "निवेशों का OR"), ("NOR of the inputs", "निवेशों का NOR")], "Carry = A·B.", "कैरी = A·B।"),
        ("In a JK flip-flop, J = K = 1 causes the output to:", "JK फ्लिप-फ्लॉप में J = K = 1 होने पर निर्गत:", ("toggle", "टॉगल करता है"), [("set", "सेट होता है"), ("reset", "रीसेट होता है"), ("remain unchanged", "अपरिवर्तित रहता है")], "J = K = 1 – toggle.", "J = K = 1 – टॉगल।"),
        ("The race-around condition in a JK flip-flop is avoided by using a:", "JK फ्लिप-फ्लॉप की रेस-अराउंड स्थिति किससे दूर होती है?", ("master–slave configuration", "मास्टर-स्लेव विन्यास"), [("larger supply voltage", "अधिक आपूर्ति वोल्टता"), ("a diode at the output", "निर्गत पर डायोड"), ("a pull-up resistor", "पुल-अप प्रतिरोधक")], "Master–slave breaks the feedback loop.", "मास्टर-स्लेव फीडबैक लूप तोड़ता है।"),
        ("How many select lines does a 16:1 multiplexer have?", "16:1 बहुसंकेतक में कितनी चयन लाइनें होती हैं?", "4", ["2", "8", "16"], "2⁴ = 16 inputs.", "2⁴ = 16 निवेश।"),
        ("What is the minimum number of flip-flops needed for a mod-10 counter?", "मॉड-10 गणक के लिए न्यूनतम कितने फ्लिप-फ्लॉप चाहिए?", "4", ["3", "5", "10"], "2³ = 8 < 10 ≤ 2⁴ = 16.", "2³ = 8 < 10 ≤ 2⁴ = 16।"),
        ("Which memory is volatile?", "कौन-सी मेमोरी वाष्पशील (वोलेटाइल) है?", ("RAM", "RAM"), [("ROM", "ROM"), ("EPROM", "EPROM"), ("Flash memory", "फ्लैश मेमोरी")], "RAM loses data without power.", "बिजली जाने पर RAM का डेटा मिट जाता है।"),
        ("How wide is the data bus of the 8085 microprocessor?", "8085 माइक्रोप्रोसेसर की डेटा बस कितनी चौड़ी है?", "8 bits", ["4 bits", "16 bits", "32 bits"], "8085 – 8-bit data bus, 16-bit address bus.", "8085 – 8-बिट डेटा बस, 16-बिट पता बस।"),
        ("How much memory can the 8085 address directly?", "8085 सीधे कितनी मेमोरी का पता लगा सकता है?", "64 KB", ["16 KB", "256 KB", "1 MB"], "16 address lines – 2¹⁶ = 64 K locations.", "16 पता लाइनें – 2¹⁶ = 64 K स्थान।"),
        ("How much memory can the 8086 microprocessor address?", "8086 माइक्रोप्रोसेसर कितनी मेमोरी का पता लगा सकता है?", "1 MB", ["64 KB", "4 MB", "16 MB"], "20 address lines – 1 MB.", "20 पता लाइनें – 1 MB।"),
        ("Which interrupt has the highest priority in the 8085?", "8085 में किस इंटरप्ट की प्राथमिकता सर्वाधिक है?", "TRAP", ["INTR", "RST 5.5", "RST 7.5"], "TRAP is non-maskable and highest priority.", "TRAP अनिवार्य एवं सर्वोच्च प्राथमिकता।"),
        ("How many flags does the 8085 have?", "8085 में कितने फ्लैग होते हैं?", "5", ["4", "6", "8"], "S, Z, AC, P, CY.", "S, Z, AC, P, CY।"),
        ("The 8051 microcontroller has how many I/O port lines?", "8051 माइक्रोकंट्रोलर में कितनी I/O पोर्ट लाइनें हैं?", "32", ["8", "16", "64"], "Four 8-bit ports = 32 lines.", "चार 8-बिट पोर्ट = 32 लाइनें।"),
    ])

    facts(bank, rng, "es_control", "Control systems", "नियंत्रण प्रणालियाँ", [
        ("A second-order system with damping ratio ζ = 1 is:", "ζ = 1 अवमंदन अनुपात वाला द्वितीय कोटि तंत्र है:", ("critically damped", "क्रांतिक अवमंदित"), [("underdamped", "अल्प-अवमंदित"), ("overdamped", "अति-अवमंदित"), ("undamped", "अनवमंदित")], "ζ < 1 under, ζ = 1 critical, ζ > 1 over.", "ζ < 1 अल्प, ζ = 1 क्रांतिक, ζ > 1 अति।"),
        ("A system with ζ = 0 is:", "ζ = 0 वाला तंत्र है:", ("undamped (sustained oscillation)", "अनवमंदित (सतत दोलन)"), [("critically damped", "क्रांतिक अवमंदित"), ("overdamped", "अति-अवमंदित"), ("unstable always", "सदैव अस्थिर")], "ζ = 0 – undamped.", "ζ = 0 – अनवमंदित।"),
        ("The transfer function of a system is the ratio of the Laplace transform of output to input with:", "स्थानांतरण फलन निर्गत एवं निवेश के लाप्लास रूपांतर का अनुपात है, जब:", ("zero initial conditions", "प्रारंभिक अवस्थाएँ शून्य हों"), [("non-zero initial conditions", "प्रारंभिक अवस्थाएँ अशून्य हों"), ("infinite gain", "अनंत लाभ हो"), ("feedback removed only", "केवल पुनर्भरण हटा हो")], "Zero initial conditions.", "शून्य प्रारंभिक अवस्थाएँ।"),
        ("Which criterion finds stability from the coefficients of the characteristic equation?", "अभिलाक्षणिक समीकरण के गुणांकों से स्थिरता कौन-सा मापदंड बताता है?", ("Routh–Hurwitz criterion", "रौथ-हर्विट्ज़ मापदंड"), [("Nyquist criterion", "नाइक्विस्ट मापदंड"), ("Bode plot", "बोडे आलेख"), ("Nichols chart", "निकोल्स चार्ट")], "Routh array – stability without finding roots.", "रौथ सारणी – मूल निकाले बिना स्थिरता।"),
        ("In a PID controller, the integral action mainly:", "PID नियंत्रक में समाकल क्रिया मुख्यतः:", ("eliminates steady-state error", "स्थिर-अवस्था त्रुटि समाप्त करती है"), [("increases the rise time", "उत्थान समय बढ़ाती है"), ("adds damping only", "केवल अवमंदन जोड़ती है"), ("amplifies noise only", "केवल शोर बढ़ाती है")], "Integral action removes offset.", "समाकल क्रिया ऑफसेट हटाती है।"),
        ("In a PID controller, the derivative action mainly:", "PID नियंत्रक में अवकल क्रिया मुख्यतः:", ("improves damping and transient response", "अवमंदन एवं क्षणिक प्रतिक्रिया सुधारती है"), [("removes steady-state error", "स्थिर-अवस्था त्रुटि हटाती है"), ("increases steady-state error", "स्थिर-अवस्था त्रुटि बढ़ाती है"), ("has no effect on speed", "गति पर कोई प्रभाव नहीं")], "Derivative – anticipates the error.", "अवकल – त्रुटि का पूर्वानुमान।"),
        ("The type of a control system is determined by the number of:", "नियंत्रण प्रणाली का प्रकार किसकी संख्या से तय होता है?", ("poles at the origin in the open-loop transfer function", "खुला-लूप स्थानांतरण फलन में मूल बिंदु पर ध्रुवों"), [("zeros at infinity", "अनंत पर शून्यों"), ("poles in the right half plane", "दायें अर्ध समतल के ध्रुवों"), ("total number of poles", "कुल ध्रुवों")], "Type = number of integrators.", "प्रकार = समाकलकों की संख्या।"),
        ("A device used as an error detector in a servo system is a:", "सर्वो प्रणाली में त्रुटि संसूचक के रूप में प्रयुक्त युक्ति है:", ("synchro", "सिंक्रो"), [("rectifier", "दिष्टकारी"), ("transformer", "ट्रांसफार्मर"), ("fuse", "फ्यूज़")], "Synchro pair – angular error.", "सिंक्रो युग्म – कोणीय त्रुटि।"),
        ("Negative feedback in an amplifier generally:", "प्रवर्धक में ऋणात्मक पुनर्भरण सामान्यतः:", ("reduces gain but improves stability and bandwidth", "लाभ घटाता है पर स्थिरता एवं बैंडविड्थ बढ़ाता है"), [("increases gain and reduces bandwidth", "लाभ बढ़ाता है, बैंडविड्थ घटाता है"), ("makes it an oscillator", "इसे दोलित्र बनाता है"), ("has no effect", "कोई प्रभाव नहीं")], "Gain ↓, stability ↑, bandwidth ↑.", "लाभ ↓, स्थिरता ↑, बैंडविड्थ ↑।"),
    ])

    facts(bank, rng, "es_protection", "Switchgear and protection", "स्विचगियर एवं सुरक्षा", [
        ("A Buchholz relay is used to protect:", "बुखोल्ज़ रिले किसकी सुरक्षा हेतु प्रयुक्त होता है?", ("a transformer against internal faults", "ट्रांसफार्मर की आंतरिक दोषों से"), [("an alternator against overspeed", "अल्टरनेटर की अतिचाल से"), ("a transmission line against lightning", "पारेषण लाइन की तड़ित से"), ("a motor against overload", "मोटर की अतिभार से")], "It senses gas from oil decomposition.", "यह तेल के अपघटन से बनी गैस को पहचानता है।"),
        ("A Buchholz relay is placed between:", "बुखोल्ज़ रिले कहाँ लगाया जाता है?", ("the conservator and the transformer tank", "कंज़र्वेटर एवं ट्रांसफार्मर टंकी के बीच"), [("the bushings and the line", "बुशिंग एवं लाइन के बीच"), ("the radiator and the core", "रेडिएटर एवं क्रोड के बीच"), ("the tap changer and the winding", "टैप चेंजर एवं वाइंडिंग के बीच")], "Pipe from tank to conservator.", "टंकी से कंज़र्वेटर की पाइप में।"),
        ("An isolator is designed to be operated:", "आइसोलेटर को किस अवस्था में संचालित किया जाना चाहिए?", ("only when the circuit is off-load", "केवल जब परिपथ पर लोड न हो"), [("on full load", "पूर्ण लोड पर"), ("during a fault", "दोष के समय"), ("only on DC", "केवल DC पर")], "Isolators have no arc-quenching capability.", "आइसोलेटर में चाप बुझाने की क्षमता नहीं होती।"),
        ("A circuit breaker can be operated:", "सर्किट ब्रेकर संचालित किया जा सकता है:", ("on load and during faults", "लोड पर एवं दोष के समय"), [("only off-load", "केवल बिना लोड"), ("only manually when de-energised", "केवल निरुर्जित अवस्था में हाथ से"), ("only at zero voltage", "केवल शून्य वोल्टता पर")], "Breakers quench the arc.", "ब्रेकर चाप बुझाते हैं।"),
        ("Which gas is used as the arc-quenching medium in modern high-voltage circuit breakers?", "आधुनिक उच्च-वोल्टता ब्रेकरों में चाप बुझाने का माध्यम कौन-सी गैस है?", "SF₆", ["CO₂", "N₂", "H₂"], "SF₆ has high dielectric strength.", "SF₆ की परावैद्युत सामर्थ्य उच्च होती है।"),
        ("A lightning arrester (surge diverter) protects equipment against:", "तड़ित अवरोधक (सर्ज डाइवर्टर) उपकरणों को किससे बचाता है?", ("over-voltage surges", "अति-वोल्टता सर्ज"), [("under-voltage", "अल्प-वोल्टता"), ("low power factor", "निम्न शक्ति गुणांक"), ("harmonics only", "केवल हार्मोनिक")], "It diverts surge current to earth.", "यह सर्ज धारा को भू में भेजता है।"),
        ("Which relay is mainly used for the protection of transmission lines?", "पारेषण लाइनों की सुरक्षा हेतु मुख्यतः कौन-सा रिले प्रयुक्त होता है?", ("Distance (impedance) relay", "दूरी (प्रतिबाधा) रिले"), [("Buchholz relay", "बुखोल्ज़ रिले"), ("Thermal relay only", "केवल तापीय रिले"), ("Reverse power relay", "प्रतीप शक्ति रिले")], "Distance relay measures Z to the fault.", "दूरी रिले दोष तक Z मापता है।"),
        ("Which relay compares currents entering and leaving a protected zone?", "सुरक्षित क्षेत्र में प्रवेश एवं निकास धाराओं की तुलना कौन-सा रिले करता है?", ("Differential relay", "अंतर (डिफरेंशियल) रिले"), [("Overcurrent relay", "अधिधारा रिले"), ("Distance relay", "दूरी रिले"), ("Buchholz relay", "बुखोल्ज़ रिले")], "Differential relay – zone protection.", "अंतर रिले – क्षेत्र सुरक्षा।"),
        ("An RCCB (ELCB) used for personal protection typically trips at a leakage current of:", "व्यक्तिगत सुरक्षा हेतु RCCB (ELCB) सामान्यतः कितनी क्षरण धारा पर ट्रिप होता है?", "30 mA", ["3 A", "300 A", "0.3 mA"], "30 mA – shock protection.", "30 mA – झटका सुरक्षा।"),
        ("Earthing of electrical equipment is done mainly to:", "विद्युत उपकरणों का भू-संपर्कन मुख्यतः किसलिए किया जाता है?", ("protect persons from shock by giving a low-resistance path to earth", "भू तक निम्न प्रतिरोध पथ देकर व्यक्तियों को झटके से बचाने हेतु"), [("increase the power factor", "शक्ति गुणांक बढ़ाने हेतु"), ("reduce the supply frequency", "आपूर्ति आवृत्ति घटाने हेतु"), ("increase the load", "लोड बढ़ाने हेतु")], "Earthing carries fault current safely.", "भू-संपर्कन दोष धारा को सुरक्षित बहाता है।"),
    ])

    facts(bank, rng, "es_drives", "Power electronics, drives and utilisation", "शक्ति इलेक्ट्रॉनिक्स, ड्राइव एवं उपयोग", [
        ("A thyristor (SCR) has how many PN junctions?", "थाइरिस्टर (SCR) में कितने PN संधि होते हैं?", "3", ["1", "2", "4"], "Four layers P-N-P-N = three junctions.", "चार परतें P-N-P-N = तीन संधि।"),
        ("A conducting SCR is turned off by:", "चालू SCR को बंद किया जाता है:", ("reducing the anode current below the holding current", "एनोड धारा को धारण धारा से कम करके"), [("removing the gate pulse only", "केवल गेट पल्स हटाकर"), ("increasing the gate current", "गेट धारा बढ़ाकर"), ("applying a forward gate voltage", "अग्र गेट वोल्टता लगाकर")], "Gate loses control once the SCR latches.", "लैच होने के बाद गेट का नियंत्रण नहीं रहता।"),
        ("Which device is a bidirectional (AC) switch with a gate?", "गेट सहित द्विदिशीय (AC) स्विच कौन-सा है?", ("TRIAC", "ट्राइएक"), [("SCR", "SCR"), ("Diode", "डायोड"), ("UJT", "UJT")], "TRIAC conducts in both directions.", "ट्राइएक दोनों दिशाओं में चालन करता है।"),
        ("A device that converts DC to variable-frequency AC is called an:", "DC को परिवर्ती आवृत्ति AC में बदलने वाली युक्ति कहलाती है:", ("inverter", "इन्वर्टर"), [("rectifier", "दिष्टकारी"), ("chopper", "चॉपर"), ("transformer", "ट्रांसफार्मर")], "Inverter – DC to AC.", "इन्वर्टर – DC से AC।"),
        ("A device that converts fixed DC to variable DC is called a:", "स्थिर DC को परिवर्ती DC में बदलने वाली युक्ति कहलाती है:", ("chopper", "चॉपर"), [("inverter", "इन्वर्टर"), ("cycloconverter", "साइक्लोकन्वर्टर"), ("rectifier", "दिष्टकारी")], "Chopper – DC to DC.", "चॉपर – DC से DC।"),
        ("A cycloconverter converts:", "साइक्लोकन्वर्टर बदलता है:", ("AC of one frequency to AC of another frequency", "एक आवृत्ति के AC को दूसरी आवृत्ति के AC में"), [("AC to DC", "AC को DC में"), ("DC to AC", "DC को AC में"), ("DC to DC", "DC को DC में")], "Frequency changer.", "आवृत्ति परिवर्तक।"),
        ("The IGBT combines the characteristics of:", "IGBT किनके गुणों को मिलाता है?", ("a BJT and a MOSFET", "BJT एवं MOSFET"), [("a diode and a resistor", "डायोड एवं प्रतिरोधक"), ("an SCR and a TRIAC", "SCR एवं ट्राइएक"), ("a JFET and a Zener", "JFET एवं ज़ेनर")], "Insulated gate with bipolar output.", "विसंवाहित गेट एवं द्विध्रुवी निर्गत।"),
        ("Indian Railways electrified main lines use which traction supply?", "भारतीय रेल की विद्युतीकृत मुख्य लाइनें कौन-सी कर्षण आपूर्ति प्रयोग करती हैं?", ("25 kV, 50 Hz single-phase AC", "25 kV, 50 Hz एकल कला AC"), [("1500 V DC", "1500 V DC"), ("11 kV three-phase", "11 kV त्रिकला"), ("440 V three-phase", "440 V त्रिकला")], "25 kV AC overhead traction.", "25 kV AC ओवरहेड कर्षण।"),
        ("In regenerative braking of an electric drive, the motor:", "विद्युत ड्राइव की पुनर्योजी ब्रेकिंग में मोटर:", ("acts as a generator and returns energy to the supply", "जनित्र बनकर ऊर्जा आपूर्ति में लौटाती है"), [("is disconnected", "विच्छेदित हो जाती है"), ("stops drawing flux", "फ्लक्स लेना बंद करती है"), ("heats the brake shoes", "ब्रेक शू गर्म करती है")], "Kinetic energy is fed back.", "गतिज ऊर्जा वापस दी जाती है।"),
        ("The efficiency of a lamp in producing light is expressed as its:", "लैंप की प्रकाश उत्पन्न करने की दक्षता किससे व्यक्त होती है?", ("luminous efficacy (lumens per watt)", "ज्योति दक्षता (लुमेन प्रति वाट)"), [("illuminance (lux)", "प्रदीप्ति (लक्स)"), ("luminous intensity (candela)", "ज्योति तीव्रता (कैंडेला)"), ("colour temperature (kelvin)", "वर्ण ताप (केल्विन)")], "lm/W.", "lm/W।"),
        ("Which lamp type has the highest luminous efficacy among these?", "इनमें से किस लैंप की ज्योति दक्षता सर्वाधिक है?", ("LED lamp", "LED लैंप"), [("Incandescent lamp", "तापदीप्त लैंप"), ("Halogen lamp", "हैलोजन लैंप"), ("Carbon filament lamp", "कार्बन तंतु लैंप")], "LED > CFL > incandescent.", "LED > CFL > तापदीप्त।"),
        ("The Betz limit for the maximum power extracted by a wind turbine is:", "पवन टरबाइन द्वारा अधिकतम शक्ति निष्कर्षण की बेट्ज़ सीमा है:", "59.3%", ["16%", "75%", "100%"], "Betz limit = 16/27 ≈ 59.3%.", "बेट्ज़ सीमा = 16/27 ≈ 59.3%।"),
        ("The output of a solar photovoltaic cell is:", "सौर प्रकाशवोल्टीय सेल का निर्गत होता है:", ("direct current", "दिष्ट धारा"), [("alternating current", "प्रत्यावर्ती धारा"), ("three-phase AC", "त्रिकला AC"), ("pulsating AC only", "केवल स्पंदित AC")], "PV gives DC; an inverter makes AC.", "PV से DC; इन्वर्टर से AC।"),
        ("Which Indian body promotes energy efficiency and star labelling of appliances?", "भारत में ऊर्जा दक्षता एवं उपकरणों की स्टार लेबलिंग कौन संस्था बढ़ाती है?", ("Bureau of Energy Efficiency (BEE)", "ऊर्जा दक्षता ब्यूरो (BEE)"), [("Central Electricity Authority (CEA)", "केंद्रीय विद्युत प्राधिकरण (CEA)"), ("Bureau of Indian Standards (BIS)", "भारतीय मानक ब्यूरो (BIS)"), ("NTPC", "NTPC")], "BEE – star rating programme.", "BEE – स्टार रेटिंग कार्यक्रम।"),
        ("What is the standard single-phase supply voltage in India?", "भारत में मानक एकल कला आपूर्ति वोल्टता क्या है?", "230 V", ["110 V", "240 V (3-phase)", "400 V"], "230 V single-phase, 415 V three-phase, 50 Hz.", "230 V एकल कला, 415 V त्रिकला, 50 Hz।"),
        ("What is the colour of the neutral wire as per the current Indian wiring practice?", "वर्तमान भारतीय वायरिंग प्रथा में उदासीन तार का रंग क्या है?", ("Black", "काला"), [("Red", "लाल"), ("Yellow", "पीला"), ("Blue", "नीला")], "Phases red, yellow, blue; neutral black; earth green.", "फेज़ लाल, पीला, नीला; उदासीन काला; भू हरा।"),
        ("Power factor improvement in industry is generally done using:", "उद्योग में शक्ति गुणांक सुधार सामान्यतः किससे किया जाता है?", ("capacitor banks", "संधारित्र बैंक"), [("series resistors", "श्रेणी प्रतिरोधक"), ("more motors", "अधिक मोटरें"), ("longer cables", "लंबी केबलें")], "Capacitors supply leading kVAR.", "संधारित्र अग्र kVAR देते हैं।"),
    ])

    # ---- Computed questions -----------------------------------------------------------
    for Vm in (10, 20, 50, 100, 325):
        num(bank, rng, f"A full-wave rectifier has a peak input of {Vm} V. What is the average DC output (ideal diodes)?",
            f"पूर्ण-तरंग दिष्टकारी का शिखर निवेश {Vm} V है। औसत DC निर्गत क्या है (आदर्श डायोड)?",
            round(2 * Vm / math.pi, 2), " V", "Vdc = 2Vm/π.", "Vdc = 2Vm/π।", step=3)
        num(bank, rng, f"A half-wave rectifier has a peak input of {Vm} V. What is the average DC output (ideal diode)?",
            f"अर्ध-तरंग दिष्टकारी का शिखर निवेश {Vm} V है। औसत DC निर्गत क्या है (आदर्श डायोड)?",
            round(Vm / math.pi, 2), " V", "Vdc = Vm/π.", "Vdc = Vm/π।", step=2)
    for Rf in (10, 20, 100):
        for R1 in (1, 2, 5, 10):
            num(bank, rng, f"An inverting op-amp amplifier has Rf = {Rf} kΩ and R₁ = {R1} kΩ. What is its voltage gain?",
                f"एक प्रतिलोम ऑप-एम्प प्रवर्धक में Rf = {Rf} kΩ एवं R₁ = {R1} kΩ है। उसका वोल्टता लाभ क्या है?",
                -Rf / R1, "", "Gain = −Rf/R₁.", "लाभ = −Rf/R₁।", step=1, positive=False)
            num(bank, rng, f"A non-inverting op-amp amplifier has Rf = {Rf} kΩ and R₁ = {R1} kΩ. What is its voltage gain?",
                f"एक अप्रतिलोम ऑप-एम्प प्रवर्धक में Rf = {Rf} kΩ एवं R₁ = {R1} kΩ है। उसका वोल्टता लाभ क्या है?",
                1 + Rf / R1, "", "Gain = 1 + Rf/R₁.", "लाभ = 1 + Rf/R₁।", step=1)
    for b in ("1011", "1101", "10010", "11111", "100000", "110011", "1000", "10101"):
        num(bank, rng, f"What is the decimal value of the binary number {b}?", f"द्विआधारी संख्या {b} का दशमलव मान क्या है?",
            int(b, 2), "", f"Binary {b} = {int(b, 2)}.", f"द्विआधारी {b} = {int(b, 2)}।", step=2, unit_hi="")
    for h in ("1F", "2A", "FF", "A5", "3C", "10", "7F", "B2"):
        num(bank, rng, f"What is the decimal value of the hexadecimal number {h}?", f"षोडश-आधारी संख्या {h} का दशमलव मान क्या है?",
            int(h, 16), "", f"Hex {h} = {int(h, 16)}.", f"षोडश {h} = {int(h, 16)}।", step=8, unit_hi="")
    for n in (8, 10, 12, 16, 20):
        num(bank, rng, f"A memory chip has {n} address lines. How many locations can it address?", f"एक मेमोरी चिप में {n} पता लाइनें हैं। वह कितने स्थानों का पता लगा सकती है?",
            2 ** n, "", f"2^{n} = {2 ** n}.", f"2^{n} = {2 ** n}।", step=max(2, 2 ** n // 4), unit_hi="")
    for zeta in (0.1, 0.3, 0.5, 0.7):
        mp = math.exp(-math.pi * zeta / math.sqrt(1 - zeta ** 2)) * 100
        num(bank, rng, f"What is the percentage peak overshoot of a second-order system with ζ = {zeta}?", f"ζ = {zeta} वाले द्वितीय कोटि तंत्र का प्रतिशत शिखर अतिक्रमण क्या है?",
            round(mp, 1), "%", "Mp = exp(−πζ/√(1−ζ²)) × 100.", "Mp = exp(−πζ/√(1−ζ²)) × 100।", step=4)
    for zeta in (0.5, 0.8):
        for wn in (2, 4, 5, 10):
            num(bank, rng, f"A second-order system has ζ = {zeta} and ωn = {wn} rad/s. What is its 2% settling time?",
                f"एक द्वितीय कोटि तंत्र में ζ = {zeta} एवं ωn = {wn} rad/s है। इसका 2% स्थापन समय क्या है?",
                round(4 / (zeta * wn), 2), " s", "ts = 4/(ζωn).", "ts = 4/(ζωn)।", step=0.5)
    for G in (10, 20, 50, 100):
        for H in (0.05, 0.1, 0.2):
            num(bank, rng, f"A negative-feedback system has forward gain G = {G} and feedback H = {H}. What is the closed-loop gain?",
                f"ऋणात्मक पुनर्भरण तंत्र में अग्र लाभ G = {G} एवं पुनर्भरण H = {H} है। बंद-लूप लाभ क्या है?",
                round(G / (1 + G * H), 2), "", "Gcl = G/(1 + GH).", "Gcl = G/(1 + GH)।", step=1)
    for I, d in [(100, 2), (200, 2), (400, 4), (500, 5), (800, 4), (1000, 5)]:
        num(bank, rng, f"A lamp of intensity {I} cd is {d} m above a surface directly below it. What is the illuminance?",
            f"{I} cd तीव्रता का लैंप सतह से ठीक {d} m ऊपर है। प्रदीप्ति क्या है?",
            round(I / d ** 2, 2), " lux", "E = I/d².", "E = I/d²।", step=5, unit_hi=" लक्स")
    for D in (0.25, 0.5, 0.75):
        for Vs in (100, 200, 400):
            num(bank, rng, f"A DC chopper with duty ratio {D} operates from {Vs} V. What is the average output voltage?",
                f"कर्तव्य अनुपात {D} वाला DC चॉपर {Vs} V पर चलता है। औसत निर्गत वोल्टता क्या है?",
                D * Vs, " V", "Vo = D × Vs.", "Vo = D × Vs।", step=10)
    for P, pf in [(100, 0.6), (100, 0.8), (200, 0.6), (200, 0.8), (50, 0.6), (150, 0.8)]:
        q = P * math.tan(math.acos(pf))
        num(bank, rng, f"A {P} kW load works at power factor {pf} lagging. How many kVAR of capacitors are needed to raise it to unity?",
            f"{P} kW का लोड {pf} पश्चगामी शक्ति गुणांक पर चलता है। इसे इकाई तक लाने हेतु कितने kVAR संधारित्र चाहिए?",
            round(q, 1), " kVAR", "Qc = P tan φ.", "Qc = P tan φ।", step=10)

    facts(bank, rng, "es_more", "More electronics and installation facts", "इलेक्ट्रॉनिक्स एवं संस्थापन के और तथ्य", [
        ("The depletion region of a p-n junction diode widens under:", "p-n संधि डायोड का क्षय क्षेत्र किसमें चौड़ा होता है?", ("reverse bias", "उत्क्रम बायस"), [("forward bias", "अग्र बायस"), ("zero current only", "केवल शून्य धारा"), ("high temperature only", "केवल उच्च ताप")], "Reverse bias pulls carriers away.", "उत्क्रम बायस वाहकों को दूर खींचता है।"),
        ("A LED emits light when it is:", "LED प्रकाश तब उत्सर्जित करता है जब वह:", ("forward biased", "अग्र बायस हो"), [("reverse biased", "उत्क्रम बायस हो"), ("unbiased", "बायस रहित हो"), ("open-circuited", "खुले परिपथ में हो")], "Electron–hole recombination.", "इलेक्ट्रॉन-होल पुनर्संयोजन।"),
        ("Which semiconductor device is used as a voltage-controlled capacitor?", "वोल्टता-नियंत्रित संधारित्र के रूप में कौन-सी अर्धचालक युक्ति प्रयुक्त होती है?", ("Varactor diode", "वैरैक्टर डायोड"), [("Zener diode", "ज़ेनर डायोड"), ("Tunnel diode", "सुरंग डायोड"), ("Schottky diode", "शॉटकी डायोड")], "Capacitance varies with reverse bias.", "धारिता उत्क्रम बायस से बदलती है।"),
        ("The thermal runaway problem is most associated with:", "तापीय पलायन की समस्या मुख्यतः किससे जुड़ी है?", ("bipolar junction transistors", "द्विध्रुवी संधि ट्रांजिस्टर"), [("resistors", "प्रतिरोधक"), ("capacitors", "संधारित्र"), ("transformers", "ट्रांसफार्मर")], "Collector current rise heats the junction.", "संग्राहक धारा बढ़ने से संधि गर्म होती है।"),
        ("A capacitor filter in a rectifier is used to:", "दिष्टकारी में संधारित्र फ़िल्टर किसलिए होता है?", ("reduce the ripple in the DC output", "DC निर्गत में तरंगिकाएँ (रिपल) घटाने हेतु"), [("increase the ripple", "रिपल बढ़ाने हेतु"), ("reduce the frequency", "आवृत्ति घटाने हेतु"), ("change AC to DC", "AC को DC में बदलने हेतु")], "Smooths the pulsating DC.", "स्पंदित DC को सुचारू करता है।"),
        ("The electrical wire used for domestic wiring is mostly made of copper or:", "घरेलू वायरिंग का तार अधिकांशतः ताँबे या इससे बनता है:", ("aluminium", "ऐल्युमिनियम"), [("iron", "लोहा"), ("lead", "सीसा"), ("tin", "टिन")], "Both are good conductors.", "दोनों अच्छे चालक हैं।"),
        ("An MCB (miniature circuit breaker) protects against:", "MCB (लघु परिपथ वियोजक) किससे सुरक्षा देता है?", ("overload and short circuit", "अतिभार एवं लघु परिपथ"), [("low voltage only", "केवल निम्न वोल्टता"), ("lightning only", "केवल तड़ित"), ("earth leakage only", "केवल भू-क्षरण")], "Thermal and magnetic trips.", "तापीय एवं चुंबकीय ट्रिप।"),
        ("The earth wire in a three-pin plug is connected to:", "तीन-पिन प्लग में भू तार जुड़ा होता है:", ("the metal body of the appliance", "उपकरण की धात्विक बॉडी से"), [("the neutral terminal inside the appliance", "उपकरण के भीतर उदासीन टर्मिनल से"), ("the heating element", "तापक तत्व से"), ("the switch only", "केवल स्विच से")], "Longest pin – earth.", "सबसे लंबी पिन – भू।"),
        ("The unit of luminous flux is:", "ज्योति-फ्लक्स का मात्रक है:", ("lumen", "लुमेन"), [("lux", "लक्स"), ("candela", "कैंडेला"), ("watt", "वाट")], "Lux = lumen per m².", "लक्स = लुमेन प्रति m²।"),
        ("The unit of illuminance is:", "प्रदीप्ति का मात्रक है:", ("lux", "लक्स"), [("lumen", "लुमेन"), ("candela", "कैंडेला"), ("steradian", "स्टेरेडियन")], "1 lux = 1 lm/m².", "1 लक्स = 1 lm/m²।"),
    ])

    # ---- Second round: more computed practice --------------------------------------
    for n in (5, 9, 12, 15, 20, 25, 33, 50, 64, 100, 127, 200):
        right = bin(n)[2:]
        wrongs = [bin(n + d)[2:] for d in (1, -1, 2, -2, 3) if n + d > 0 and bin(n + d)[2:] != right][:4]
        bank.add(rng, f"What is the binary equivalent of decimal {n}?", f"दशमलव {n} का द्विआधारी रूप क्या है?", right, wrongs, f"{n} = {right} in binary.", f"{n} = द्विआधारी में {right}।")
    for a, b in [("101", "011"), ("110", "011"), ("1010", "0101"), ("1111", "0001"), ("1001", "0110"), ("111", "111"), ("1100", "0011"), ("1011", "0101")]:
        right = bin(int(a, 2) + int(b, 2))[2:]
        wrongs = [bin(int(a, 2) + int(b, 2) + d)[2:] for d in (1, -1, 2, -2) if int(a, 2) + int(b, 2) + d > 0][:4]
        bank.add(rng, f"What is the sum of the binary numbers {a} and {b}?", f"द्विआधारी संख्याओं {a} एवं {b} का योग क्या है?", right, wrongs, f"{a} + {b} = {right}.", f"{a} + {b} = {right}।")
    for x in (5, 12, 20, 37, 64, 100, 7, 85):
        right = format((256 - x) % 256, "08b")
        wrongs = [format((255 - x) % 256, "08b"), format(x, "08b"), format((256 - x + 2) % 256, "08b"), format((256 - x - 2) % 256, "08b")]
        bank.add(rng, f"What is the 8-bit two's complement representation of −{x}?", f"−{x} का 8-बिट 2 का पूरक निरूपण क्या है?", right, wrongs, "Invert the bits of the number and add 1.", "बिट उलटकर 1 जोड़ें।")
    for Vin, Rf, R1 in [(0.5, 10, 1), (1, 20, 2), (0.2, 50, 5), (0.1, 100, 10), (2, 10, 5), (0.3, 30, 3), (1, 50, 10), (0.25, 40, 10), (0.4, 15, 5), (1.5, 6, 3), (0.05, 100, 1), (0.6, 12, 4)]:
        num(bank, rng, f"An inverting amplifier has Rf = {Rf} kΩ, R₁ = {R1} kΩ and input {Vin} V. What is the output voltage?", f"प्रतिलोम प्रवर्धक में Rf = {Rf} kΩ, R₁ = {R1} kΩ एवं निवेश {Vin} V है। निर्गत वोल्टता क्या है?",
            round(-Rf / R1 * Vin, 3), " V", "Vo = −(Rf/R₁)Vin.", "Vo = −(Rf/R₁)Vin।", step=0.5, positive=False)
        num(bank, rng, f"A non-inverting amplifier has Rf = {Rf} kΩ, R₁ = {R1} kΩ and input {Vin} V. What is the output voltage?", f"अप्रतिलोम प्रवर्धक में Rf = {Rf} kΩ, R₁ = {R1} kΩ एवं निवेश {Vin} V है। निर्गत वोल्टता क्या है?",
            round((1 + Rf / R1) * Vin, 3), " V", "Vo = (1 + Rf/R₁)Vin.", "Vo = (1 + Rf/R₁)Vin।", step=0.5)
    for V1, V2, Rf, R1, R2 in [(1, 2, 10, 10, 10), (0.5, 1, 20, 10, 10), (1, 1, 10, 5, 10), (2, 3, 12, 6, 12), (1, 0.5, 10, 10, 5), (0.2, 0.4, 20, 10, 20)]:
        num(bank, rng, f"A summing amplifier has Rf = {Rf} kΩ, R₁ = {R1} kΩ, R₂ = {R2} kΩ, V₁ = {V1} V and V₂ = {V2} V. What is the output?", f"योजक प्रवर्धक में Rf = {Rf} kΩ, R₁ = {R1} kΩ, R₂ = {R2} kΩ, V₁ = {V1} V एवं V₂ = {V2} V है। निर्गत क्या है?",
            round(-(Rf / R1 * V1 + Rf / R2 * V2), 3), " V", "Vo = −(Rf/R₁·V₁ + Rf/R₂·V₂).", "Vo = −(Rf/R₁·V₁ + Rf/R₂·V₂)।", step=0.5, positive=False)
    for I_ma, f, C in [(10, 100, 1000), (20, 100, 2000), (50, 100, 2200), (10, 50, 470), (100, 100, 4700), (5, 100, 100), (15, 120, 1000), (30, 100, 3300)]:
        num(bank, rng, f"A capacitor filter of {C} µF supplies {I_ma} mA to a full-wave rectifier output at {f} Hz ripple. What is the peak-to-peak ripple (Vr = I/(fC))?", f"{C} µF संधारित्र फ़िल्टर पूर्ण-तरंग दिष्टकारी को {I_ma} mA देता है, रिपल आवृत्ति {f} Hz है। शिखर-से-शिखर रिपल क्या है (Vr = I/(fC))?",
            round(I_ma * 1e-3 / (f * C * 1e-6), 3), " V", "Vr = I/(fC).", "Vr = I/(fC)।", step=0.2)
    for Vs, Vz, I_ma in [(12, 5.1, 20), (15, 5.6, 25), (24, 12, 30), (20, 6.8, 20), (12, 6.2, 10), (18, 9.1, 15), (9, 4.7, 10), (30, 15, 50), (12, 3.3, 20), (24, 5.1, 40), (15, 9.1, 12), (20, 12, 16)]:
        num(bank, rng, f"A {Vz} V Zener is fed from a {Vs} V supply and must pass {I_ma} mA through the series resistor. What resistor value is needed?", f"{Vs} V आपूर्ति से {Vz} V ज़ेनर जुड़ा है और श्रेणी प्रतिरोधक से {I_ma} mA बहनी चाहिए। प्रतिरोधक का मान क्या है?",
            round((Vs - Vz) / (I_ma / 1000), 1), " Ω", "R = (Vs − Vz)/I.", "R = (Vs − Vz)/I।", step=50)
    for beta, Ib in [(50, 20), (100, 10), (100, 40), (150, 20), (200, 10), (80, 25), (120, 30), (60, 50), (250, 8), (90, 20), (300, 5), (40, 100)]:
        num(bank, rng, f"A transistor has β = {beta} and base current {Ib} µA. What is the collector current?", f"ट्रांजिस्टर का β = {beta} एवं आधार धारा {Ib} µA है। संग्राहक धारा क्या है?",
            round(beta * Ib / 1000, 3), " mA", "Ic = β × Ib.", "Ic = β × Ib।", step=0.5)
    for beta in (19, 49, 99, 149, 199, 249):
        num(bank, rng, f"A transistor has β = {beta}. What is its α?", f"एक ट्रांजिस्टर का β = {beta} है। उसका α क्या है?",
            round(beta / (1 + beta), 3), "", "α = β/(1 + β).", "α = β/(1 + β)।", step=0.05)
    for Vcc, Rb in [(12, 470), (12, 240), (9, 300), (15, 700), (10, 330), (12, 1000), (6, 200), (20, 940), (12, 560), (9, 180)]:
        num(bank, rng, f"In fixed bias, Vcc = {Vcc} V, Rb = {Rb} kΩ and Vbe = 0.7 V. What is the base current?", f"स्थिर बायस में Vcc = {Vcc} V, Rb = {Rb} kΩ एवं Vbe = 0.7 V है। आधार धारा क्या है?",
            round((Vcc - 0.7) / Rb * 1000, 2), " µA", "Ib = (Vcc − Vbe)/Rb.", "Ib = (Vcc − Vbe)/Rb।", step=3)
    for n, vref in [(8, 5), (10, 5), (12, 5), (8, 10), (10, 3.3), (12, 3.3), (16, 5), (8, 2.56), (10, 10), (12, 10)]:
        num(bank, rng, f"An {n}-bit ADC has a reference voltage of {vref} V. What is its step size (resolution)?", f"{n}-बिट ADC का संदर्भ वोल्टता {vref} V है। उसका पग आकार (विभेदन) क्या है?",
            round(vref / 2 ** n * 1000, 3), " mV", "Step = Vref / 2ⁿ.", "पग = Vref / 2ⁿ।", step=2)
    for f, N in [(1000, 2), (1000, 4), (1000, 8), (1000, 10), (2400, 16), (6000, 12), (500, 5), (1200, 6)]:
        num(bank, rng, f"A mod-{N} counter is clocked at {f} Hz. What is the frequency of its final output?", f"एक मॉड-{N} गणक {f} Hz क्लॉक पर चलता है। उसके अंतिम निर्गत की आवृत्ति क्या है?",
            round(f / N, 2), " Hz", "fout = fclock / N.", "fout = fclock / N।", step=20)
    for R1, R2, C in [(1, 10, 0.1), (10, 10, 1), (1, 1, 10), (4.7, 47, 0.01), (10, 100, 0.1), (2, 20, 1), (1, 47, 0.1), (22, 22, 0.1)]:
        num(bank, rng, f"A 555 astable timer has R₁ = {R1} kΩ, R₂ = {R2} kΩ and C = {C} µF. What is the output frequency (f = 1.44/((R₁ + 2R₂)C))?", f"555 अस्थिर टाइमर में R₁ = {R1} kΩ, R₂ = {R2} kΩ एवं C = {C} µF है। निर्गत आवृत्ति क्या है (f = 1.44/((R₁ + 2R₂)C))?",
            round(1.44 / ((R1 + 2 * R2) * 1e3 * C * 1e-6), 1), " Hz", "f = 1.44/((R₁ + 2R₂)C).", "f = 1.44/((R₁ + 2R₂)C)।", step=20)
    for Kp in (1, 4, 9, 19, 49, 99, 0.5, 2):
        num(bank, rng, f"A unity-feedback Type-0 system has position constant Kp = {Kp}. What is its steady-state error to a unit step (in %)?", f"इकाई पुनर्भरण वाले प्रकार-0 तंत्र का स्थिति स्थिरांक Kp = {Kp} है। इकाई सोपान पर स्थिर-अवस्था त्रुटि (% में) क्या है?",
            round(100 / (1 + Kp), 2), "%", "ess = 1/(1 + Kp).", "ess = 1/(1 + Kp)।", step=5)
    for G in (2, 10, 20, 100, 1000, 5, 50, 10000):
        num(bank, rng, f"A voltage gain of {G} is equal to how many decibels?", f"{G} का वोल्टता लाभ कितने डेसिबल के बराबर है?",
            round(20 * math.log10(G), 1), " dB", "dB = 20 log₁₀(gain).", "dB = 20 log₁₀(लाभ)।", step=6)
    for Vm, a in [(100, 0), (100, 60), (230, 0), (230, 60), (325, 30), (325, 90), (200, 45), (400, 60), (150, 30), (500, 90), (250, 0), (310, 120)]:
        num(bank, rng, f"A single-phase half-controlled bridge has Vm = {Vm} V and firing angle {a}°. What is the average output (Vdc = (Vm/π)(1 + cos α))?", f"एकल कला अर्ध-नियंत्रित सेतु में Vm = {Vm} V एवं फायरिंग कोण {a}° है। औसत निर्गत क्या है (Vdc = (Vm/π)(1 + cos α))?",
            round(Vm / math.pi * (1 + math.cos(math.radians(a))), 2), " V", "Vdc = (Vm/π)(1 + cos α).", "Vdc = (Vm/π)(1 + cos α)।", step=10)
    for ton, toff in [(2, 6), (3, 7), (5, 5), (1, 3), (4, 12), (6, 2), (2, 8), (7, 3)]:
        num(bank, rng, f"A chopper is ON for {ton} ms and OFF for {toff} ms. What is its duty ratio?", f"एक चॉपर {ton} ms ON एवं {toff} ms OFF रहता है। उसका कर्तव्य अनुपात क्या है?",
            round(ton / (ton + toff), 3), "", "D = ton/(ton + toff).", "D = ton/(ton + toff)।", step=0.1)
    for E, A, uf in [(300, 20, 0.5), (500, 30, 0.6), (150, 25, 0.5), (200, 40, 0.5), (400, 12, 0.6), (300, 50, 0.4), (100, 60, 0.5), (500, 16, 0.5)]:
        num(bank, rng, f"A room of {A} m² needs {E} lux. With a utilisation factor of {uf} and maintenance factor 0.8, how many lumens must the lamps supply?", f"{A} m² कमरे में {E} लक्स चाहिए। उपयोग गुणांक {uf} एवं रखरखाव गुणांक 0.8 के साथ लैंपों को कितने लुमेन देने होंगे?",
            round(E * A / (uf * 0.8)), " lm", "Flux = E·A / (UF × MF).", "फ्लक्स = E·A / (UF × MF)।", step=2000)
    for lm, w in [(800, 10), (1500, 20), (3000, 40), (600, 60), (1200, 15), (900, 9), (2500, 25), (450, 5)]:
        num(bank, rng, f"A lamp gives {lm} lumens from {w} W. What is its luminous efficacy?", f"एक लैंप {w} W से {lm} लुमेन देता है। उसकी ज्योति दक्षता क्या है?",
            round(lm / w, 1), " lm/W", "Efficacy = lumens / watts.", "दक्षता = लुमेन / वाट।", step=10)
    for V, Ah in [(12, 100), (12, 150), (24, 100), (48, 200), (12, 200), (6, 225), (12, 75), (24, 150)]:
        num(bank, rng, f"A {V} V, {Ah} Ah battery stores how much energy?", f"{V} V, {Ah} Ah की बैटरी कितनी ऊर्जा संचित करती है?",
            round(V * Ah / 1000, 2), " kWh", "Energy = V × Ah / 1000.", "ऊर्जा = V × Ah / 1000।", step=0.5)
    for V, Ah, load in [(12, 100, 200), (12, 150, 300), (24, 100, 400), (12, 200, 250), (48, 100, 600), (12, 100, 100), (24, 200, 500), (12, 75, 150)]:
        num(bank, rng, f"An inverter supplies a {load} W load from a {V} V, {Ah} Ah battery at 80% efficiency. About how many hours will it run?", f"इन्वर्टर {V} V, {Ah} Ah बैटरी से {load} W लोड 80% दक्षता पर चलाता है। लगभग कितने घंटे चलेगा?",
            round(V * Ah * 0.8 / load, 1), " hours", "Time = V × Ah × η / load.", "समय = V × Ah × η / लोड।", step=1, unit_hi=" घंटे")
    for P, pf1, pf2 in [(100, 0.6, 0.9), (100, 0.7, 0.95), (200, 0.8, 0.95), (50, 0.6, 0.95), (150, 0.75, 0.9), (80, 0.7, 0.9), (300, 0.8, 1.0), (120, 0.65, 0.95)]:
        q = P * (math.tan(math.acos(pf1)) - math.tan(math.acos(pf2)))
        num(bank, rng, f"A {P} kW load is to be corrected from power factor {pf1} to {pf2}. What capacitor rating is needed?", f"{P} kW लोड का शक्ति गुणांक {pf1} से {pf2} करना है। कितनी धारिता रेटिंग चाहिए?",
            round(q, 1), " kVAR", "Qc = P(tan φ₁ − tan φ₂).", "Qc = P(tan φ₁ − tan φ₂)।", step=10)
    for kw, h in [(1, 4), (2, 5), (3, 5), (5, 5), (1, 5.5), (10, 4.5), (0.5, 5), (4, 6)]:
        num(bank, rng, f"A {kw} kW solar array receives {h} peak sun hours a day. About how many kWh does it generate (system efficiency 80%)?", f"{kw} kW सौर ऐरे को प्रतिदिन {h} पीक सन आवर मिलते हैं। लगभग कितनी kWh उत्पादित होगी (प्रणाली दक्षता 80%)?",
            round(kw * h * 0.8, 2), " kWh", "Energy = kW × sun hours × efficiency.", "ऊर्जा = kW × सूर्य घंटे × दक्षता।", step=1)
    return bank
