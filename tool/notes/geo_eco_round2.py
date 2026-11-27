"""Geography and economy, round 2."""

TOPICS = [
("gs_geography", "monsoon_agriculture", "Monsoon mechanism & Indian agriculture", "मानसून की क्रियाविधि एवं भारतीय कृषि", """
## How the monsoon works
- **Differential heating**: in summer the land heats faster than the sea, creating low pressure over north-west India and drawing in moist winds from the Indian Ocean.
- **Shift of the ITCZ** (Inter-Tropical Convergence Zone) northwards over the Ganga plain in summer.
- **Tibetan plateau** heats up and helps form the **tropical easterly jet**; the **sub-tropical westerly jet** moves north of the Himalaya, allowing the monsoon to burst.
- **El Niño** (warm Pacific waters off Peru) usually **weakens** the Indian monsoon; **La Niña** usually strengthens it. A positive **Indian Ocean Dipole** helps rainfall.
- **Break in the monsoon**: dry spells of a week or more during July–August.
- Two branches: **Arabian Sea branch** (heavy rain on the Western Ghats; rain-shadow on the Deccan) and **Bay of Bengal branch** (North-East, then up the Ganga plain – rain decreases from east to west).

## Rainfall pattern
| Region | Rain |
|---|---|
| Western Ghats (windward), North-East | Over 200 cm |
| Ganga plain | Decreases from about 150 cm in the east to under 60 cm in the west |
| Western Rajasthan, Ladakh | Under 20 cm |
| Tamil Nadu coast | Most rain from the **retreating (north-east) monsoon** in Oct–Dec |

## Types of farming
| Type | Feature |
|---|---|
| Subsistence | Small farms; grow for the family |
| **Shifting cultivation** | Clear and burn forest, farm a few years, move on – **jhum** (North-East), **podu** (Andhra/Odisha), **bewar** (Madhya Pradesh) |
| Plantation | One crop on large estates – tea, coffee, rubber |
| Commercial / intensive | High inputs, irrigation – Punjab, Haryana |
| Terrace farming | Steps cut on hill slopes – Uttarakhand, Himachal |

## Irrigation sources
- Wells and **tube-wells** irrigate the largest area, followed by canals and tanks (tanks common in the south).

## Agricultural revolutions
| Revolution | Product |
|---|---|
| **Green** | Food grains (wheat, rice) – 1960s; M.S. Swaminathan, Norman Borlaug |
| **White** | Milk – **Operation Flood**, Verghese Kurien; India is the largest milk producer |
| Yellow | Oilseeds |
| **Blue** | Fisheries |
| Silver | Eggs / poultry |
| Golden fibre | Jute |
| Round | Potato |
| Grey | Fertilisers |

## Research bodies
| Body | Place |
|---|---|
| ICAR (Indian Council of Agricultural Research) | New Delhi |
| Indian Agricultural Research Institute (Pusa) | New Delhi |
| Central Rice Research Institute | Cuttack |
| Indian Institute of Sugarcane Research | Lucknow |
| Central Potato Research Institute | Shimla |
""", """
## मानसून कैसे काम करता है
- **विभेदी तापन**: गर्मियों में स्थल समुद्र से जल्दी गर्म होता है, उत्तर-पश्चिम भारत पर निम्न दाब बनता है और हिंद महासागर से नम पवनें खिंचती हैं।
- गर्मियों में **ITCZ** (अंतर-उष्णकटिबंधीय अभिसरण क्षेत्र) उत्तर की ओर गंगा मैदान तक खिसकता है।
- **तिब्बत का पठार** गर्म होकर **उष्णकटिबंधीय पूर्वी जेट** बनाने में सहायक; **उपोष्ण पछुआ जेट** हिमालय के उत्तर चली जाती है, जिससे मानसून का 'प्रस्फोट' होता है।
- **एल नीनो** (पेरू के निकट प्रशांत का गर्म जल) प्रायः भारतीय मानसून को **कमज़ोर** करता है; **ला नीना** प्रायः मज़बूत। धनात्मक **हिंद महासागर द्विध्रुव** वर्षा में सहायक।
- **मानसून विराम**: जुलाई–अगस्त में सप्ताह या अधिक का सूखा अंतराल।
- दो शाखाएँ: **अरब सागर शाखा** (पश्चिमी घाट पर भारी वर्षा; दक्कन वृष्टि-छाया में) व **बंगाल की खाड़ी शाखा** (पूर्वोत्तर, फिर गंगा मैदान – पूर्व से पश्चिम वर्षा घटती है)।

## वर्षा का वितरण
| क्षेत्र | वर्षा |
|---|---|
| पश्चिमी घाट (पवनमुखी), पूर्वोत्तर | 200 सेमी से अधिक |
| गंगा मैदान | पूर्व में लगभग 150 सेमी से पश्चिम में 60 सेमी से कम |
| पश्चिमी राजस्थान, लद्दाख | 20 सेमी से कम |
| तमिलनाडु तट | अधिकांश वर्षा **लौटते (उत्तर-पूर्वी) मानसून** से, अक्टूबर–दिसंबर |

## कृषि के प्रकार
| प्रकार | विशेषता |
|---|---|
| निर्वाह | छोटे खेत; परिवार के लिए उत्पादन |
| **स्थानांतरी कृषि** | वन काटकर-जलाकर कुछ वर्ष खेती, फिर आगे – **झूम** (पूर्वोत्तर), **पोडु** (आंध्र/ओडिशा), **बेवर** (मध्य प्रदेश) |
| बागानी | बड़े बाग़ानों में एक फ़सल – चाय, कॉफ़ी, रबर |
| वाणिज्यिक / गहन | अधिक निवेश, सिंचाई – पंजाब, हरियाणा |
| सीढ़ीदार खेती | पहाड़ी ढलानों पर सीढ़ियाँ – उत्तराखंड, हिमाचल |

## सिंचाई के साधन
- सर्वाधिक क्षेत्र कुओं व **नलकूपों** से सिंचित, फिर नहरें व तालाब (दक्षिण में तालाब अधिक)।

## कृषि क्रांतियाँ
| क्रांति | उत्पाद |
|---|---|
| **हरित** | खाद्यान्न (गेहूँ, धान) – 1960 का दशक; एम.एस. स्वामीनाथन, नॉर्मन बोरलॉग |
| **श्वेत** | दूध – **ऑपरेशन फ़्लड**, वर्गीज़ कुरियन; भारत सबसे बड़ा दुग्ध उत्पादक |
| पीली | तिलहन |
| **नीली** | मत्स्य |
| रजत | अंडे / मुर्गीपालन |
| सुनहरी रेशा | जूट |
| गोल | आलू |
| धूसर | उर्वरक |

## अनुसंधान संस्थान
| संस्थान | स्थान |
|---|---|
| ICAR (भारतीय कृषि अनुसंधान परिषद) | नई दिल्ली |
| भारतीय कृषि अनुसंधान संस्थान (पूसा) | नई दिल्ली |
| केंद्रीय चावल अनुसंधान संस्थान | कटक |
| भारतीय गन्ना अनुसंधान संस्थान | लखनऊ |
| केंद्रीय आलू अनुसंधान संस्थान | शिमला |
"""),

("gs_geography", "minerals_transport", "Minerals, industries & transport of India", "भारत के खनिज, उद्योग एवं परिवहन", """
## Minerals
| Mineral | Leading areas |
|---|---|
| **Coal** | Jharkhand (**Jharia** – largest coking coal field), Odisha, Chhattisgarh, West Bengal (Raniganj) |
| **Iron ore** | Odisha, Chhattisgarh (**Bailadila**), Karnataka, Jharkhand |
| Manganese | Odisha, Madhya Pradesh, Maharashtra |
| **Bauxite** (aluminium) | Odisha, Jharkhand, Gujarat |
| Copper | Rajasthan (**Khetri**), Madhya Pradesh (Malanjkhand), Jharkhand (Singhbhum) |
| Mica | Andhra Pradesh, Jharkhand, Rajasthan |
| **Petroleum** | **Mumbai High** (offshore), Gujarat (Ankleshwar), Assam (**Digboi** – oldest refinery, 1901) |
| Uranium | **Jaduguda** (Jharkhand) |
| Gold | **Hutti** (Karnataka); Kolar mines now closed |

## Industries
| Industry | Centres / facts |
|---|---|
| Iron and steel | **TISCO, Jamshedpur (1907)**; Bhilai and Bokaro (Soviet help), Rourkela (German help), Durgapur (British help) |
| Cotton textiles | Mumbai; **Ahmedabad – 'Manchester of India'** |
| Jute | Along the **Hooghly** river (West Bengal) |
| Sugar | Uttar Pradesh, Maharashtra |
| Software / IT | Bengaluru ('Silicon Valley of India'), Hyderabad, Pune |
| Petrochemicals | Jamnagar (largest refinery complex), Vadodara |

## Railways
- First train: **Bombay to Thane, 16 April 1853**.
- Konkan Railway runs along the west coast. In Uttarakhand, Dehradun and Haridwar are on the **Northern Railway**, while Kathgodam and Tanakpur are on the **North Eastern Railway**.
- **Dedicated Freight Corridors**: Eastern (Ludhiana–Sonnagar) and Western (Dadri–JNPT).
- **Rishikesh–Karnaprayag rail line** is being built in Uttarakhand, mostly through tunnels.

## Roads
- **NH 44** – longest national highway (Srinagar to Kanyakumari).
- **Golden Quadrilateral** – Delhi–Mumbai–Chennai–Kolkata.
- **North–South** (Srinagar–Kanyakumari) and **East–West** (Silchar–Porbandar) corridors.
- **Char Dham road project** in Uttarakhand – all-weather road to the four shrines.

## Ports and waterways
| Port | Fact |
|---|---|
| **Deendayal (Kandla)** | Gujarat; one of the largest by cargo |
| **Jawaharlal Nehru (Nhava Sheva)** | Maharashtra; largest container port |
| Mumbai | Natural harbour |
| Visakhapatnam | Deepest landlocked port |
| Kolkata–Haldia | Riverine port |
| Kamarajar (Ennore) | First corporatised major port |
| Mormugao | Goa; iron-ore export |
- National Waterways: **NW-1 Ganga** (Prayagraj–Haldia), **NW-2 Brahmaputra**, **NW-3** West Coast Canal (Kerala).
- Pipeline: **HBJ** (Hazira–Bijaipur–Jagdishpur) gas pipeline.
""", """
## खनिज
| खनिज | प्रमुख क्षेत्र |
|---|---|
| **कोयला** | झारखंड (**झरिया** – सबसे बड़ा कोकिंग कोयला क्षेत्र), ओडिशा, छत्तीसगढ़, प. बंगाल (रानीगंज) |
| **लौह अयस्क** | ओडिशा, छत्तीसगढ़ (**बैलाडीला**), कर्नाटक, झारखंड |
| मैंगनीज़ | ओडिशा, मध्य प्रदेश, महाराष्ट्र |
| **बॉक्साइट** (एल्युमिनियम) | ओडिशा, झारखंड, गुजरात |
| ताँबा | राजस्थान (**खेतड़ी**), मध्य प्रदेश (मलाजखंड), झारखंड (सिंहभूम) |
| अभ्रक | आंध्र प्रदेश, झारखंड, राजस्थान |
| **पेट्रोलियम** | **मुंबई हाई** (अपतटीय), गुजरात (अंकलेश्वर), असम (**डिगबोई** – सबसे पुरानी रिफ़ाइनरी, 1901) |
| यूरेनियम | **जादूगुड़ा** (झारखंड) |
| सोना | **हुट्टी** (कर्नाटक); कोलार खानें अब बंद |

## उद्योग
| उद्योग | केंद्र / तथ्य |
|---|---|
| लोहा-इस्पात | **टिस्को, जमशेदपुर (1907)**; भिलाई व बोकारो (सोवियत सहायता), राउरकेला (जर्मन), दुर्गापुर (ब्रिटिश) |
| सूती वस्त्र | मुंबई; **अहमदाबाद – 'भारत का मैनचेस्टर'** |
| जूट | **हुगली** नदी के किनारे (प. बंगाल) |
| चीनी | उत्तर प्रदेश, महाराष्ट्र |
| सॉफ़्टवेयर / IT | बेंगलुरु ('भारत की सिलिकॉन वैली'), हैदराबाद, पुणे |
| पेट्रो-रसायन | जामनगर (सबसे बड़ा रिफ़ाइनरी परिसर), वडोदरा |

## रेलवे
- पहली रेल: **बंबई से ठाणे, 16 अप्रैल 1853**।
- कोंकण रेलवे पश्चिमी तट पर। उत्तराखंड में देहरादून व हरिद्वार **उत्तर रेलवे** पर, जबकि काठगोदाम व टनकपुर **पूर्वोत्तर रेलवे** पर हैं।
- **समर्पित माल गलियारे**: पूर्वी (लुधियाना–सोननगर) व पश्चिमी (दादरी–JNPT)।
- उत्तराखंड में **ऋषिकेश–कर्णप्रयाग रेल लाइन** का निर्माण, अधिकतर सुरंगों से।

## सड़कें
- **NH 44** – सबसे लंबा राष्ट्रीय राजमार्ग (श्रीनगर से कन्याकुमारी)।
- **स्वर्णिम चतुर्भुज** – दिल्ली–मुंबई–चेन्नई–कोलकाता।
- **उत्तर–दक्षिण** (श्रीनगर–कन्याकुमारी) व **पूर्व–पश्चिम** (सिलचर–पोरबंदर) गलियारे।
- उत्तराखंड में **चारधाम सड़क परियोजना** – चारों धामों तक हर मौसम में चलने योग्य सड़क।

## बंदरगाह एवं जलमार्ग
| बंदरगाह | तथ्य |
|---|---|
| **दीनदयाल (कांडला)** | गुजरात; माल ढुलाई में सबसे बड़े बंदरगाहों में |
| **जवाहरलाल नेहरू (न्हावा शेवा)** | महाराष्ट्र; सबसे बड़ा कंटेनर बंदरगाह |
| मुंबई | प्राकृतिक पोताश्रय |
| विशाखापत्तनम | सबसे गहरा स्थल-रुद्ध बंदरगाह |
| कोलकाता–हल्दिया | नदी बंदरगाह |
| कामराजार (एन्नोर) | पहला निगमीकृत बड़ा बंदरगाह |
| मोरमुगाओ | गोवा; लौह अयस्क निर्यात |
- राष्ट्रीय जलमार्ग: **NW-1 गंगा** (प्रयागराज–हल्दिया), **NW-2 ब्रह्मपुत्र**, **NW-3** पश्चिमी तट नहर (केरल)।
- पाइपलाइन: **HBJ** (हज़ीरा–बीजापुर–जगदीशपुर) गैस पाइपलाइन।
"""),

("gs_economy", "schemes_more", "More government schemes & missions", "अन्य सरकारी योजनाएँ एवं मिशन", """
## Social security and welfare
| Scheme | Year | Purpose |
|---|---|---|
| **Atal Pension Yojana** | 2015 | Pension for unorganised-sector workers |
| **PM Jeevan Jyoti Bima Yojana** | 2015 | Life insurance of ₹2 lakh at a low yearly premium |
| **PM Suraksha Bima Yojana** | 2015 | Accident insurance of ₹2 lakh |
| **Sukanya Samriddhi Yojana** | 2015 | Savings for the girl child |
| **PM Garib Kalyan Anna Yojana** | 2020 | Free food grains to ration-card holders |
| **One Nation One Ration Card** | 2019–20 | Ration from any fair-price shop in India |
| **e-Shram** | 2021 | National database of unorganised workers |

## Housing, water, energy
| Scheme | Year | Purpose |
|---|---|---|
| **PM Awas Yojana** | 2015 | Housing for all (urban and rural) |
| **Jal Jeevan Mission** | 2019 | Tap water connection to every rural household |
| **Saubhagya** | 2017 | Electricity to every household |
| UJALA | 2015 | LED bulbs at low cost |
| PM-KUSUM | 2019 | Solar pumps for farmers |

## Jobs and enterprise
| Scheme | Year | Purpose |
|---|---|---|
| **Stand-Up India** | 2016 | Bank loans to SC/ST and women entrepreneurs |
| **Startup India** | 2016 | Support for start-ups |
| **PM SVANidhi** | 2020 | Small loans to street vendors |
| **PM Vishwakarma** | 2023 | Support for traditional artisans |
| Skill India / PMKVY | 2015 | Skill training |
| **Agnipath** | 2022 | Four-year service in the armed forces as **Agniveers** |

## Infrastructure and rural development
| Programme | Year | Purpose |
|---|---|---|
| PM Gram Sadak Yojana | 2000 | All-weather roads to villages |
| Bharatmala / Sagarmala | 2017 / 2015 | Highways / ports and coastal development |
| **PM Gati Shakti** | 2021 | National master plan linking infrastructure projects |
| Smart Cities, AMRUT | 2015 | Urban development |
| **Vibrant Villages Programme** | 2023 | Development of villages on the northern border, including Uttarakhand |
| SVAMITVA | 2020 | Property cards for village homes using drones |

## Health and education
| Scheme | Purpose |
|---|---|
| Mission Indradhanush (2014) | Full immunisation of children |
| POSHAN Abhiyaan (2018) | Nutrition of children, pregnant women and mothers |
| PM SHRI schools (2022) | Model schools under NEP 2020 |
| Ayushman Bharat Digital Mission (2021) | Digital health ID |
""", """
## सामाजिक सुरक्षा एवं कल्याण
| योजना | वर्ष | उद्देश्य |
|---|---|---|
| **अटल पेंशन योजना** | 2015 | असंगठित क्षेत्र के श्रमिकों हेतु पेंशन |
| **प्रधानमंत्री जीवन ज्योति बीमा योजना** | 2015 | कम वार्षिक प्रीमियम पर ₹2 लाख का जीवन बीमा |
| **प्रधानमंत्री सुरक्षा बीमा योजना** | 2015 | ₹2 लाख का दुर्घटना बीमा |
| **सुकन्या समृद्धि योजना** | 2015 | बालिका हेतु बचत |
| **प्रधानमंत्री ग़रीब कल्याण अन्न योजना** | 2020 | राशन कार्डधारकों को मुफ़्त अनाज |
| **एक राष्ट्र एक राशन कार्ड** | 2019–20 | देश की किसी भी राशन दुकान से राशन |
| **ई-श्रम** | 2021 | असंगठित श्रमिकों का राष्ट्रीय डेटाबेस |

## आवास, जल, ऊर्जा
| योजना | वर्ष | उद्देश्य |
|---|---|---|
| **प्रधानमंत्री आवास योजना** | 2015 | सबके लिए आवास (शहरी व ग्रामीण) |
| **जल जीवन मिशन** | 2019 | हर ग्रामीण घर को नल से जल |
| **सौभाग्य** | 2017 | हर घर बिजली |
| उजाला | 2015 | सस्ते LED बल्ब |
| पीएम-कुसुम | 2019 | किसानों हेतु सौर पंप |

## रोज़गार एवं उद्यम
| योजना | वर्ष | उद्देश्य |
|---|---|---|
| **स्टैंड-अप इंडिया** | 2016 | अ.जा./अ.ज.जा. व महिला उद्यमियों को बैंक ऋण |
| **स्टार्टअप इंडिया** | 2016 | स्टार्ट-अप को सहायता |
| **पीएम स्वनिधि** | 2020 | रेहड़ी-पटरी वालों को छोटे ऋण |
| **पीएम विश्वकर्मा** | 2023 | पारंपरिक कारीगरों को सहायता |
| स्किल इंडिया / PMKVY | 2015 | कौशल प्रशिक्षण |
| **अग्निपथ** | 2022 | सशस्त्र बलों में **अग्निवीर** के रूप में चार वर्ष की सेवा |

## अवसंरचना एवं ग्रामीण विकास
| कार्यक्रम | वर्ष | उद्देश्य |
|---|---|---|
| प्रधानमंत्री ग्राम सड़क योजना | 2000 | गाँवों तक बारहमासी सड़क |
| भारतमाला / सागरमाला | 2017 / 2015 | राजमार्ग / बंदरगाह व तटीय विकास |
| **पीएम गति शक्ति** | 2021 | अवसंरचना परियोजनाओं को जोड़ने वाली राष्ट्रीय मास्टर प्लान |
| स्मार्ट सिटी, अमृत | 2015 | शहरी विकास |
| **वाइब्रेंट विलेजेज़ कार्यक्रम** | 2023 | उत्तरी सीमा के गाँवों (उत्तराखंड सहित) का विकास |
| स्वामित्व | 2020 | ड्रोन से गाँव के घरों के संपत्ति कार्ड |

## स्वास्थ्य एवं शिक्षा
| योजना | उद्देश्य |
|---|---|
| मिशन इंद्रधनुष (2014) | बच्चों का पूर्ण टीकाकरण |
| पोषण अभियान (2018) | बच्चों, गर्भवती महिलाओं व माताओं का पोषण |
| पीएम श्री विद्यालय (2022) | NEP 2020 के अंतर्गत आदर्श विद्यालय |
| आयुष्मान भारत डिजिटल मिशन (2021) | डिजिटल स्वास्थ्य पहचान |
"""),

("gs_economy", "world_bodies", "International organisations & global reports", "अंतरराष्ट्रीय संगठन एवं वैश्विक रिपोर्ट", """
## United Nations family
| Body | Founded | Headquarters | Work |
|---|---|---|---|
| **United Nations** | 1945 | New York | 193 member states; UN Day 24 October |
| International Labour Organization | 1919 | Geneva | Labour standards |
| Food and Agriculture Organization | 1945 | Rome | Food security |
| UNESCO | 1945 | Paris | Education, science, culture; World Heritage Sites |
| **World Health Organization** | 1948 | Geneva | Health; World Health Day 7 April |
| UNICEF | 1946 | New York | Children |
| UNEP | 1972 | Nairobi | Environment |
| UNDP | 1965 | New York | Development; **Human Development Report** |

## Finance and trade
| Body | Founded | Headquarters | Fact |
|---|---|---|---|
| **IMF** | 1944 (Bretton Woods) | Washington DC | Balance of payments help; **World Economic Outlook** |
| **World Bank** | 1944 (Bretton Woods) | Washington DC | Development loans |
| **WTO** | 1995 (replaced GATT) | Geneva | Trade rules |
| Asian Development Bank | 1966 | Manila | Loans in Asia |
| New Development Bank | 2015 | Shanghai | Set up by BRICS |
| Asian Infrastructure Investment Bank | 2016 | Beijing | Infrastructure loans |

## Regional and other groupings
| Group | Founded | Fact |
|---|---|---|
| **SAARC** | 1985 | Secretariat Kathmandu; 8 South Asian members |
| ASEAN | 1967 | Secretariat Jakarta; South-East Asia |
| **BRICS** | 2009 | Brazil, Russia, India, China; South Africa joined 2010; expanded in 2024 |
| **G20** | 1999 | India held the presidency in 2023 – New Delhi summit; African Union became a member |
| **SCO** | 2001 | Secretariat Beijing; India a full member since 2017 |
| QUAD | 2007 (revived 2017) | India, USA, Japan, Australia |
| OPEC | 1960 | Vienna; oil exporters |
| NATO | 1949 | Brussels; military alliance |
| Commonwealth | 1949 (modern form) | London secretariat |
| Interpol | 1923 | Lyon |

## Who publishes which report
| Report / index | Publisher |
|---|---|
| Human Development Report | UNDP |
| World Development Report | World Bank |
| World Economic Outlook, Global Financial Stability Report | IMF |
| Global Gender Gap Report | World Economic Forum |
| World Happiness Report | UN Sustainable Development Solutions Network |
| Global Hunger Index | Concern Worldwide and Welthungerhilfe |
| Corruption Perceptions Index | Transparency International |
| World Press Freedom Index | Reporters Without Borders |
""", """
## संयुक्त राष्ट्र परिवार
| संस्था | स्थापना | मुख्यालय | कार्य |
|---|---|---|---|
| **संयुक्त राष्ट्र** | 1945 | न्यूयॉर्क | 193 सदस्य देश; संयुक्त राष्ट्र दिवस 24 अक्टूबर |
| अंतरराष्ट्रीय श्रम संगठन | 1919 | जिनेवा | श्रम मानक |
| खाद्य एवं कृषि संगठन | 1945 | रोम | खाद्य सुरक्षा |
| यूनेस्को | 1945 | पेरिस | शिक्षा, विज्ञान, संस्कृति; विश्व धरोहर स्थल |
| **विश्व स्वास्थ्य संगठन** | 1948 | जिनेवा | स्वास्थ्य; विश्व स्वास्थ्य दिवस 7 अप्रैल |
| यूनिसेफ़ | 1946 | न्यूयॉर्क | बच्चे |
| यूएनईपी | 1972 | नैरोबी | पर्यावरण |
| यूएनडीपी | 1965 | न्यूयॉर्क | विकास; **मानव विकास रिपोर्ट** |

## वित्त एवं व्यापार
| संस्था | स्थापना | मुख्यालय | तथ्य |
|---|---|---|---|
| **अंतरराष्ट्रीय मुद्रा कोष** | 1944 (ब्रेटन वुड्स) | वाशिंगटन डीसी | भुगतान संतुलन सहायता; **विश्व आर्थिक परिदृश्य** |
| **विश्व बैंक** | 1944 (ब्रेटन वुड्स) | वाशिंगटन डीसी | विकास ऋण |
| **विश्व व्यापार संगठन** | 1995 (GATT का स्थान) | जिनेवा | व्यापार नियम |
| एशियाई विकास बैंक | 1966 | मनीला | एशिया में ऋण |
| न्यू डेवलपमेंट बैंक | 2015 | शंघाई | BRICS द्वारा स्थापित |
| एशियाई अवसंरचना निवेश बैंक | 2016 | बीजिंग | अवसंरचना ऋण |

## क्षेत्रीय एवं अन्य समूह
| समूह | स्थापना | तथ्य |
|---|---|---|
| **सार्क** | 1985 | सचिवालय काठमांडू; 8 दक्षिण एशियाई सदस्य |
| आसियान | 1967 | सचिवालय जकार्ता; दक्षिण-पूर्व एशिया |
| **ब्रिक्स** | 2009 | ब्राज़ील, रूस, भारत, चीन; दक्षिण अफ्रीका 2010 में; 2024 में विस्तार |
| **जी20** | 1999 | 2023 में भारत की अध्यक्षता – नई दिल्ली शिखर सम्मेलन; अफ्रीकी संघ सदस्य बना |
| **एससीओ** | 2001 | सचिवालय बीजिंग; भारत 2017 से पूर्ण सदस्य |
| क्वाड | 2007 (2017 में पुनर्जीवित) | भारत, अमेरिका, जापान, ऑस्ट्रेलिया |
| ओपेक | 1960 | वियना; तेल निर्यातक |
| नाटो | 1949 | ब्रसेल्स; सैन्य गठबंधन |
| राष्ट्रमंडल | 1949 (आधुनिक रूप) | सचिवालय लंदन |
| इंटरपोल | 1923 | ल्यों |

## कौन-सी रिपोर्ट कौन जारी करता है
| रिपोर्ट / सूचकांक | प्रकाशक |
|---|---|
| मानव विकास रिपोर्ट | UNDP |
| विश्व विकास रिपोर्ट | विश्व बैंक |
| विश्व आर्थिक परिदृश्य, वैश्विक वित्तीय स्थिरता रिपोर्ट | IMF |
| वैश्विक लैंगिक अंतराल रिपोर्ट | विश्व आर्थिक मंच |
| विश्व प्रसन्नता रिपोर्ट | संयुक्त राष्ट्र सतत विकास समाधान नेटवर्क |
| वैश्विक भुखमरी सूचकांक | कंसर्न वर्ल्डवाइड व वेल्थहंगरहिल्फ़ |
| भ्रष्टाचार बोध सूचकांक | ट्रांसपेरेंसी इंटरनेशनल |
| विश्व प्रेस स्वतंत्रता सूचकांक | रिपोर्टर्स विदाउट बॉर्डर्स |
"""),
]
