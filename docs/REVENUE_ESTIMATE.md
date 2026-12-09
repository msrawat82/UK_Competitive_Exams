# Revenue estimate, first 12 months (written 12 Nov 2026)

This is a planning estimate, not a forecast. Every number marked *assumption* is a guess that the first three months of real data should replace. All money is in rupees.

## Result

| | Low | **Base** | High |
|---|---|---|---|
| Installs in year 1 | 3,000 | **12,000** | 40,000 |
| Share who pay (₹49 or ₹99) | 1.5% | **3%** | 5% |
| Paying users | 45 | **360** | 2,000 |
| Paid revenue you keep | ₹2,500 | **₹20,000** | ₹1.1 lakh |
| Ad revenue (free users only) | ₹11,500 | **₹56,000** | ₹2.2 lakh |
| **Total in year 1** | **₹14,000** | **₹76,000** | **₹3.3 lakh** |
| Per month | ₹1,200 | **₹6,400** | ₹27,700 |
| Per install | ₹4.7 | **₹6.4** | ₹8.3 |

Base case: about ₹6,000 to ₹7,000 a month. It is a side income, not a salary, unless installs grow well past 40,000 or the audience widens beyond Uttarakhand.

## 1. How many people could use it

| Figure | Value | Source / status |
|---|---|---|
| Uttarakhand population | about 1.18 crore | secondary portal, approximate |
| Aged 15–29 | about 36 lakh | same portal, approximate |
| Youth (15–29) unemployment, PLFS 2023-24 | 9.8% (was 14.2%) | Drishti IAS summary of PLFS |
| UKPSC PCS Mains 2024 | about 1.5 lakh applied, 71,000 appeared | Chief Minister's statement |
| UKSSSC graduate-level exam, Sept 2025 | over 1 lakh appeared for 416 posts (cancelled after a paper leak) | news reports |
| Government jobs given in 4 years | 26,500 (about 6,600 a year) | Chief Minister's statement |

Many people apply to several exams, so applicant counts overlap. *Assumption:* about 3 to 4 lakh distinct serious state-exam aspirants, plus 1 to 1.5 lakh people preparing for Army, paramilitary, SSC and Railways, because the app also covers those. That is a reachable market of **about 4 to 5 lakh people**. Only 6,600 jobs a year for that many people is why demand for practice is strong.

I could not find the number of people who applied to the Police constable drive or the number registered at employment exchanges today, so neither is used.

## 2. Installs (assumption)

- Low: under 1% of the market. Almost no promotion.
- Base: about 3%. Word of mouth, WhatsApp and Telegram groups, a few YouTube or coaching-centre mentions.
- High: about 10%. Partnerships with coaching institutes and YouTube teachers, and a visible launch around a big recruitment notice.

Competing apps (Testbook, Adda247 and others) have far larger budgets. The advantages here are Hindi-first, Uttarakhand-specific content, and a ₹49 price.

## 3. Paying users

Large test-prep companies quote 4 to 12% of users paying. Those figures come from company statements and marketing blogs, count registered users who are already engaged, and are not independently checked. A new app with no brand should expect less, so the base case is **3% of installs**.

- Buyers: *assumption* 45% choose ₹99 all-access, 55% buy single-exam ₹49 packs (about 1.2 packs each, because people prepare for more than one exam).
- Average paid per buyer: ₹76.9.
- **What you keep:** the price is assumed to include 18% GST, and Google Play keeps 15% of sales under its small-developer rate (please confirm both in Play Console before launch). So ₹49 becomes about ₹35 and ₹99 about ₹71. Average kept per buyer: **₹55**. Income tax comes after this.
- One-time payments, so no renewals. Refunds and failed payments are not modelled.

## 4. Ads (assumption: the app has none yet)

The app does not have any ads today. The estimate assumes:

- Ads only for free users. Anyone who pays sees none, which is also a reason to pay.
- Banners on study and list screens, a full-screen ad after finishing a practice set (never during a test), and one optional "watch to unlock a hint" video.
- A free user is active 8 days a month, 2 visits a day, and stays about 2 to 3 months before leaving or passing the exam.
- Earnings per 1,000 ads in India (blog figures vary several times over): banner $0.10, full-screen $0.80, rewarded video $1.50. This gives about **₹1.9 per active free user per month**.
- ₹90 to the dollar.

Ads are the larger part of the total at this size, but they are also the least certain part. Halving the ad rate drops the base case from ₹76,000 to ₹48,000. Doubling it raises it to ₹1.33 lakh.

## 5. What changes the answer

| Change from base | Year-1 total |
|---|---|
| Paying share 1% | ₹64,000 |
| Paying share 8% | ₹1.07 lakh |
| Ads earn half | ₹48,000 |
| Ads earn double | ₹1.33 lakh |
| 3x installs (36,000) | about ₹2.3 lakh |

Installs matter most. Each install is worth about **₹6**. Paid promotion on Google costs more per install than that for most education apps, so growth has to come from free channels.

## 6. Ways to earn more

1. **Widen beyond Uttarakhand.** The app already has SSC, Railways, SSB, CRPF, BSF and Army content in Hindi. Tens of lakhs of Hindi-belt candidates prepare for these every year, which is far more than the Uttarakhand-only market.
2. **Time sales to recruitment notices.** Installs and purchases spike when a notification or exam date is announced. Plan promotions around them.
3. **Test prices.** ₹49 per exam is very low. Try ₹79 or ₹99 for all-access and compare the paying share.
4. **Sell to coaching centres.** One local institute could pay for bulk access for its students.
5. **Add a small ad-free pass** instead of removing ads only on purchase, if ads turn out to annoy users.

## 7. Costs

- Google Play account: one-time $25.
- Firebase free tier covers sign-in, rankings, notices and hosting for the news capsule at this size.
- No server bills. The hourly news capsule runs on your Mac.
- Your time for content updates, support and promotion.
- Before launch: a proper signing key and an app bundle for Play Store, privacy policy, and the Data Safety form (it must mention ads once they are added).

## Sources

- UKPSC PCS 2024 figures: [Indian Masterminds](https://indianmasterminds.com/news/uttarakhand-cm-dhami-appointment-letters-187-ukpsc-pcs-agriculture-candidates-214790/)
- UKSSSC exam cancelled after paper leak: [Free Press Journal](https://www.freepressjournal.in/education/uksssc-exam-2025-uttarakhand-govt-cancels-graduate-level-examination-to-be-held-within-3-months)
- Youth unemployment, PLFS 2023-24: [Drishti IAS](https://www.drishtiias.com/state-pcs-current-affairs/uttarakhand-leads-in-employment-growth)
- Population and youth numbers: [Youth Power](https://youthpower.in/state/uttarakhand)
- 26,500 jobs in 4 years: [Careers360 Hindi](https://hindinews.careers360.com/uttarakhand-cm-dhami-distributes-1456-appointment-letters-says-26500-youth-got-jobs-in-last-4-years/amp)
- Test-prep conversion claims: [Inc42 on Testbook](https://inc42.com/startups/edtech-startup-testbook) and [Vmobify](https://vmobify.com/blog/edtech-app-marketing)
- Ad rates in India: [Froggy Ads](https://froggyads.com/blog/google-admob-cpm) and [Kodular forum report](https://community.kodular.io/t/admob-ecpm-getting-low-by-low-everyday-india-0-22/189851)
