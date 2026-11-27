"""Detailed notes: quantitative aptitude and reasoning, with worked examples."""

TOPICS = [
("maths", "shortcuts", "Shortcuts: squares, divisibility & fractions", "शॉर्टकट: वर्ग, विभाज्यता एवं भिन्न", """
## Divisibility rules
| By | Rule | Example |
|---|---|---|
| 2 | Last digit even | 3,458 |
| 3 | Sum of digits divisible by 3 | 4,821 → 15 |
| 4 | Last two digits divisible by 4 | 7,316 → 16 |
| 5 | Ends in 0 or 5 | |
| 6 | Divisible by 2 and 3 | |
| 8 | Last three digits divisible by 8 | 9,104 → 104 |
| 9 | Sum of digits divisible by 9 | 7,857 → 27 |
| 11 | (Sum of odd-place digits) − (sum of even-place digits) = 0 or multiple of 11 | 9,273: (9+7) − (2+3) = 11 |

## Squares and cubes to memorise
| n | n² | n³ |
|---|---|---|
| 11 | 121 | 1331 |
| 12 | 144 | 1728 |
| 13 | 169 | 2197 |
| 14 | 196 | 2744 |
| 15 | 225 | 3375 |
| 16 | 256 | 4096 |
| 17 | 289 | 4913 |
| 18 | 324 | 5832 |
| 19 | 361 | 6859 |
| 20 | 400 | 8000 |
| 25 | 625 | 15625 |
- Square of a number ending in 5: **(n5)² = n × (n+1) followed by 25** → 65² = 6×7 = 42 → **4225**.
- Numbers near 100: 97² = (97 − 3) | 3² = **9409**; 104² = (104 + 4) | 16 = **10816**.

## Fraction ↔ percentage
| Fraction | % | Fraction | % |
|---|---|---|---|
| 1/2 | 50 | 1/8 | 12.5 |
| 1/3 | 33⅓ | 1/9 | 11.11 |
| 1/4 | 25 | 1/11 | 9.09 |
| 1/5 | 20 | 1/12 | 8⅓ |
| 1/6 | 16⅔ | 1/16 | 6.25 |
| 1/7 | 14.28 | 1/20 | 5 |

## Algebra identities
- (a + b)² = a² + 2ab + b²; (a − b)² = a² − 2ab + b²; a² − b² = (a + b)(a − b)
- (a + b)³ = a³ + b³ + 3ab(a + b); a³ + b³ = (a + b)(a² − ab + b²)
- If a + b + c = 0 then **a³ + b³ + c³ = 3abc**.

## BODMAS
Brackets → Orders (powers, roots) → Division/Multiplication (left to right) → Addition/Subtraction.
- Example: 18 ÷ 3 × 2 + 4² − 6 = 6 × 2 + 16 − 6 = **22**.

## Averages of series
- Sum of first n natural numbers = n(n+1)/2; of first n odd numbers = n²; of squares = n(n+1)(2n+1)/6.
- Average of consecutive numbers = (first + last)/2.

> Tip: In exams, check options with divisibility and the last digit before doing full calculations.
""", """
## विभाज्यता के नियम
| से | नियम | उदाहरण |
|---|---|---|
| 2 | अंतिम अंक सम | 3,458 |
| 3 | अंकों का योग 3 से विभाज्य | 4,821 → 15 |
| 4 | अंतिम दो अंक 4 से विभाज्य | 7,316 → 16 |
| 5 | अंत में 0 या 5 | |
| 6 | 2 व 3 दोनों से विभाज्य | |
| 8 | अंतिम तीन अंक 8 से विभाज्य | 9,104 → 104 |
| 9 | अंकों का योग 9 से विभाज्य | 7,857 → 27 |
| 11 | (विषम स्थानों के अंकों का योग) − (सम स्थानों का योग) = 0 या 11 का गुणज | 9,273: (9+7) − (2+3) = 11 |

## याद रखने योग्य वर्ग व घन
| n | n² | n³ |
|---|---|---|
| 11 | 121 | 1331 |
| 12 | 144 | 1728 |
| 13 | 169 | 2197 |
| 14 | 196 | 2744 |
| 15 | 225 | 3375 |
| 16 | 256 | 4096 |
| 17 | 289 | 4913 |
| 18 | 324 | 5832 |
| 19 | 361 | 6859 |
| 20 | 400 | 8000 |
| 25 | 625 | 15625 |
- 5 पर समाप्त संख्या का वर्ग: **(n5)² = n × (n+1) के बाद 25** → 65² = 6×7 = 42 → **4225**।
- 100 के निकट संख्याएँ: 97² = (97 − 3) | 3² = **9409**; 104² = (104 + 4) | 16 = **10816**।

## भिन्न ↔ प्रतिशत
| भिन्न | % | भिन्न | % |
|---|---|---|---|
| 1/2 | 50 | 1/8 | 12.5 |
| 1/3 | 33⅓ | 1/9 | 11.11 |
| 1/4 | 25 | 1/11 | 9.09 |
| 1/5 | 20 | 1/12 | 8⅓ |
| 1/6 | 16⅔ | 1/16 | 6.25 |
| 1/7 | 14.28 | 1/20 | 5 |

## बीजगणितीय सर्वसमिकाएँ
- (a + b)² = a² + 2ab + b²; (a − b)² = a² − 2ab + b²; a² − b² = (a + b)(a − b)
- (a + b)³ = a³ + b³ + 3ab(a + b); a³ + b³ = (a + b)(a² − ab + b²)
- यदि a + b + c = 0 तो **a³ + b³ + c³ = 3abc**।

## BODMAS (कोष्ठक का नियम)
कोष्ठक → घात/मूल → भाग/गुणा (बाएँ से दाएँ) → जोड़/घटाव।
- उदाहरण: 18 ÷ 3 × 2 + 4² − 6 = 6 × 2 + 16 − 6 = **22**।

## श्रेणियों के योग
- प्रथम n प्राकृत संख्याओं का योग = n(n+1)/2; प्रथम n विषम संख्याओं का = n²; वर्गों का = n(n+1)(2n+1)/6।
- क्रमागत संख्याओं का औसत = (पहली + अंतिम)/2।

> सुझाव: पूरी गणना से पहले विकल्पों को विभाज्यता व अंतिम अंक से जाँचें।
"""),

("maths", "worked_examples", "Worked examples: % , profit, interest, time & work", "हल सहित उदाहरण: प्रतिशत, लाभ, ब्याज, समय-कार्य", """
## Percentage
- **Successive change**: a% then b% → net = a + b + ab/100. Price up 20% then down 20% → 20 − 20 − 4 = **−4%**.
- If A is 25% more than B, B is less than A by 25/125 × 100 = **20%**.
- Population P grows r% yearly → after n years P(1 + r/100)^n.

## Profit and loss
- Profit% = Profit/CP × 100 (always on **cost price**).
- SP = CP × (100 + P%)/100.
- **Example**: Bought for ₹800, sold for ₹920 → profit 120 → 120/800 × 100 = **15%**.
- Two items sold at the same price, one at x% gain and one at x% loss → always a **loss of x²/100 %**.
- Marked price and discount: SP = MP × (100 − d)/100. Successive discounts 20% and 10% = 28% single discount.

## Simple and compound interest
| | Formula |
|---|---|
| SI | P × R × T / 100 |
| Amount (CI) | P(1 + R/100)^T |
| CI − SI for 2 years | P(R/100)² |
- **Example**: ₹5,000 at 10% for 2 years → SI = 1,000; CI = 5,000 × 1.21 − 5,000 = **1,050**; difference = 5,000 × 0.01 = **50**.

## Ratio, average, ages
- If A:B = 2:3 and B:C = 4:5 then A:B:C = 8:12:15.
- Average of 5 numbers is 20; a sixth number 32 is added → new average (100 + 32)/6 = **22**.

## Time and work
- If A finishes a job in a days, A's one-day work = 1/a.
- A and B together: **ab/(a + b)** days.
- **Example**: A in 12 days, B in 18 days → 12×18/30 = **7.2 days**.
- Pipes: filling pipe +, emptying pipe −.

## Speed, distance, time
- Distance = speed × time; km/h × 5/18 = m/s.
- Average speed for equal distances at x and y = **2xy/(x + y)**. 40 and 60 km/h → 48 km/h.
- Train crossing a pole: length/speed; crossing a platform: (train + platform)/speed.
- Relative speed: same direction (difference), opposite direction (sum).
- Boats: downstream = u + v, upstream = u − v.

## Mensuration
| Figure | Area / volume |
|---|---|
| Rectangle | l × b; perimeter 2(l + b) |
| Triangle | ½ × base × height; Heron: square root of s(s−a)(s−b)(s−c) |
| Circle | πr²; circumference 2πr |
| Cube | a³; surface 6a² |
| Cuboid | l×b×h; surface 2(lb + bh + hl) |
| Cylinder | πr²h; curved surface 2πrh |
| Cone | ⅓πr²h; curved surface πrl |
| Sphere | (4/3)πr³; surface 4πr² |
""", """
## प्रतिशत
- **क्रमिक परिवर्तन**: a% फिर b% → कुल = a + b + ab/100। मूल्य 20% बढ़ा फिर 20% घटा → 20 − 20 − 4 = **−4%**।
- यदि A, B से 25% अधिक है तो B, A से 25/125 × 100 = **20%** कम है।
- जनसंख्या P प्रतिवर्ष r% बढ़े → n वर्ष बाद P(1 + r/100)^n।

## लाभ एवं हानि
- लाभ% = लाभ/क्रय मूल्य × 100 (हमेशा **क्रय मूल्य** पर)।
- विक्रय मूल्य = क्रय मूल्य × (100 + लाभ%)/100।
- **उदाहरण**: ₹800 में ख़रीदा, ₹920 में बेचा → लाभ 120 → 120/800 × 100 = **15%**।
- दो वस्तुएँ एक ही मूल्य पर, एक x% लाभ व एक x% हानि पर → सदा **x²/100 % हानि**।
- अंकित मूल्य व छूट: विक्रय मूल्य = अंकित × (100 − d)/100। क्रमिक छूट 20% व 10% = एकल 28%।

## साधारण एवं चक्रवृद्धि ब्याज
| | सूत्र |
|---|---|
| साधारण ब्याज | P × R × T / 100 |
| मिश्रधन (चक्रवृद्धि) | P(1 + R/100)^T |
| 2 वर्ष के लिए CI − SI | P(R/100)² |
- **उदाहरण**: ₹5,000, 10% पर 2 वर्ष → SI = 1,000; CI = 5,000 × 1.21 − 5,000 = **1,050**; अंतर = **50**।

## अनुपात, औसत, आयु
- यदि A:B = 2:3 और B:C = 4:5 तो A:B:C = 8:12:15।
- 5 संख्याओं का औसत 20; छठी संख्या 32 जुड़ने पर नया औसत (100 + 32)/6 = **22**।

## समय एवं कार्य
- यदि A किसी कार्य को a दिन में करता है, तो एक दिन का कार्य = 1/a।
- A व B मिलकर: **ab/(a + b)** दिन।
- **उदाहरण**: A 12 दिन, B 18 दिन → 12×18/30 = **7.2 दिन**।
- नल-टंकी: भरने वाला +, ख़ाली करने वाला −।

## चाल, दूरी, समय
- दूरी = चाल × समय; किमी/घं × 5/18 = मी./से.।
- समान दूरियाँ x व y चाल से → औसत चाल **2xy/(x + y)**। 40 व 60 किमी/घं → 48 किमी/घं।
- रेलगाड़ी खंभा पार करे: लंबाई/चाल; प्लेटफ़ॉर्म पार करे: (रेल + प्लेटफ़ॉर्म)/चाल।
- सापेक्ष चाल: एक ही दिशा (अंतर), विपरीत दिशा (योग)।
- नाव: धारा के अनुकूल = u + v, प्रतिकूल = u − v।

## क्षेत्रमिति
| आकृति | क्षेत्रफल / आयतन |
|---|---|
| आयत | l × b; परिमाप 2(l + b) |
| त्रिभुज | ½ × आधार × ऊँचाई; हीरोन: s(s−a)(s−b)(s−c) का वर्गमूल |
| वृत्त | πr²; परिधि 2πr |
| घन | a³; पृष्ठ 6a² |
| घनाभ | l×b×h; पृष्ठ 2(lb + bh + hl) |
| बेलन | πr²h; वक्र पृष्ठ 2πrh |
| शंकु | ⅓πr²h; वक्र पृष्ठ πrl |
| गोला | (4/3)πr³; पृष्ठ 4πr² |
"""),

("reasoning", "methods", "Methods: series, coding, blood relations, directions", "विधियाँ: श्रेणी, कूटलेखन, रक्त संबंध, दिशा", """
## Number series – what to check, in order
1. Differences between terms (and differences of differences).
2. Multiplication/division pattern (×2, ×3, ÷2).
3. Squares/cubes (n², n² + 1, n³ − 1).
4. Alternate terms forming two series.
5. Primes (2, 3, 5, 7, 11, 13 …).
- Example: 3, 7, 15, 31, 63, ? → ×2 + 1 → **127**.
- Example: 2, 6, 12, 20, 30, ? → n(n+1) → **42**.

## Alphabet positions (memorise)
| Letter | A | E | J | O | T | Z |
|---|---|---|---|---|---|---|
| Position | 1 | 5 | 10 | 15 | 20 | 26 |
- Trick **EJOTY** = 5, 10, 15, 20, 25. Opposite letter: sum of positions = 27 (A↔Z, B↔Y, M↔N).

## Coding–decoding
- Letter shift: If CAT → DBU (+1 each), then DOG → **EPH**.
- Reverse alphabet: A→Z, so CAT → **XZG**.
- Number coding: letters replaced by positions (CAB = 3-1-2).

## Blood relations
- Draw a family tree: **+** male, **−** female, horizontal line = siblings, vertical = generation, double line = couple.
- 'Only son of my grandfather' = **father** (or uncle if not 'only').
- Example: 'Pointing to a man, Rita says, "He is the son of my mother's only brother."' → mother's brother = maternal uncle; his son = Rita's **cousin**.

## Directions
- Draw N at the top. Right turn from North → East; left turn from North → West.
- Shortest distance: Pythagoras – square root of (a² + b²). Walk 3 km north, 4 km east → **5 km** north-east.
- Shadow: in the **morning** the sun is in the east so shadows fall **west**; in the evening they fall east.

## Ranking and order
- Total = rank from top + rank from bottom − 1. Rank 7th from top and 12th from bottom → **18** students.

## Clocks and calendars
- Angle between hands = |30H − 5.5M|. At 3:20 → |90 − 110| = **20°**.
- Hands coincide 22 times in a day; are at right angles 44 times.
- Odd days: ordinary year 1, leap year 2. A century year is a leap year only if divisible by 400.

## Syllogism
- Use Venn diagrams. 'All A are B' + 'All B are C' → All A are C (valid). 'Some A are B' + 'Some B are C' → no definite conclusion.
- When two conclusions are 'Some A are C' and 'No A is C' and neither follows alone, the answer is **either–or**.
""", """
## संख्या श्रेणी – जाँच का क्रम
1. पदों का अंतर (और अंतरों का अंतर)।
2. गुणा/भाग का पैटर्न (×2, ×3, ÷2)।
3. वर्ग/घन (n², n² + 1, n³ − 1)।
4. एकांतर पदों की दो श्रेणियाँ।
5. अभाज्य संख्याएँ (2, 3, 5, 7, 11, 13 …)।
- उदाहरण: 3, 7, 15, 31, 63, ? → ×2 + 1 → **127**।
- उदाहरण: 2, 6, 12, 20, 30, ? → n(n+1) → **42**।

## वर्णमाला स्थान (याद करें)
| अक्षर | A | E | J | O | T | Z |
|---|---|---|---|---|---|---|
| स्थान | 1 | 5 | 10 | 15 | 20 | 26 |
- ट्रिक **EJOTY** = 5, 10, 15, 20, 25। विपरीत अक्षर: स्थानों का योग = 27 (A↔Z, B↔Y, M↔N)।

## कूटलेखन–कूटवाचन
- अक्षर खिसकाना: यदि CAT → DBU (+1), तो DOG → **EPH**।
- उल्टी वर्णमाला: A→Z, अतः CAT → **XZG**।
- संख्या कूट: अक्षरों के स्थान (CAB = 3-1-2)।

## रक्त संबंध
- परिवार-वृक्ष बनाएँ: **+** पुरुष, **−** स्त्री, क्षैतिज रेखा = भाई-बहन, ऊर्ध्वाधर = पीढ़ी, दोहरी रेखा = दंपती।
- 'मेरे दादा का इकलौता पुत्र' = **पिता**।
- उदाहरण: 'एक व्यक्ति की ओर इशारा कर रीता कहती है, "वह मेरी माँ के इकलौते भाई का पुत्र है।"' → माँ का भाई = मामा; उसका पुत्र = रीता का **ममेरा भाई**।

## दिशा
- ऊपर उत्तर लिखें। उत्तर से दाएँ मुड़ें → पूर्व; बाएँ → पश्चिम।
- न्यूनतम दूरी: पाइथागोरस – (a² + b²) का वर्गमूल। 3 किमी उत्तर, 4 किमी पूर्व → **5 किमी** उत्तर-पूर्व।
- छाया: **सुबह** सूर्य पूर्व में, अतः छाया **पश्चिम** में; शाम को पूर्व में।

## क्रम एवं स्थान
- कुल = ऊपर से स्थान + नीचे से स्थान − 1। ऊपर से 7वाँ व नीचे से 12वाँ → **18** विद्यार्थी।

## घड़ी एवं कैलेंडर
- सुइयों के बीच कोण = |30H − 5.5M|। 3:20 पर → |90 − 110| = **20°**।
- एक दिन में सुइयाँ 22 बार मिलती हैं; 44 बार समकोण।
- विषम दिन: साधारण वर्ष 1, लीप वर्ष 2। शताब्दी वर्ष तभी लीप जब 400 से विभाज्य।

## न्याय निगमन (सिलॉजिज़्म)
- वेन आरेख बनाएँ। 'सभी A, B हैं' + 'सभी B, C हैं' → सभी A, C हैं (सही)। 'कुछ A, B हैं' + 'कुछ B, C हैं' → कोई निश्चित निष्कर्ष नहीं।
- जब 'कुछ A, C हैं' व 'कोई A, C नहीं' में से कोई अकेला न निकले, तो उत्तर **या तो–या**।
"""),
]
