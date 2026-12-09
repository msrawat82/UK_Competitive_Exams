# Daily news capsule

The Current affairs page updates by itself every hour, from 8:01 AM to 11:01 PM (16 times a day). Nobody has to do anything. It has two parts:

1. **Today's headlines**: the important Uttarakhand news of the day, plus a few key national stories.
2. **Daily sections**: *Who's who*, *Landmark events*, *Economy & schemes*, and *Events, pilgrimage & governance*. Headlines refresh every hour. Once a day, on the first run of the day, the job checks the news again and adds anything new at the top; later runs the same day leave these sections as they are. **When there is nothing new, the last items stay.** Each section keeps its newest items (12 landmark events, 8 in the other two). The page shows when it was last checked.

## How it works

```
hourly, this Mac    →   tool/news/capsule.py   →   Firebase Hosting (free)   →   the app
 (scheduled job)         reads news feeds,           capsule.json                 downloads it,
                         ranks, removes noise        https://uttarakhand-         saves a copy for
                                                     exam-news.web.app            offline use
```

1. **Reads** public feeds in Hindi and English: Google News searches, Amar Ujala, Times of India, Hindustan Times, The Hindu and PIB.
2. **Drops** crime, accidents, gossip and party-strategy stories.
3. **Ranks** what is left by exam relevance: governance and schemes, administration and appointments, jobs and education, economy and infrastructure, environment and disaster, culture and yatra, law and courts, awards. A story carried by many publishers ranks higher; the same story under different headlines is merged.
4. **Publishes** one small file (about 25 KB) with the headline, publisher, link and time. The app shows the headline and opens the publisher's page for the full story.

## The daily sections in detail

- **First night:** each section starts from the hand-checked items in `assets/content/current_affairs.json`, so nothing is ever empty. New items push the oldest off the end.
- **Which section a story goes to:** a story reported by 4 or more publishers (law, governance, disaster, economy, culture) is a *Landmark event*. Schemes, compensation, budgets and projects go to *Economy & schemes*. Festivals, pilgrimage (Char Dham), court orders and governance go to *Events, pilgrimage & governance*. Routine news (transfers, recruitment, awards) is left out. At most 3 new items are added to a section per night.
- **Dates:** new items show "12 Nov". The year appears only for earlier years ("27 Jan 2025"). The section headings have no year.
- **Who's who** is treated with extra care, because a wrong name is worse than an old one. A name replaces the current holder only if, in the last 30 days of headlines, it appears next to the office at least 3 times, from at least 2 publishers, in at least 70% of mentions, **and the same name leads again the next night**. Otherwise the last confirmed name stays, marked "checked today". Today the Governor and Chief Minister are confirmed this way. Chief Secretary, DGP, Speaker and Chief Justice appear automatically if the news names them clearly enough; today it does not, so they are not listed rather than guessed.
- **Names are not translated.** A new office holder is shown in English letters in the Hindi page unless the name is one the app already knows in Hindi.
- Items taken from news are checked again every night against the current rules, so a rule added later also removes what an older rule let in. Hand-checked items are never removed.
- `./dev.sh news --reset-sections` starts the sections again from the hand-checked items.

## What you get, and what you do not

- Headlines are shown in the language of the publisher. **Nothing is translated**, because a wrong translation in an exam app is worse than none. If a language has too few headlines on a day, the other language fills in and the page says so.
- **No quiz is made from the news automatically.** A machine-made question can have a wrong answer. The quiz button at the bottom is still the hand-written quiz; its questions name their dates (for example "took charge in October 2026"), so they stay true when the lists change.
- The daily sections show news headlines, not polished notes. They are not fact-checked.
- Headlines are collected automatically and are **not fact-checked**. The page says this and tells readers to confirm facts in an official source.
- Only headlines and links are kept, never the article text.

## Commands

```bash
./dev.sh news                       # build and publish today's capsule now
./dev.sh news-schedule status       # is the hourly job installed? last log lines
./dev.sh news-schedule install      # (re)install the hourly job
./dev.sh news-schedule remove       # stop the hourly job
python3 tool/news/capsule.py        # build only; look at news_site/capsule.json
python3 -m unittest discover -s tool/news -v    # tests for the builder and the daily sections
```

The log is `~/Library/Logs/exam-saathi-news.log`.

## Good to know

- **The Mac must be on.** The job runs on this Mac. If it is asleep at a slot, macOS runs the job when it wakes. Overnight (11:01 PM to 8:01 AM) nothing runs, so the app shows the 11:01 PM capsule until 8:01 AM. If the Mac is off for days, the app keeps showing the last capsule and says how old it is.
- **If you rename or move the project folder**, run `./dev.sh news-schedule install` again.
- **Sign-in:** publishing uses the Firebase sign-in already on this Mac. If Google ever asks you to sign in again, run `XDG_CONFIG_HOME=~/development/.config firebase login` once.
- **If the job stops**, the device test `./dev.sh integration` fails after the capsule is 3 days old.
- **For a job that does not depend on this Mac**, the same script can run on a free GitHub Actions schedule or a Firebase Cloud Function (needs the paid Blaze plan). This needs a one-time account setup.
- **Sources and rights:** only short headlines with the publisher's name and a link are used, which is the usual way news is listed. If you ever receive a complaint from a publisher, remove its feed from `FEEDS` in `tool/news/capsule.py`.
- To change what counts as important, edit `CATEGORIES`, `NOISE_RE` and the other lists at the top of `tool/news/capsule.py`, then run the tests.
