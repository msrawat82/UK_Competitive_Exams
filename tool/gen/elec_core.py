"""Electrical engineering, core paper: circuits, network theorems, transformers,
rotating machines, measurements, generation, transmission and distribution.
Formulas are standard textbook results; numeric answers are computed."""
import math

from .common import Bank, new_rng
from .eng import F, facts, group, num

S = "elec_core"


def build():
    rng = new_rng(S)
    bank = Bank(S, "eleg")

    group(bank, rng, "ec_circuits", "Circuit laws and formulas", "परिपथ नियम एवं सूत्र", [
        F("electric power in terms of V and R", "V एवं R के पदों में विद्युत शक्ति", "P = V²/R"),
        F("resistance of a conductor of length L, area A and resistivity ρ", "L लंबाई, A क्षेत्रफल एवं ρ प्रतिरोधकता वाले चालक का प्रतिरोध", "ρL/A"),
        F("equivalent resistance of two resistors R₁ and R₂ in parallel", "दो प्रतिरोधों R₁ एवं R₂ के समांतर क्रम का तुल्य प्रतिरोध", "R₁R₂/(R₁ + R₂)"),
        F("energy stored in a capacitor", "संधारित्र में संचित ऊर्जा", "½CV²"),
        F("energy stored in an inductor", "प्रेरक में संचित ऊर्जा", "½LI²"),
        F("time constant of a series RL circuit", "श्रेणी RL परिपथ का समय-स्थिरांक", "L/R"),
        F("time constant of a series RC circuit", "श्रेणी RC परिपथ का समय-स्थिरांक", "RC"),
        F("capacitance of a parallel-plate capacitor", "समांतर पट्टिका संधारित्र की धारिता", "ε₀εᵣA/d"),
        F("inductive reactance", "प्रेरकीय प्रतिघात", "XL = 2πfL"),
        F("capacitive reactance", "धारितीय प्रतिघात", "XC = 1/(2πfC)"),
        F("resonant frequency of a series RLC circuit", "श्रेणी RLC परिपथ की अनुनादी आवृत्ति", "1/(2π√(LC))"),
        F("power factor of a series R–X circuit", "श्रेणी R–X परिपथ का शक्ति गुणांक", "R/Z"),
        F("maximum power delivered to a load by a source of EMF V and internal resistance R", "EMF V एवं आंतरिक प्रतिरोध R वाले स्रोत द्वारा लोड को दी जाने वाली अधिकतम शक्ति", "V²/(4R)"),
        F("three-phase power in terms of line voltage and line current", "रेखा वोल्टता एवं रेखा धारा के पदों में त्रिकला शक्ति", "√3 VL IL cos φ"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "ec_circuit_facts", "Circuit theory: key facts", "परिपथ सिद्धांत: मुख्य तथ्य", [
        ("Kirchhoff's current law is based on conservation of:", "किरखोफ़ का धारा नियम किसके संरक्षण पर आधारित है?", ("charge", "आवेश"), [("energy", "ऊर्जा"), ("momentum", "संवेग"), ("mass", "द्रव्यमान")], "KCL – conservation of charge.", "KCL – आवेश संरक्षण।"),
        ("Kirchhoff's voltage law is based on conservation of:", "किरखोफ़ का वोल्टता नियम किसके संरक्षण पर आधारित है?", ("energy", "ऊर्जा"), [("charge", "आवेश"), ("momentum", "संवेग"), ("power factor", "शक्ति गुणांक")], "KVL – conservation of energy.", "KVL – ऊर्जा संरक्षण।"),
        ("The superposition theorem is applicable to circuits that are:", "अध्यारोपण प्रमेय किन परिपथों पर लागू होती है?", ("linear and bilateral", "रैखिक एवं द्विदिशीय"), [("non-linear only", "केवल अरैखिक"), ("unilateral only", "केवल एकदिशीय"), ("DC circuits with diodes only", "केवल डायोड वाले DC परिपथ")], "Superposition needs linear circuits.", "अध्यारोपण के लिए रैखिक परिपथ चाहिए।"),
        ("Maximum power is transferred to a load when the load resistance equals:", "लोड को अधिकतम शक्ति तब मिलती है जब लोड प्रतिरोध बराबर हो:", ("the Thevenin resistance of the source", "स्रोत के थेवेनिन प्रतिरोध के"), [("zero", "शून्य के"), ("twice the source resistance", "स्रोत प्रतिरोध के दोगुने के"), ("infinity", "अनंत के")], "Maximum power transfer – RL = RTh.", "अधिकतम शक्ति स्थानांतरण – RL = RTh।"),
        ("The RMS value of a sinusoidal voltage of peak value Vm is:", "शिखर मान Vm वाली ज्या तरंग वोल्टता का वर्ग माध्य मूल मान है:", "Vm/√2", ["Vm/2", "2Vm/π", "Vm × √2"], "Vrms = Vm/√2 = 0.707 Vm.", "Vrms = Vm/√2 = 0.707 Vm।"),
        ("The form factor of a sinusoidal wave is about:", "ज्या तरंग का रूप गुणांक लगभग कितना है?", "1.11", ["1.414", "0.707", "0.637"], "Form factor = Vrms/Vavg = 1.11.", "रूप गुणांक = Vrms/Vavg = 1.11।"),
        ("In a series RLC circuit at resonance, the impedance is:", "श्रेणी RLC परिपथ में अनुनाद पर प्रतिबाधा होती है:", ("minimum (equal to R)", "न्यूनतम (R के बराबर)"), [("maximum", "अधिकतम"), ("infinite", "अनंत"), ("equal to XL", "XL के बराबर")], "At resonance XL = XC, so Z = R.", "अनुनाद पर XL = XC, अतः Z = R।"),
        ("In a star connection, the line voltage is:", "स्टार संयोजन में रेखा वोल्टता होती है:", ("√3 times the phase voltage", "फेज वोल्टता की √3 गुना"), [("equal to the phase voltage", "फेज वोल्टता के बराबर"), ("1/√3 times the phase voltage", "फेज वोल्टता की 1/√3 गुना"), ("three times the phase voltage", "फेज वोल्टता की तीन गुना")], "Star: VL = √3 Vph, IL = Iph.", "स्टार: VL = √3 Vph, IL = Iph।"),
        ("In a delta connection, the line current is:", "डेल्टा संयोजन में रेखा धारा होती है:", ("√3 times the phase current", "फेज धारा की √3 गुना"), [("equal to the phase current", "फेज धारा के बराबर"), ("1/√3 times the phase current", "फेज धारा की 1/√3 गुना"), ("three times the phase current", "फेज धारा की तीन गुना")], "Delta: IL = √3 Iph, VL = Vph.", "डेल्टा: IL = √3 Iph, VL = Vph।"),
        ("One unit of electrical energy (1 kWh) equals:", "विद्युत ऊर्जा की एक इकाई (1 kWh) बराबर है:", "3.6 × 10⁶ J", ["3.6 × 10³ J", "3.6 × 10⁹ J", "1 × 10⁶ J"], "1 kWh = 1000 W × 3600 s = 3.6 MJ.", "1 kWh = 1000 W × 3600 s = 3.6 MJ।"),
        ("Which theorem replaces a network by a voltage source in series with a resistance?", "कौन-सी प्रमेय नेटवर्क को श्रेणी प्रतिरोध वाले वोल्टता स्रोत से बदलती है?", ("Thevenin's theorem", "थेवेनिन प्रमेय"), [("Norton's theorem", "नॉर्टन प्रमेय"), ("Millman's theorem", "मिलमैन प्रमेय"), ("Reciprocity theorem", "व्युत्क्रम प्रमेय")], "Thevenin – voltage source + series resistance; Norton – current source + parallel resistance.", "थेवेनिन – वोल्टता स्रोत + श्रेणी प्रतिरोध; नॉर्टन – धारा स्रोत + समांतर प्रतिरोध।"),
    ])

    group(bank, rng, "ec_machine_f", "Transformers and machines: formulas", "ट्रांसफार्मर एवं मशीनें: सूत्र", [
        F("EMF equation of a transformer (RMS value per winding)", "ट्रांसफार्मर का EMF समीकरण (प्रति वाइंडिंग वर्ग माध्य मूल मान)", "E = 4.44 f N Φm"),
        F("voltage and current ratios of an ideal transformer", "आदर्श ट्रांसफार्मर के वोल्टता एवं धारा अनुपात", "V₁/V₂ = N₁/N₂ = I₂/I₁"),
        F("EMF generated in a DC machine (P poles, Z conductors, A parallel paths, N rpm)", "DC मशीन में उत्पन्न EMF (P ध्रुव, Z चालक, A समांतर पथ, N rpm)", "E = PΦZN/(60A)"),
        F("back EMF of a DC motor", "DC मोटर का प्रति-EMF", "Eb = V − IaRa"),
        F("synchronous speed of an AC machine (P poles, frequency f)", "AC मशीन की तुल्यकालिक चाल (P ध्रुव, आवृत्ति f)", "Ns = 120f/P"),
        F("slip of an induction motor", "प्रेरण मोटर की सर्पण (स्लिप)", "s = (Ns − N)/Ns"),
        F("rotor frequency of an induction motor", "प्रेरण मोटर की रोटर आवृत्ति", "s × f"),
        F("rotor copper loss of an induction motor in terms of air-gap power", "वायु-अंतराल शक्ति के पदों में प्रेरण मोटर की रोटर ताम्र हानि", "s × air-gap power"),
        F("slip at maximum torque of an induction motor", "प्रेरण मोटर में अधिकतम बल-आघूर्ण पर स्लिप", "R₂/X₂"),
    ], "Which expression gives the {a}?", "{ah} का सूत्र कौन-सा है?")

    facts(bank, rng, "ec_machine_facts", "Transformers and machines: facts", "ट्रांसफार्मर एवं मशीनें: तथ्य", [
        ("A transformer has maximum efficiency when:", "ट्रांसफार्मर की दक्षता अधिकतम तब होती है जब:", ("copper loss equals iron loss", "ताम्र हानि = लौह हानि"), [("copper loss is zero", "ताम्र हानि शून्य हो"), ("iron loss is zero", "लौह हानि शून्य हो"), ("load is zero", "लोड शून्य हो")], "η max when Cu loss = iron loss.", "η अधिकतम जब ताम्र हानि = लौह हानि।"),
        ("Which test on a transformer gives the iron (core) loss?", "ट्रांसफार्मर का कौन-सा परीक्षण लौह (क्रोड) हानि देता है?", ("Open-circuit test", "खुला-परिपथ परीक्षण"), [("Short-circuit test", "लघु-परिपथ परीक्षण"), ("Insulation test", "विसंवाहन परीक्षण"), ("Polarity test", "ध्रुवता परीक्षण")], "OC test – iron loss; SC test – copper loss.", "OC परीक्षण – लौह हानि; SC परीक्षण – ताम्र हानि।"),
        ("A transformer is rated in kVA because its losses depend on:", "ट्रांसफार्मर kVA में रेट किया जाता है क्योंकि उसकी हानियाँ निर्भर करती हैं:", ("voltage and current, not on power factor", "वोल्टता व धारा पर, शक्ति गुणांक पर नहीं"), [("power factor only", "केवल शक्ति गुणांक पर"), ("frequency only", "केवल आवृत्ति पर"), ("load phase angle only", "केवल लोड कोण पर")], "Copper loss ∝ I², iron loss ∝ V.", "ताम्र हानि ∝ I², लौह हानि ∝ V।"),
        ("The core of a transformer is laminated to reduce:", "ट्रांसफार्मर का क्रोड पटलित (लैमिनेटेड) किसे घटाने हेतु होता है?", ("eddy current loss", "भँवर धारा हानि"), [("copper loss", "ताम्र हानि"), ("hysteresis loss only", "केवल शैथिल्य हानि"), ("leakage reactance", "क्षरण प्रतिघात")], "Laminations cut eddy current loss.", "पटलन भँवर धारा हानि घटाता है।"),
        ("Which DC motor has the highest starting torque?", "किस DC मोटर का प्रारंभिक बल-आघूर्ण सर्वाधिक होता है?", ("Series motor", "श्रेणी मोटर"), [("Shunt motor", "शंट मोटर"), ("Compound motor with weak series field", "दुर्बल श्रेणी क्षेत्र वाली संयुक्त मोटर"), ("Separately excited motor", "पृथक उत्तेजित मोटर")], "Series motor torque ∝ Ia².", "श्रेणी मोटर का बल-आघूर्ण ∝ Ia²।"),
        ("Which DC motor runs at almost constant speed from no-load to full load?", "किस DC मोटर की चाल शून्य से पूर्ण लोड तक लगभग स्थिर रहती है?", ("Shunt motor", "शंट मोटर"), [("Series motor", "श्रेणी मोटर"), ("Cumulative compound motor", "संचयी संयुक्त मोटर"), ("Universal motor", "यूनिवर्सल मोटर")], "Shunt motor – nearly constant speed.", "शंट मोटर – लगभग स्थिर चाल।"),
        ("A DC series motor should never be started at no load because:", "DC श्रेणी मोटर को बिना लोड कभी चालू नहीं करना चाहिए क्योंकि:", ("its speed can become dangerously high", "उसकी चाल खतरनाक रूप से बढ़ सकती है"), [("it will not start", "वह चालू नहीं होगी"), ("its torque is zero", "उसका बल-आघूर्ण शून्य है"), ("its field gets reversed", "उसका क्षेत्र उलट जाता है")], "Flux falls with load, so speed runs away.", "लोड घटने पर फ्लक्स घटता है, चाल बेकाबू।"),
        ("Why is a starter needed for a DC motor?", "DC मोटर के लिए स्टार्टर क्यों आवश्यक है?", ("to limit the high starting current", "उच्च प्रारंभिक धारा सीमित करने हेतु"), [("to increase the final speed", "अंतिम चाल बढ़ाने हेतु"), ("to reverse the rotation", "घूर्णन उलटने हेतु"), ("to improve the power factor", "शक्ति गुणांक सुधारने हेतु")], "At start Eb = 0, so current is very high.", "प्रारंभ में Eb = 0, अतः धारा बहुत अधिक।"),
        ("The speed of a DC shunt motor above its rated speed is controlled by:", "DC शंट मोटर की चाल रेटेड चाल से ऊपर किससे नियंत्रित होती है?", ("field flux control", "क्षेत्र फ्लक्स नियंत्रण"), [("armature voltage control", "आर्मेचर वोल्टता नियंत्रण"), ("changing the supply frequency", "आपूर्ति आवृत्ति बदलकर"), ("changing the number of poles", "ध्रुव संख्या बदलकर")], "Weakening the field raises speed above rated.", "क्षेत्र क्षीण करने से चाल रेटेड से अधिक।"),
        ("A single-phase induction motor is not self-starting because:", "एकल कला प्रेरण मोटर स्वतः चालू नहीं होती क्योंकि:", ("it produces a pulsating (not rotating) field at start", "प्रारंभ में स्पंदित (घूर्णी नहीं) क्षेत्र बनता है"), [("it has no rotor", "उसमें रोटर नहीं होता"), ("its slip is zero", "उसका स्लिप शून्य होता है"), ("its supply is DC", "उसकी आपूर्ति DC होती है")], "Needs an auxiliary winding (split-phase / capacitor).", "सहायक वाइंडिंग (स्प्लिट-फेज़/कैपेसिटर) चाहिए।"),
        ("Which starter reduces the starting current of a three-phase induction motor to one-third?", "कौन-सा स्टार्टर त्रिकला प्रेरण मोटर की प्रारंभिक धारा एक-तिहाई कर देता है?", ("Star–delta starter", "स्टार-डेल्टा स्टार्टर"), [("Direct-on-line starter", "सीधा-ऑन-लाइन स्टार्टर"), ("Rotor resistance starter", "रोटर प्रतिरोध स्टार्टर"), ("Series choke", "श्रेणी चोक")], "Star start gives 1/3 of delta line current.", "स्टार प्रारंभ पर डेल्टा की रेखा धारा का 1/3।"),
        ("A synchronous motor is:", "तुल्यकालिक मोटर:", ("not self-starting", "स्वतः चालू नहीं होती"), [("self-starting", "स्वतः चालू होती है"), ("always a DC machine", "सदैव DC मशीन है"), ("a variable-speed machine", "परिवर्ती चाल की मशीन है")], "It needs an auxiliary means to start.", "इसे चालू करने हेतु सहायक साधन चाहिए।"),
        ("A synchronous motor run over-excited at no load to improve the power factor is called a:", "शक्ति गुणांक सुधारने हेतु बिना लोड अति-उत्तेजित चलाई गई तुल्यकालिक मोटर कहलाती है:", ("synchronous condenser", "तुल्यकालिक संधारित्र (सिंक्रोनस कंडेंसर)"), [("synchronous generator", "तुल्यकालिक जनित्र"), ("induction generator", "प्रेरण जनित्र"), ("reluctance motor", "रिलक्टेंस मोटर")], "Over-excited synchronous motor draws leading current.", "अति-उत्तेजित मोटर अग्र धारा लेती है।"),
        ("Which method of finding the voltage regulation of an alternator gives a pessimistic (higher) value?", "अल्टरनेटर के वोल्टता नियमन की कौन-सी विधि अधिक (निराशावादी) मान देती है?", ("EMF (synchronous impedance) method", "EMF (तुल्यकालिक प्रतिबाधा) विधि"), [("MMF method", "MMF विधि"), ("Potier (ZPF) method", "पोटिए (ZPF) विधि"), ("Direct loading only", "केवल प्रत्यक्ष लोडिंग")], "EMF method is pessimistic; MMF optimistic.", "EMF विधि निराशावादी; MMF आशावादी।"),
        ("The slip of an induction motor at the instant of starting is:", "प्रारंभ के क्षण पर प्रेरण मोटर का स्लिप होता है:", "1", ["0", "0.5", "0.05"], "At standstill N = 0, so s = 1.", "स्थिर अवस्था में N = 0, अतः s = 1।"),
    ])

    facts(bank, rng, "ec_measure", "Electrical measurements", "विद्युत मापन", [
        ("Which instrument can measure only DC and has a uniform scale?", "कौन-सा यंत्र केवल DC मापता है और उसका पैमाना एकसमान होता है?", ("PMMC instrument", "PMMC यंत्र"), [("Moving iron instrument", "चल-लौह यंत्र"), ("Dynamometer instrument", "डायनेमोमीटर यंत्र"), ("Induction instrument", "प्रेरण यंत्र")], "PMMC – DC only, linear scale.", "PMMC – केवल DC, रैखिक पैमाना।"),
        ("Which instrument works on both AC and DC and has a non-uniform scale?", "कौन-सा यंत्र AC व DC दोनों पर चलता है और उसका पैमाना असमान होता है?", ("Moving iron instrument", "चल-लौह यंत्र"), [("PMMC instrument", "PMMC यंत्र"), ("Induction wattmeter", "प्रेरण वाटमीटर"), ("Rectifier-only meter", "केवल दिष्टकारी मीटर")], "MI – AC/DC, square-law scale.", "MI – AC/DC, वर्ग-नियम पैमाना।"),
        ("Which instrument is commonly used to measure insulation resistance?", "विसंवाहन प्रतिरोध मापने हेतु सामान्यतः कौन-सा यंत्र प्रयुक्त होता है?", ("Megger", "मेगर"), [("Wheatstone bridge", "व्हीटस्टोन सेतु"), ("Wattmeter", "वाटमीटर"), ("Tachometer", "टैकोमीटर")], "Megger – high resistance/insulation.", "मेगर – उच्च प्रतिरोध/विसंवाहन।"),
        ("Low resistances are measured accurately by a:", "निम्न प्रतिरोध सटीकता से किससे मापे जाते हैं?", ("Kelvin double bridge", "केल्विन द्विसेतु"), [("Schering bridge", "शेरिंग सेतु"), ("Maxwell bridge", "मैक्सवेल सेतु"), ("Wien bridge", "वीन सेतु")], "Kelvin double bridge – low resistance.", "केल्विन द्विसेतु – निम्न प्रतिरोध।"),
        ("A Schering bridge is used to measure:", "शेरिंग सेतु किसे मापने के लिए प्रयुक्त होता है?", ("capacitance and dissipation factor", "धारिता एवं क्षय गुणांक"), [("low resistance", "निम्न प्रतिरोध"), ("frequency only", "केवल आवृत्ति"), ("insulation resistance", "विसंवाहन प्रतिरोध")], "Schering – capacitance, loss angle.", "शेरिंग – धारिता, हानि कोण।"),
        ("The range of an ammeter is extended by using a:", "अमीटर की परास किससे बढ़ाई जाती है?", ("shunt resistance", "शंट प्रतिरोध"), [("series multiplier", "श्रेणी गुणक"), ("capacitor", "संधारित्र"), ("transformer only", "केवल ट्रांसफार्मर")], "Shunt for ammeter; multiplier for voltmeter.", "अमीटर हेतु शंट; वोल्टमीटर हेतु गुणक।"),
        ("The range of a voltmeter is extended by using a:", "वोल्टमीटर की परास किससे बढ़ाई जाती है?", ("series multiplier", "श्रेणी गुणक"), [("shunt resistance", "शंट प्रतिरोध"), ("parallel capacitor", "समांतर संधारित्र"), ("diode", "डायोड")], "Multiplier resistance in series.", "श्रेणी में गुणक प्रतिरोध।"),
        ("The secondary of a current transformer should never be:", "धारा ट्रांसफार्मर (CT) की द्वितीयक कभी नहीं होनी चाहिए:", ("open-circuited", "खुले परिपथ में"), [("short-circuited", "लघुपरिपथित"), ("earthed", "भू-संपर्कित"), ("connected to an ammeter", "अमीटर से जुड़ी")], "Open secondary produces dangerously high voltage.", "खुली द्वितीयक पर खतरनाक उच्च वोल्टता बनती है।"),
        ("The secondary of a potential transformer should never be:", "विभव ट्रांसफार्मर (PT) की द्वितीयक कभी नहीं होनी चाहिए:", ("short-circuited", "लघुपरिपथित"), [("open-circuited", "खुले परिपथ में"), ("connected to a voltmeter", "वोल्टमीटर से जुड़ी"), ("earthed", "भू-संपर्कित")], "Short circuit would draw a very large current.", "लघुपथ पर बहुत अधिक धारा बहेगी।"),
        ("Three-phase power is commonly measured by:", "त्रिकला शक्ति सामान्यतः किस विधि से मापी जाती है?", ("the two-wattmeter method", "द्वि-वाटमीटर विधि"), [("one ammeter only", "केवल एक अमीटर"), ("a single voltmeter", "एकल वोल्टमीटर"), ("a megger", "मेगर")], "W1 + W2 = total power.", "W1 + W2 = कुल शक्ति।"),
        ("In the two-wattmeter method, at unity power factor:", "द्वि-वाटमीटर विधि में इकाई शक्ति गुणांक पर:", ("both wattmeters read equal", "दोनों वाटमीटर समान पाठ्यांक देते हैं"), [("one reads zero", "एक का पाठ्यांक शून्य"), ("one reads negative", "एक का पाठ्यांक ऋणात्मक"), ("both read zero", "दोनों शून्य")], "W1 = W2 when φ = 0.", "φ = 0 पर W1 = W2।"),
        ("Domestic energy meters are generally of the:", "घरेलू ऊर्जा मीटर सामान्यतः किस प्रकार के होते हैं?", ("induction type (or electronic)", "प्रेरण प्रकार (या इलेक्ट्रॉनिक)"), [("PMMC type", "PMMC प्रकार"), ("hot-wire type", "तप्त-तार प्रकार"), ("electrostatic type", "स्थिरवैद्युत प्रकार")], "Single-phase induction meter; now mostly electronic.", "एकल कला प्रेरण मीटर; अब अधिकतर इलेक्ट्रॉनिक।"),
    ])

    facts(bank, rng, "ec_power", "Power systems: generation, transmission, distribution", "शक्ति प्रणाली: उत्पादन, पारेषण, वितरण", [
        ("Load factor is defined as:", "लोड गुणांक की परिभाषा है:", ("average load / maximum demand", "औसत लोड / अधिकतम मांग"), [("maximum demand / average load", "अधिकतम मांग / औसत लोड"), ("connected load / maximum demand", "संयोजित लोड / अधिकतम मांग"), ("installed capacity / peak load", "स्थापित क्षमता / शीर्ष लोड")], "Load factor ≤ 1.", "लोड गुणांक ≤ 1।"),
        ("Diversity factor is always:", "विविधता गुणांक सदैव होता है:", ("greater than or equal to 1", "1 से अधिक या बराबर"), [("less than 1", "1 से कम"), ("equal to zero", "शून्य"), ("equal to 100", "100")], "Sum of individual maxima / simultaneous maximum.", "व्यक्तिगत अधिकतम का योग / एक साथ अधिकतम।"),
        ("Skin effect in a conductor increases with:", "चालक में त्वचा प्रभाव किसके साथ बढ़ता है?", ("increase in frequency", "आवृत्ति में वृद्धि"), [("decrease in frequency", "आवृत्ति में कमी"), ("decrease in conductor diameter", "चालक व्यास में कमी"), ("decrease in current", "धारा में कमी")], "Skin effect ∝ frequency and conductor size.", "त्वचा प्रभाव ∝ आवृत्ति एवं चालक आकार।"),
        ("The Ferranti effect is the rise of receiving-end voltage over sending-end voltage in a:", "फेरांटी प्रभाव में प्रेषण सिरे से अधिक प्राप्ति-सिरा वोल्टता होती है:", ("lightly loaded or open-ended long line", "हल्के लोड वाली या खुले सिरे की लंबी लाइन में"), [("heavily loaded short line", "भारी लोड वाली छोटी लाइन में"), ("DC line", "DC लाइन में"), ("underground cable at full load", "पूर्ण लोड पर भूमिगत केबल में")], "Charging current causes voltage rise.", "आवेशन धारा के कारण वोल्टता बढ़ती है।"),
        ("Corona loss in transmission lines increases with:", "पारेषण लाइनों में कोरोना हानि बढ़ती है:", ("increase in operating voltage", "प्रचालन वोल्टता बढ़ने से"), [("increase in conductor diameter", "चालक व्यास बढ़ने से"), ("decrease in frequency", "आवृत्ति घटने से"), ("fair dry weather", "साफ़-सूखे मौसम से")], "Corona rises with voltage and rough conductors.", "कोरोना वोल्टता एवं खुरदरे चालकों से बढ़ता है।"),
        ("String efficiency of a suspension insulator string is improved by:", "सस्पेंशन इन्सुलेटर स्ट्रिंग की दक्षता किससे बढ़ती है?", ("using grading rings", "ग्रेडिंग रिंग लगाकर"), [("reducing the number of discs", "डिस्क कम करके"), ("increasing frequency", "आवृत्ति बढ़ाकर"), ("using a single big disc", "एक बड़ी डिस्क लगाकर")], "Grading rings equalise voltage across discs.", "ग्रेडिंग रिंग डिस्कों पर वोल्टता समान करती हैं।"),
        ("The most common fault in a power system is the:", "शक्ति प्रणाली में सबसे सामान्य दोष है:", ("single line-to-ground fault", "एकल रेखा-भू दोष"), [("three-phase fault", "त्रिकला दोष"), ("double line fault", "द्वि-रेखा दोष"), ("open-circuit fault", "खुला-परिपथ दोष")], "LG faults are 70–80% of all faults.", "LG दोष कुल दोषों का 70–80%।"),
        ("The most severe fault in a power system is usually the:", "शक्ति प्रणाली में सामान्यतः सबसे गंभीर दोष है:", ("symmetrical three-phase fault", "सममित त्रिकला दोष"), [("single line-to-ground fault", "एकल रेखा-भू दोष"), ("line-to-line fault", "रेखा-रेखा दोष"), ("open conductor", "खुला चालक")], "3-phase fault draws the highest current.", "त्रिकला दोष में सर्वाधिक धारा।"),
        ("Which power plant uses the Rankine cycle?", "कौन-सा विद्युत संयंत्र रैंकिन चक्र प्रयोग करता है?", ("Steam (thermal) power plant", "भाप (ताप) विद्युत संयंत्र"), [("Hydroelectric plant", "जल विद्युत संयंत्र"), ("Wind farm", "पवन फार्म"), ("Solar PV plant", "सौर PV संयंत्र")], "Thermal plants use the Rankine cycle.", "ताप संयंत्र रैंकिन चक्र पर चलते हैं।"),
        ("Which fuel is used for fission in most nuclear power reactors?", "अधिकांश नाभिकीय रिएक्टरों में विखंडन हेतु कौन-सा ईंधन प्रयुक्त होता है?", ("Uranium-235", "यूरेनियम-235"), [("Hydrogen", "हाइड्रोजन"), ("Carbon-14", "कार्बन-14"), ("Helium", "हीलियम")], "U-235 fissions with slow neutrons.", "U-235 मंद न्यूट्रॉन से विखंडित होता है।"),
        ("Which distribution system gives the highest reliability?", "कौन-सी वितरण प्रणाली सर्वाधिक विश्वसनीय है?", ("Ring main system", "रिंग मेन प्रणाली"), [("Radial system", "रेडियल प्रणाली"), ("Single feeder system", "एकल फीडर प्रणाली"), ("Open-delta system", "ओपन-डेल्टा प्रणाली")], "A ring main is fed from both ends.", "रिंग मेन दोनों सिरों से आपूर्ति पाती है।"),
        ("What is the highest AC transmission voltage level in use in India?", "भारत में प्रयुक्त उच्चतम AC पारेषण वोल्टता स्तर क्या है?", "765 kV", ["400 kV", "220 kV", "132 kV"], "India's highest AC voltage is 765 kV (1200 kV test line).", "भारत में उच्चतम AC वोल्टता 765 kV (1200 kV परीक्षण लाइन)।"),
        ("What is the installed capacity of Stage I of the Tehri Hydro Power Complex?", "टिहरी जल विद्युत परिसर के चरण-I की स्थापित क्षमता कितनी है?", "1000 MW", ["400 MW", "250 MW", "2000 MW"], "Tehri Stage I – 1000 MW (4 × 250 MW).", "टिहरी चरण-I – 1000 MW (4 × 250 MW)।"),
        ("Which Uttarakhand body is responsible for state power transmission?", "उत्तराखंड में राज्य की विद्युत पारेषण किस संस्था के पास है?", "PTCUL", ["UJVN Ltd", "UPCL", "UREDA"], "PTCUL – transmission; UJVNL – generation; UPCL – distribution.", "PTCUL – पारेषण; UJVNL – उत्पादन; UPCL – वितरण।"),
        ("Which Uttarakhand body is mainly responsible for hydropower generation?", "उत्तराखंड में जल विद्युत उत्पादन मुख्यतः किस संस्था के पास है?", "UJVN Ltd", ["PTCUL", "UPCL", "UREDA"], "UJVN Ltd – state hydropower generation.", "UJVN Ltd – राज्य जल विद्युत उत्पादन।"),
    ])

    # ---- Computed questions -----------------------------------------------------------
    for V in (12, 24, 48, 120, 230):
        for R in (4, 8, 10, 20):
            num(bank, rng, f"A {V} V supply is connected across a {R} Ω resistor. What current flows?", f"{R} Ω प्रतिरोधक पर {V} V आपूर्ति जोड़ी गई है। कितनी धारा बहेगी?",
                round(V / R, 2), " A", "I = V/R.", "I = V/R।", step=1)
    for V in (12, 24, 48, 120, 230):
        for R in (4, 8, 10, 20):
            num(bank, rng, f"What power is dissipated when {V} V is applied across a {R} Ω resistor?", f"{R} Ω प्रतिरोधक पर {V} V लगाने पर कितनी शक्ति व्यय होती है?",
                round(V * V / R, 2), " W", "P = V²/R.", "P = V²/R।", step=max(1, round(V * V / R * 0.1)))
    for r1, r2 in [(6, 3), (12, 6), (20, 5), (10, 15), (30, 20), (8, 8), (4, 12), (15, 10)]:
        num(bank, rng, f"Two resistors of {r1} Ω and {r2} Ω are connected in parallel. What is the equivalent resistance?",
            f"{r1} Ω एवं {r2} Ω के दो प्रतिरोधक समांतर में जुड़े हैं। तुल्य प्रतिरोध क्या है?",
            round(r1 * r2 / (r1 + r2), 2), " Ω", "R = R₁R₂/(R₁ + R₂).", "R = R₁R₂/(R₁ + R₂)।", step=1)
    for Vm in (100, 200, 325, 500, 311):
        num(bank, rng, f"A sinusoidal voltage has a peak value of {Vm} V. What is its RMS value?", f"एक ज्या तरंग वोल्टता का शिखर मान {Vm} V है। उसका वर्ग माध्य मूल मान क्या है?",
            round(Vm / math.sqrt(2), 2), " V", "Vrms = Vm/√2.", "Vrms = Vm/√2।", step=10)
    for R, X in [(3, 4), (6, 8), (8, 6), (5, 12), (9, 12), (12, 16), (12, 5), (15, 20)]:
        Z = math.hypot(R, X)
        num(bank, rng, f"A series circuit has R = {R} Ω and X = {X} Ω. What is the impedance?", f"श्रेणी परिपथ में R = {R} Ω एवं X = {X} Ω है। प्रतिबाधा क्या है?",
            round(Z, 2), " Ω", "Z = √(R² + X²).", "Z = √(R² + X²)।", step=1)
        num(bank, rng, f"A series circuit has R = {R} Ω and X = {X} Ω. What is its power factor?", f"श्रेणी परिपथ में R = {R} Ω एवं X = {X} Ω है। इसका शक्ति गुणांक क्या है?",
            round(R / Z, 2), "", "cos φ = R/Z.", "cos φ = R/Z।", step=0.1)
    for L in (0.1, 0.2, 0.5):
        num(bank, rng, f"What is the inductive reactance of a {L} H coil at 50 Hz?", f"50 Hz पर {L} H कुंडली का प्रेरकीय प्रतिघात क्या है?",
            round(2 * math.pi * 50 * L, 2), " Ω", "XL = 2πfL.", "XL = 2πfL।", step=10)
    for L_mh, C_uf in [(1, 1), (10, 10), (10, 1), (100, 10), (1, 10), (100, 1)]:
        f0 = 1 / (2 * math.pi * math.sqrt(L_mh * 1e-3 * C_uf * 1e-6))
        num(bank, rng, f"Find the resonant frequency of a series circuit with L = {L_mh} mH and C = {C_uf} µF.", f"L = {L_mh} mH एवं C = {C_uf} µF वाले श्रेणी परिपथ की अनुनादी आवृत्ति ज्ञात कीजिए।",
            round(f0), " Hz", "f₀ = 1/(2π√LC).", "f₀ = 1/(2π√LC)।", step=max(10, round(f0 * 0.1)))
    for VL in (400, 415, 11000):
        for IL in (10, 20, 50):
            for pf in (0.8, 0.9):
                num(bank, rng, f"A three-phase load draws {IL} A at {VL} V line voltage and power factor {pf}. What is the power?",
                    f"एक त्रिकला लोड {VL} V रेखा वोल्टता एवं {pf} शक्ति गुणांक पर {IL} A धारा लेता है। शक्ति क्या है?",
                    round(math.sqrt(3) * VL * IL * pf / 1000, 2), " kW", "P = √3 VL IL cos φ.", "P = √3 VL IL cos φ।", step=1)
    for N in (200, 400, 600):
        for phi in (0.01, 0.02, 0.05):
            num(bank, rng, f"A 50 Hz transformer winding has {N} turns and a maximum flux of {phi} Wb. What is the induced EMF (RMS)?",
                f"50 Hz ट्रांसफार्मर की वाइंडिंग में {N} फेरे एवं अधिकतम फ्लक्स {phi} Wb है। प्रेरित EMF (वर्ग माध्य मूल) क्या है?",
                round(4.44 * 50 * N * phi, 2), " V", "E = 4.44 f N Φm.", "E = 4.44 f N Φm।", step=50)
    for V1, a in [(11000, 50), (11000, 25), (6600, 20), (440, 2), (220, 4), (33000, 30)]:
        num(bank, rng, f"A transformer has a turns ratio N₁/N₂ = {a}. If the primary voltage is {V1} V, what is the secondary voltage?",
            f"किसी ट्रांसफार्मर का फेरा अनुपात N₁/N₂ = {a} है। प्राथमिक वोल्टता {V1} V हो तो द्वितीयक वोल्टता क्या है?",
            round(V1 / a, 2), " V", "V₂ = V₁ × N₂/N₁.", "V₂ = V₁ × N₂/N₁।", step=max(5, round(V1 / a * 0.1)))
    for P in (2, 4, 6, 8, 10, 12):
        num(bank, rng, f"What is the synchronous speed of a {P}-pole machine on a 50 Hz supply?", f"50 Hz आपूर्ति पर {P}-ध्रुव मशीन की तुल्यकालिक चाल क्या है?",
            120 * 50 // P, " rpm", "Ns = 120f/P.", "Ns = 120f/P।", step=250)
    for Ns, N in [(1500, 1440), (1500, 1455), (1500, 1425), (1000, 960), (1000, 970), (750, 720), (3000, 2880)]:
        num(bank, rng, f"An induction motor has a synchronous speed of {Ns} rpm and runs at {N} rpm. What is its slip in percent?",
            f"किसी प्रेरण मोटर की तुल्यकालिक चाल {Ns} rpm है और वह {N} rpm पर चलती है। उसका स्लिप प्रतिशत में क्या है?",
            round((Ns - N) / Ns * 100, 2), "%", "s = (Ns − N)/Ns.", "s = (Ns − N)/Ns।", step=1)
    for V, Ia, Ra in [(220, 20, 0.5), (220, 40, 0.5), (230, 25, 0.4), (440, 50, 0.2), (440, 20, 0.5), (110, 10, 0.5)]:
        num(bank, rng, f"A DC motor on a {V} V supply draws {Ia} A with armature resistance {Ra} Ω. What is the back EMF?",
            f"{V} V आपूर्ति पर DC मोटर {Ia} A लेती है और आर्मेचर प्रतिरोध {Ra} Ω है। प्रति-EMF क्या है?",
            round(V - Ia * Ra, 2), " V", "Eb = V − IaRa.", "Eb = V − IaRa।", step=5)
    for V in (12, 24, 48):
        for R in (4, 8):
            num(bank, rng, f"A source of {V} V with internal resistance {R} Ω feeds a variable load. What is the maximum power it can deliver?",
                f"{V} V एवं आंतरिक प्रतिरोध {R} Ω वाला स्रोत परिवर्ती लोड को अधिकतम कितनी शक्ति दे सकता है?",
                round(V * V / (4 * R), 2), " W", "Pmax = V²/4R.", "Pmax = V²/4R।", step=2)
    for avg, mx in [(40, 80), (50, 100), (60, 80), (45, 90), (30, 100), (75, 100)]:
        num(bank, rng, f"A station has an average load of {avg} MW and a maximum demand of {mx} MW. What is its load factor in percent?",
            f"एक स्टेशन का औसत लोड {avg} MW एवं अधिकतम मांग {mx} MW है। उसका लोड गुणांक प्रतिशत में क्या है?",
            round(avg / mx * 100, 1), "%", "Load factor = average / maximum.", "लोड गुणांक = औसत / अधिकतम।", step=5)
    for Q in (10, 20, 40):
        for H in (50, 100):
            num(bank, rng, f"A hydro plant has a flow of {Q} m³/s, head {H} m and overall efficiency 90%. What power does it generate?",
                f"एक जल विद्युत संयंत्र में प्रवाह {Q} m³/s, शीर्ष {H} m एवं कुल दक्षता 90% है। वह कितनी शक्ति उत्पन्न करता है?",
                round(9.81 * Q * H * 0.9, 1), " kW", "P = ρgQHη.", "P = ρgQHη।", step=500)
    for C_uf, V in [(10, 100), (20, 200), (100, 50), (50, 400), (470, 25)]:
        num(bank, rng, f"What energy is stored in a {C_uf} µF capacitor charged to {V} V?", f"{V} V तक आवेशित {C_uf} µF संधारित्र में कितनी ऊर्जा संचित है?",
            round(0.5 * C_uf * 1e-6 * V * V, 4), " J", "E = ½CV².", "E = ½CV²।", step=0.02)
    for kw, h, rate in [(2, 5, 6), (1.5, 8, 7), (3, 4, 5), (0.5, 10, 8), (1, 6, 7.5)]:
        num(bank, rng, f"A {kw} kW heater runs for {h} hours a day. At ₹{rate} per unit, what is the cost for 30 days?",
            f"{kw} kW का हीटर प्रतिदिन {h} घंटे चलता है। ₹{rate} प्रति यूनिट पर 30 दिन का व्यय क्या है?",
            round(kw * h * 30 * rate, 2), "", "Cost = kW × hours × days × rate.", "व्यय = kW × घंटे × दिन × दर।", step=50, unit_hi="")

    # ---- Second round: more computed practice --------------------------------------
    for R1, R2, R3 in [(10, 20, 30), (5, 15, 25), (12, 18, 20), (100, 200, 300), (22, 33, 45), (47, 68, 100), (8, 12, 16), (6, 9, 15)]:
        num(bank, rng, f"Three resistors of {R1} Ω, {R2} Ω and {R3} Ω are connected in series. What is the total resistance?", f"{R1} Ω, {R2} Ω एवं {R3} Ω के तीन प्रतिरोधक श्रेणी में जुड़े हैं। कुल प्रतिरोध क्या है?",
            R1 + R2 + R3, " Ω", "R = R₁ + R₂ + R₃.", "R = R₁ + R₂ + R₃।", step=5)
    for Vs, R1, R2 in [(12, 1, 2), (12, 2, 4), (24, 4, 8), (24, 10, 14), (48, 2, 6), (100, 20, 30), (100, 40, 60), (230, 30, 70), (9, 1, 2), (15, 5, 10), (60, 20, 40), (36, 6, 12)]:
        num(bank, rng, f"A {Vs} V supply feeds a divider of {R1} kΩ and {R2} kΩ in series. What is the voltage across the {R2} kΩ resistor?", f"{Vs} V आपूर्ति {R1} kΩ एवं {R2} kΩ के श्रेणी विभाजक को दी गई है। {R2} kΩ पर वोल्टता क्या है?",
            round(Vs * R2 / (R1 + R2), 2), " V", "V₂ = Vs × R₂/(R₁ + R₂).", "V₂ = Vs × R₂/(R₁ + R₂)।", step=2)
    for n, w, h in [(4, 40, 5), (6, 60, 4), (10, 15, 8), (5, 100, 6), (8, 20, 10), (3, 60, 5), (12, 10, 12), (2, 1000, 3), (4, 100, 8), (6, 40, 6), (20, 9, 10), (10, 100, 2)]:
        num(bank, rng, f"{n} lamps of {w} W each burn for {h} hours. How many units (kWh) of energy are used?", f"{w} W के {n} लैंप {h} घंटे जलते हैं। कितनी इकाई (kWh) ऊर्जा लगती है?",
            round(n * w * h / 1000, 2), " kWh", "Energy = watts × hours / 1000.", "ऊर्जा = वाट × घंटे / 1000।", step=0.5)
    for units, rate in [(100, 5), (150, 6), (200, 5.5), (250, 7), (300, 6.5), (120, 4.5), (80, 8), (400, 6), (180, 7.5), (60, 5)]:
        num(bank, rng, f"A consumer uses {units} units at a flat rate of ₹{rate} per unit. What is the energy bill?", f"एक उपभोक्ता {units} इकाई प्रति ₹{rate} की समान दर से उपयोग करता है। बिजली का बिल क्या है?",
            units * rate, "", "Bill = units × rate.", "बिल = इकाई × दर।", step=100, unit_hi="")
    for c1, c2 in [(10, 10), (10, 20), (20, 30), (5, 20), (100, 100), (47, 33), (6, 3), (12, 4), (4, 12), (15, 10), (8, 8), (30, 60)]:
        num(bank, rng, f"Capacitors of {c1} µF and {c2} µF are connected in parallel. What is the total capacitance?", f"{c1} µF एवं {c2} µF के संधारित्र समांतर में जुड़े हैं। कुल धारिता क्या है?",
            c1 + c2, " µF", "C = C₁ + C₂.", "C = C₁ + C₂।", step=5)
        num(bank, rng, f"Capacitors of {c1} µF and {c2} µF are connected in series. What is the total capacitance?", f"{c1} µF एवं {c2} µF के संधारित्र श्रेणी में जुड़े हैं। कुल धारिता क्या है?",
            round(c1 * c2 / (c1 + c2), 2), " µF", "C = C₁C₂/(C₁ + C₂).", "C = C₁C₂/(C₁ + C₂)।", step=2)
    for L_mh, R in [(10, 5), (20, 10), (50, 25), (100, 20), (5, 10), (200, 50), (30, 15), (80, 40)]:
        num(bank, rng, f"A series RL circuit has L = {L_mh} mH and R = {R} Ω. What is its time constant?", f"श्रेणी RL परिपथ में L = {L_mh} mH एवं R = {R} Ω है। इसका समय-स्थिरांक क्या है?",
            round(L_mh / R, 2), " ms", "τ = L/R.", "τ = L/R।", step=1)
    for R, C in [(1, 10), (10, 10), (2, 50), (5, 100), (100, 1), (47, 22), (10, 100), (22, 47)]:
        num(bank, rng, f"A series RC circuit has R = {R} kΩ and C = {C} µF. What is its time constant?", f"श्रेणी RC परिपथ में R = {R} kΩ एवं C = {C} µF है। इसका समय-स्थिरांक क्या है?",
            round(R * C / 1000, 3), " s", "τ = RC.", "τ = RC।", step=0.1)
    for Vrms in (110, 230, 240, 400, 415, 11000):
        num(bank, rng, f"The RMS value of a sinusoidal supply is {Vrms} V. What is its peak value?", f"एक ज्या आपूर्ति का वर्ग माध्य मूल मान {Vrms} V है। इसका शिखर मान क्या है?",
            round(Vrms * math.sqrt(2), 2), " V", "Vm = √2 × Vrms.", "Vm = √2 × Vrms।", step=20)
    for Vm in (100, 200, 325, 400, 500, 311):
        num(bank, rng, f"A sinusoidal voltage has a peak value of {Vm} V. What is its average value over a half cycle?", f"एक ज्या वोल्टता का शिखर मान {Vm} V है। अर्ध-चक्र में उसका औसत मान क्या है?",
            round(2 * Vm / math.pi, 2), " V", "Vavg = 2Vm/π.", "Vavg = 2Vm/π।", step=10)
    for T_ms in (20, 10, 16.67, 25, 40, 5):
        num(bank, rng, f"A waveform has a time period of {T_ms} ms. What is its frequency?", f"किसी तरंग का आवर्त काल {T_ms} ms है। उसकी आवृत्ति क्या है?",
            round(1000 / T_ms, 1), " Hz", "f = 1/T.", "f = 1/T।", step=10)
    for f in (25, 50, 60, 100, 400, 1000):
        num(bank, rng, f"What is the angular frequency of a {f} Hz supply?", f"{f} Hz आपूर्ति की कोणीय आवृत्ति क्या है?",
            round(2 * math.pi * f, 2), " rad/s", "ω = 2πf.", "ω = 2πf।", step=max(20, f))
    for V, I, pf in [(230, 10, 0.8), (230, 5, 0.9), (230, 20, 0.7), (415, 10, 0.85), (110, 8, 0.6), (240, 15, 0.75), (230, 2, 1.0), (400, 25, 0.9), (230, 12, 0.95), (120, 10, 0.5), (230, 8, 0.65), (250, 6, 0.8)]:
        num(bank, rng, f"A single-phase load draws {I} A at {V} V with power factor {pf}. What is the real power?", f"एकल कला लोड {V} V पर {I} A लेता है, शक्ति गुणांक {pf} है। वास्तविक शक्ति क्या है?",
            round(V * I * pf, 1), " W", "P = VI cos φ.", "P = VI cos φ।", step=max(20, round(V * I * 0.1)))
    for P, pf in [(80, 0.8), (90, 0.9), (60, 0.6), (50, 0.5), (120, 0.8), (150, 0.75), (36, 0.9), (45, 0.9)]:
        num(bank, rng, f"A load of {P} kW works at power factor {pf}. What is the apparent power in kVA?", f"{P} kW का लोड {pf} शक्ति गुणांक पर चलता है। आभासी शक्ति kVA में क्या है?",
            round(P / pf, 2), " kVA", "S = P / cos φ.", "S = P / cos φ।", step=10)
    for I1, a in [(10, 5), (20, 10), (50, 25), (100, 50), (5, 2), (40, 20)]:
        num(bank, rng, f"An ideal step-down transformer has N₁/N₂ = {a} and a primary current of {I1} A. What is the secondary current?", f"आदर्श अवरोही ट्रांसफार्मर में N₁/N₂ = {a} एवं प्राथमिक धारा {I1} A है। द्वितीयक धारा क्या है?",
            I1 * a, " A", "I₂ = I₁ × N₁/N₂.", "I₂ = I₁ × N₁/N₂।", step=10)
    for kva, pf, loss in [(100, 0.8, 2), (50, 0.8, 1.5), (200, 0.9, 3), (500, 0.8, 6), (25, 0.8, 1), (63, 0.8, 1.8), (160, 0.85, 3), (315, 0.8, 4)]:
        out = kva * pf
        num(bank, rng, f"A {kva} kVA transformer delivers full load at power factor {pf} with total losses of {loss} kW. What is its efficiency in percent?", f"{kva} kVA ट्रांसफार्मर {pf} शक्ति गुणांक पर पूर्ण लोड देता है और कुल हानि {loss} kW है। दक्षता प्रतिशत में क्या है?",
            round(out / (out + loss) * 100, 2), "%", "η = output / (output + losses).", "η = निर्गत / (निर्गत + हानि)।", step=1)
    for V, Ia, Ra in [(220, 20, 0.5), (230, 30, 0.4), (440, 50, 0.2), (115, 10, 0.5), (250, 40, 0.3), (230, 15, 0.6), (240, 25, 0.4), (500, 60, 0.15)]:
        num(bank, rng, f"A DC generator delivers {Ia} A at {V} V with armature resistance {Ra} Ω. What is the generated EMF?", f"DC जनित्र {V} V पर {Ia} A देता है और आर्मेचर प्रतिरोध {Ra} Ω है। उत्पन्न EMF क्या है?",
            round(V + Ia * Ra, 2), " V", "E = V + IaRa.", "E = V + IaRa।", step=5)
    for N1, Eb1, Eb2 in [(1000, 200, 220), (1200, 210, 180), (1500, 220, 200), (900, 100, 120), (1000, 220, 110), (750, 230, 207)]:
        num(bank, rng, f"A DC shunt motor at constant flux runs at {N1} rpm with back EMF {Eb1} V. What is its speed when the back EMF is {Eb2} V?", f"स्थिर फ्लक्स पर DC शंट मोटर {Eb1} V प्रति-EMF के साथ {N1} rpm पर चलती है। प्रति-EMF {Eb2} V होने पर उसकी चाल क्या है?",
            round(N1 * Eb2 / Eb1, 1), " rpm", "N ∝ Eb at constant flux.", "स्थिर फ्लक्स पर N ∝ Eb।", step=50)
    for P_kw, N in [(5, 1000), (10, 1500), (20, 1440), (3, 960), (15, 1200), (7.5, 1440)]:
        num(bank, rng, f"A motor develops {P_kw} kW at {N} rpm. What is the shaft torque?", f"एक मोटर {N} rpm पर {P_kw} kW शक्ति देती है। शाफ्ट बल-आघूर्ण क्या है?",
            round(P_kw * 1000 / (2 * math.pi * N / 60), 1), " N·m", "T = P / ω.", "T = P / ω।", step=10)
    for Ns, s in [(1500, 0.02), (1500, 0.04), (1000, 0.03), (1000, 0.05), (750, 0.04), (3000, 0.02), (1500, 0.05), (1000, 0.02)]:
        num(bank, rng, f"An induction motor has a synchronous speed of {Ns} rpm and a slip of {s}. What is its rotor speed?", f"प्रेरण मोटर की तुल्यकालिक चाल {Ns} rpm एवं स्लिप {s} है। उसकी रोटर चाल क्या है?",
            round(Ns * (1 - s)), " rpm", "N = Ns(1 − s).", "N = Ns(1 − s)।", step=50)
    for Pag, s in [(10, 0.03), (20, 0.04), (15, 0.05), (50, 0.02), (8, 0.04), (30, 0.03), (12, 0.05), (25, 0.04)]:
        num(bank, rng, f"An induction motor has an air-gap power of {Pag} kW and a slip of {s}. What is its rotor copper loss?", f"प्रेरण मोटर की वायु-अंतराल शक्ति {Pag} kW एवं स्लिप {s} है। रोटर ताम्र हानि क्या है?",
            round(Pag * s, 3), " kW", "Rotor Cu loss = s × air-gap power.", "रोटर ताम्र हानि = s × वायु-अंतराल शक्ति।", step=0.2)
    for P, N in [(4, 1500), (6, 1000), (8, 750), (2, 3000), (10, 600), (12, 500), (4, 1800), (6, 1200)]:
        num(bank, rng, f"An alternator with {P} poles runs at {N} rpm. What is the frequency of its EMF?", f"{P} ध्रुव का अल्टरनेटर {N} rpm पर चलता है। उसके EMF की आवृत्ति क्या है?",
            round(P * N / 120, 1), " Hz", "f = PN/120.", "f = PN/120।", step=10)
    for W1, W2 in [(2000, 1000), (3000, 1500), (1500, 1500), (4000, 2000), (2500, 500), (1200, 800)]:
        num(bank, rng, f"In the two-wattmeter method the readings are {W1} W and {W2} W. What is the total power?", f"द्वि-वाटमीटर विधि में पाठ्यांक {W1} W एवं {W2} W हैं। कुल शक्ति क्या है?",
            W1 + W2, " W", "P = W₁ + W₂.", "P = W₁ + W₂।", step=200)
    for Rm, n in [(1, 10), (1, 100), (2, 20), (5, 10), (10, 50), (0.5, 20)]:
        num(bank, rng, f"A voltmeter of {Rm} kΩ resistance is to have its range extended {n} times. What series multiplier is needed?", f"{Rm} kΩ प्रतिरोध के वोल्टमीटर की परास {n} गुना बढ़ानी है। कितना श्रेणी गुणक चाहिए?",
            round((n - 1) * Rm, 2), " kΩ", "Rs = (n − 1) Rm.", "Rs = (n − 1) Rm।", step=2)
    for Rm, n in [(1, 10), (2, 5), (5, 11), (10, 21), (0.5, 6), (100, 101)]:
        num(bank, rng, f"An ammeter of {Rm} Ω resistance is to have its range extended {n} times. What shunt resistance is needed?", f"{Rm} Ω प्रतिरोध के अमीटर की परास {n} गुना बढ़ानी है। कितना शंट प्रतिरोध चाहिए?",
            round(Rm / (n - 1), 3), " Ω", "Rsh = Rm/(n − 1).", "Rsh = Rm/(n − 1)।", step=0.05)
    for I, R in [(10, 0.5), (20, 0.5), (50, 0.2), (100, 0.1), (30, 1), (200, 0.05), (15, 2), (40, 0.25)]:
        num(bank, rng, f"A line of resistance {R} Ω carries {I} A. What is the copper loss in the line?", f"{R} Ω प्रतिरोध की लाइन {I} A ले जाती है। लाइन में ताम्र हानि क्या है?",
            round(I * I * R, 1), " W", "Loss = I²R.", "हानि = I²R।", step=max(10, round(I * I * R * 0.2)))
    for conn, df in [(100, 0.6), (200, 0.5), (50, 0.8), (500, 0.4), (150, 0.7), (80, 0.75)]:
        num(bank, rng, f"A consumer has a connected load of {conn} kW and a demand factor of {df}. What is the maximum demand?", f"एक उपभोक्ता का संयोजित लोड {conn} kW एवं मांग गुणांक {df} है। अधिकतम मांग क्या है?",
            round(conn * df, 1), " kW", "Maximum demand = connected load × demand factor.", "अधिकतम मांग = संयोजित लोड × मांग गुणांक।", step=10)
    for f, Ns in [(50, 1500), (50, 1000), (50, 750), (50, 3000), (60, 1800), (60, 1200)]:
        num(bank, rng, f"How many poles does a machine have if its synchronous speed is {Ns} rpm at {f} Hz?", f"{f} Hz पर तुल्यकालिक चाल {Ns} rpm हो तो मशीन में कितने ध्रुव हैं?",
            round(120 * f / Ns), "", "P = 120f/Ns.", "P = 120f/Ns।", step=2, unit_hi="")
    return bank
