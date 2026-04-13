# Milestone 1 – Qualitative Evaluation
**Dataset:** Amazon Reviews 2023 – Musical Instruments  
**Corpus size:** 473 documents  
**Methods evaluated:** BM25 and Semantic Search

---

## Query Set

We designed 10 queries spanning three difficulty levels. Easy queries favour
BM25 because they contain exact product-level keywords. Medium queries favour
semantic search because they paraphrase the product concept rather than naming
it directly. Complex queries challenge both methods by combining multiple
constraints (price, skill level, age, use case) that neither system can fully
resolve on its own.

| # | Query | Type |
|---|---|---|
| 1 | acoustic guitar strings | Keyword |
| 2 | digital piano | Keyword |
| 3 | drum sticks beginner | Keyword |
| 4 | instrument for someone who just started music lessons | Semantic |
| 5 | something to keep my guitar in tune | Semantic |
| 6 | practice without disturbing neighbours | Semantic |
| 7 | gear to record music at home | Semantic |
| 8 | best beginner electric guitar for rock under 300 dollars | Complex |
| 9 | gift for my 10 year brother who just started showing interest in music | Complex |
| 10 | portable keyboard that runs on batteries for an outdoor concert | Complex |

---

## Full Results



### Query 1 — "acoustic guitar strings" [KEYWORD]

**BM25 Top 5:**
1. [8.3866] Rating: 3.0 | Elixir Strings 80/20 Bronze Acoustic Guitar Strings w POLYWEB Coating
   > "2 of the strings broke as we attempted to put these on..."
2. [8.0054] Rating: 5.0 | D'Addario EXP42 Coated Phosphor Bronze Acoustic Guitar Strings, Light, 16-56
   > "I purchased a breedlove pursuit concert... these 11-52 are much nicer to play..."
3. [7.3449] Rating: 5.0 | Best Choice Products 30in Kids Acoustic Guitar Beginner Starter Kit
   > "My grandson loves it so much..."
4. [7.1201] Rating: 5.0 | First Act Discovery Acoustic 30" Guitar Beginner Starter Pack
   > "This is a small guitar for kids. It isn't going to be excellent quality..."
5. [7.0149] Rating: 5.0 | Nylon Classical Acoustic Guitar Strings for Beginners to Pro Level Normal Tension (2 Pack)
   > "good quality picks and string. shipped quickly..."

**Semantic Top 5:**
1. [0.6985] Rating: 4.0 | D'Addario Guitar Strings - XL Nickel Electric Guitar Strings - EXL150H
   > "These worked out fine. They're your average guitar strings..."
2. [0.6971] Rating: 5.0 | Ernie Ball Super Slinky Flatwound Bass Guitar Strings, 45-100 Gauge
   > "HUSBAND WAS HAPPY HIS GUITAR IS VERY OLD NEEDED FLAT STRINGS..."
3. [0.6917] Rating: 5.0 | Nylon Classical Acoustic Guitar Strings for Beginners to Pro Level Normal Tension (2 Pack)
   > "good quality picks and string. shipped quickly..."
4. [0.6849] Rating: 5.0 | Ernie Ball Mondo Slinky Nickelwound Electric Guitar Strings 10.5-52 Gauge
   > "I like these strings..."
5. [0.6792] Rating: 5.0 | D'Addario NYXL1149-PW Nickel Wound Electric Guitar Strings, Medium, 11-49 & Pro-Winder
   > "I just got them and very excited to try them out!..."

---

### Query 2 — "digital piano" [KEYWORD]

**BM25 Top 5:**
1. [8.3132] Rating: 5.0 | YAMAHA P71 88-Key Weighted Action Digital Piano with Sustain Pedal and Power Supply
   > "This keyboard is really nice. It plays like a piano and the keys are almost as heavy as a piano..."
2. [7.9062] Rating: 5.0 | Moukey Keyboard Piano, 61 Key Piano Keyboard, Full-Size Electric Piano
   > "I bought this because I have always wanted to learn how to play the piano..."
3. [7.6636] Rating: 5.0 | Yamaha P71 Digital Piano (Amazon Exclusive) Deluxe Bundle with Furniture Stand and Bench
   > "This sounds like a real piano and has made my daughter very happy..."
4. [6.9992] Rating: 5.0 | RockJam 61 Key Touch Display Keyboard Piano Kit with Digital Piano Bench
   > "I was surprised how good the sound is from this RockJam 561 Keyboard..."
5. [6.8243] Rating: 5.0 | Planet Waves PW-MT-01 Metronome
   > "Much preferred this than the one on my digital piano..."

**Semantic Top 5:**
1. [0.6722] Rating: 5.0 | Yamaha P71 Digital Piano (Amazon Exclusive) Deluxe Bundle with Furniture Stand and Bench
   > "This sounds like a real piano and has made my daughter very happy..."
2. [0.6434] Rating: 5.0 | YAMAHA P71 88-Key Weighted Action Digital Piano with Sustain Pedal and Power Supply
   > "This keyboard is really nice. It plays like a piano and the keys are almost as heavy as a piano..."
3. [0.5722] Rating: 5.0 | Starfavor 61 Key Portable Electric Keyboard Electronic Piano Music for Beginners Adults Kids
   > "My son loves this. Great price..."
4. [0.5648] Rating: 5.0 | Planet Waves PW-MT-01 Metronome
   > "Much preferred this than the one on my digital piano..."
5. [0.5623] Rating: 5.0 | Moukey Keyboard Piano, 61 Key Piano Keyboard, Full-Size Electric Piano
   > "I bought this because I have always wanted to learn how to play the piano..."

---

### Query 3 — "drum sticks beginner" [KEYWORD]

**BM25 Top 5:**
1. [12.7816] Rating: 5.0 | Anyuxin Drum Sticks 5A Classic Maple Wood Drumsticks (2 Pair)
   > "Straight sticks for sure unseen, I'm impressed..."
2. [11.3467] Rating: 5.0 | Promark ActiveGrip Drum Sticks - Rebound 7A Drumsticks
   > "These are nice feeling drumsticks, and they do act as advertised and get a little tacky when warm..."
3. [10.4558] Rating: 5.0 | EASTROCK Practice Drum Pad, 11 Inches Double Sided Silent Drum Pad
   > "I am a piano student and I am using this drum pad to work on my rhythm..."
4. [10.0963] Rating: 5.0 | Mendini By Cecilio Kids Drum Set - Starter Drums Kit
   > "This is a great drum kit for any young beginner. It's not a professional kit but definitely not a toy..."
5. [9.0616] Rating: 5.0 | Mendini By Cecilio Kids Drum Set - Starter Drums Kit
   > "Great set of drums for kids. My grandson is loving them. Very well made..."

**Semantic Top 5:**
1. [0.6243] Rating: 5.0 | Anyuxin Drum Sticks 5A Classic Maple Wood Drumsticks (2 Pair)
   > "Straight sticks for sure unseen, I'm impressed..."
2. [0.6180] Rating: 5.0 | Promark ActiveGrip Drum Sticks - Rebound 7A Drumsticks
   > "These are nice feeling drumsticks, and they do act as advertised and get a little tacky when warm..."
3. [0.6134] Rating: 5.0 | Amazon Basics 5A Drumsticks - Maple, 1-Pair Pack
   > "For this price point and for a beginner: this is a beautiful set of drumsticks..."
4. [0.6114] Rating: 5.0 | Mendini By Cecilio Kids Drum Set - Starter Drums Kit
   > "This is a great drum kit for any young beginner..."
5. [0.5990] Rating: 5.0 | Eastar Bongo Drums 6" and 7" Congas Drums for Kids Adults Beginners
   > "The kids went nuts and they've held up great..."

---

### Query 4 — "instrument for someone who just started music lessons" [SEMANTIC]

**BM25 Top 5:**
1. [10.7673] Rating: 4.0 | RockJam Acoustic Guitar Superkit Includes Stand, Gig Bag, Tuner, Picks
   > "I am not a guitar expert but I know a good instrument from a bad one..."
2. [9.1552] Rating: 5.0 | LingTing Kalimba 21 keys Thumb Piano Mbira Finger Piano Gift for Kids Adult Beginners
   > "This kalimba is not hollow like other kalimbas. It comes in a case with everything you need to get started..."
3. [7.8246] Rating: 5.0 | RockJam 54 Key Keyboard Piano with Power Supply, Sheet Music Stand
   > "This is good key board for beginners, adults and kids..."
4. [7.5773] Rating: 5.0 | Ernie Ball Super Locks, Nickel (P04600)
   > "Very beautiful locks, although unless you have done this before, I recommend you go to a music store..."
5. [7.3916] Rating: 5.0 | Yamaha P71 Digital Piano (Amazon Exclusive) Deluxe Bundle with Furniture Stand and Bench
   > "This sounds like a real piano and has made my daughter very happy..."

**Semantic Top 5:**
1. [0.5707] Rating: 5.0 | ADM Soprano Ukulele for Beginners 21 Inch Hawaiian Wood Ukelele Kit for Kids Adult Student
   > "Buying the starter pkg. was the best idea ever. Amazon also offers many types of lessons..."
2. [0.5576] Rating: 4.0 | Tenor Ukulele, 26 Inch Left hand Professional Musical Instrument Ukelele for Adults
   > "For a beginner, this is a very good value beginner set. So many lovely add-ons..."
3. [0.5568] Rating: 5.0 | Foraineam 10 Inch Hand Drum Music Percussion Wood Frame Drum with Beater
   > "I am using this with a pre-school class where I teach music once a week..."
4. [0.5534] Rating: 5.0 | Everjoys Kalimba Thumb Piano 17 Keys, Portable Mbira Finger Piano w/Protective Case
   > "Listen I don't have any musical talent, but I love this. The sounds are so pretty and relaxing..."
5. [0.5506] Rating: 4.0 | Mahalo Rainbow Series Soprano Ukulele Starter Pack (Amazon Exclusive)
   > "This is a cute little starter ukulele. It isn't the prettiest ukulele I own, but it is decent and tunes well..."

---

### Query 5 — "something to keep my guitar in tune" [SEMANTIC]

**BM25 Top 5:**
1. [6.3558] Rating: 2.0 | Musician's Gear Hardshell Electric Guitar Case
   > "I ordered one of these and had to send it back because it was damaged and the latches didn't all work..."
2. [6.1911] Rating: 5.0 | Snark SN-5 Tuner for Guitar, Bass and Violin (Black)
   > "these tuners are so great! easy to read as you tune your guitar, mandolin, violin or ukulele!..."
3. [6.1129] Rating: 4.0 | First Act Discovery Ukulele Beginner Starter Pack
   > "My 17 year old daughter enjoys playing her ukulele..."
4. [5.3321] Rating: 5.0 | Top Stage GRACK-1 Acoustic Guitar Stand
   > "This was easy to install and does the job. My husband installed this on my daughter's bedroom wall..."
5. [5.2467] Rating: 4.0 | Maestro by Gibson Electric Guitar Starter Package, Black
   > "My fifteen year old daughter has been wanting a guitar for a while..."

**Semantic Top 5:**
1. [0.6279] Rating: 5.0 | D'Addario Accessories Guitar Tuner - Micro Headstock Tuner
   > "Very small and light compared to at least three other tuners I've owned. Fits on the back of a strat..."
2. [0.6041] Rating: 4.0 | D'Addario Accessories Guitar Tuner - Eclipse Headstock Tuner - Clip On Tuner
   > "I have owned a number of clip on guitar tuners and this one works about as well as the others..."
3. [0.5846] Rating: 5.0 | D'Addario Accessories Guitar Tuner - Eclipse Headstock Tuner - Clip On Tuner
   > "Love it for both guitar and violin. So easy to use, which is great for beginners..."
4. [0.5746] Rating: 5.0 | Snark Guitar Tuner (SNARK8), Black
   > "Clips on and works great..."
5. [0.5204] Rating: 4.0 | Yamaha GCT1 Clip On Tuner
   > "Very easy to use once you figure it out! The instructions are not that great..."

---

### Query 6 — "practice without disturbing neighbours" [SEMANTIC]

**BM25 Top 5:**
1. [7.7222] Rating: 5.0 | COWEEN Pocket Guitar 6 Strings Portable Guitar Practice Gadgets
   > "Sometimes, I like to use my lunchtime to relax my brain, and this is great for me to learn my chords..."
2. [7.1536] Rating: 5.0 | The String Centre Metal Practice Mute Violin
   > "It's not meant to silence the sound completely, it brings the volume down by a lot!..."
3. [5.4384] Rating: 5.0 | Stagg PBH780 Hydraulic Piano Bench with Black Velvet Top
   > "Assembly was easy, but hub did help a lot. The hydraulics are working perfectly..."
4. [4.3156] Rating: 5.0 | MFJ Enterprises Original MFJ-557 Deluxe Morse Code Practice Oscillator
   > "This is a solidly-built straight CW keyer. I've book-learned morse code, but keying morse is another thing..."
5. [4.1635] Rating: 5.0 | EASTROCK Practice Drum Pad, 11 Inches Double Sided Silent Drum Pad
   > "I am a piano student and I am using this drum pad to work on my rhythm..."

**Semantic Top 5:**
1. [0.3688] Rating: 5.0 | The String Centre Metal Practice Mute Violin
   > "It's not meant to silence the sound completely, it brings the volume down by a lot!..."
2. [0.1932] Rating: 3.0 | Fretless Finger Guides 4/4 Beginner Violin Finger Guide
   > "I wouldn't call it a complete waste of money, because it is pretty awesome that it does not stick..."
3. [0.1886] Rating: 5.0 | ANETAOISE Voice Amplifier Microphone Headset, 2200 mAh Rechargeable
   > "I love how compact this amp is, yet has such great sound..."
4. [0.1835] Rating: 5.0 | Hotec Karaoke Machine for Adults and Kids PA Speaker with Two Wireless Microphones
   > "Welcome to the 80s my friends!! I've always tried to explain to my kiddos what a boom box is..."
5. [0.1773] Rating: 5.0 | PIXEL UHF Wireless Lavalier Microphone System with 1 Receiver, 2 Transmitters
   > "This wireless mic set is ideal for use outside. It has a super long range of 164 feet..."

---

### Query 7 — "gear to record music at home" [SEMANTIC]

**BM25 Top 5:**
1. [8.7572] Rating: 5.0 | Microphone Wireless Karaoke, Portable Microphone Bluetooth and Double Speaker
   > "Omg I wanted to keep this for myself lol, the sound and echo affect was so much fun..."
2. [7.0889] Rating: 5.0 | kwmobile Carbon Fiber Stylus Brush - Velvet Anti Static Cleaning Brush for Vinyl Record
   > "I had a gel type stylus cleaner and subsequently read they can damage your records..."
3. [6.6891] Rating: 5.0 | Harmony Audio HA-MICBOOM Pro Live Stage Instrument Mic or Studio Boom Microphone Stand
   > "Great mic stand for the price! Totally happy with this purchase..."
4. [6.3879] Rating: 1.0 | Turntable Mat Slipmat Cork (Diameter: 30cm/11.8in)
   > "Didn't like it, it should be slightly smaller imho..."
5. [5.6328] Rating: 5.0 | Veluxio Clip On Music Stand Light For Reading
   > "My daughter plays the cello, but the designated practice room in our home does not have overhead lighting..."

**Semantic Top 5:**
1. [0.5072] Rating: 4.0 | Line 6 JM4 Looper
   > "Consumer oriented with lots of cool features but the overall ease of use and sound quality are lacking..."
2. [0.5014] Rating: 4.0 | Line 6 Pocket POD
   > "I wanted a portable headphone amp but bought this instead because it was only a few bucks more..."
3. [0.4969] Rating: 5.0 | Singing Machine Karaoke Machine for Kids and Adults with Wired Microphone
   > "Plug and play easy kids love it. We have karaoke nights and video tape..."
4. [0.4893] Rating: 5.0 | TONOR XLR Condenser Microphone Kit with Adjustable Mic Suspension Scissor Arm
   > "I will be 100% honest I thought it would be total trash but it's not bad for a beginner setup, recorded well on audacity..."
5. [0.4807] Rating: 5.0 | TZ Stellar X2 Vintage Large-Diaphragm Cardioid Condenser XLR Microphone
   > "It seems like everyone is starting a podcast these days. If you want high quality sound, you need high quality equipment..."

---

### Query 8 — "best beginner electric guitar for rock under 300 dollars" [COMPLEX]

**BM25 Top 5:**
1. [11.5753] Rating: 5.0 | Best Choice Products 30in Kids Acoustic Guitar Beginner Starter Kit
   > "My grandson loves it so much..."
2. [9.1564] Rating: 1.0 | Moog SR Case Matriarch Synthesizer Case
   > "Moog needs to get over themselves. $300 for a small soft case????..."
3. [8.5070] Rating: 5.0 | Powered By Rock Guitar Cable - 10 ft Instrument Cable for Electric Guitars
   > "I've purchased 2 of these but have only gotten around to using one of them so far..."
4. [7.1594] Rating: 5.0 | Best Choice Products 22-Fret Full Size Acoustic Electric Bass Guitar
   > "Fantastic for tween teen or adult. Everyone likes it..."
5. [6.4293] Rating: 5.0 | First Act Discovery Acoustic 30" Guitar Beginner Starter Pack
   > "This is a small guitar for kids. It isn't going to be excellent quality..."

**Semantic Top 5:**
1. [0.6756] Rating: 5.0 | Best Choice Products 30in Kids Acoustic Guitar Beginner Starter Kit
   > "My grandson loves it so much..."
2. [0.6429] Rating: 4.0 | RockJam Acoustic Guitar Superkit Includes Stand, Gig Bag, Tuner, Picks
   > "I am not a guitar expert but I know a good instrument from a bad one..."
3. [0.6286] Rating: 5.0 | ARTALL 41 Inch Handcrafted Acoustic Cutaway Guitar Beginner Kit
   > "This is a great guitar for the price! Awesome beginner guitar. Lightweight with a nice matte finish..."
4. [0.6216] Rating: 3.0 | Squier by Fender "Mini" Strat Beginner Electric Guitar, Rosewood Fingerboard - Torino Red
   > "I've been playing over 30 years and got one of these for my 7-year-old because he wants to play guitar..."
5. [0.6056] Rating: 3.0 | Cordoba Guitars Coco x Cordoba Guitar Disney/Pixar Acoustic Guitar
   > "The guitar stayed in tune through many playing sessions so far while only needing slight adjustments..."

---

### Query 9 — "gift for my 10 year brother who just started showing interest in music" [COMPLEX]

**BM25 Top 5:**
1. [8.5759] Rating: 5.0 | Microphone Wireless Karaoke, Portable Microphone Bluetooth and Double Speaker
   > "Omg I wanted to keep this for myself lol, the sound and echo affect was so much fun..."
2. [8.5675] Rating: 1.0 | Kootek Music Stand Light, Clip On Piano Lights 10 LED Adjustable Neck
   > "I had the product for a year or two and it worked great. Then, it quit working..."
3. [8.1255] Rating: 5.0 | LingTing Kalimba 21 keys Thumb Piano Mbira Finger Piano Gift for Kids Adult Beginners
   > "This kalimba is not hollow like other kalimbas. It comes in a case with everything you need to get started..."
4. [7.6076] Rating: 5.0 | Guitar Picks & Guitar Pick Holder Easy to Paste on the Guitar
   > "This was a Christmas gift for my favorite uncle he loved it..."
5. [6.8735] Rating: 4.0 | Maestro by Gibson Electric Guitar Starter Package, Black
   > "My fifteen year old daughter has been wanting a guitar for a while..."

**Semantic Top 5:**
1. [0.4807] Rating: 5.0 | BlueFire 4 in 1 Karaoke Wireless Microphone with LED Lights, Portable Microphone for Kids
   > "Daughter - grandson (2) played with it - so cool!..."
2. [0.4805] Rating: 5.0 | Melogale Kalimba Portable Mini 8 Key Thumb Piano Marimba Mbira Kisanji
   > "Super cute, came with a cord as well. Beautiful sound!..."
3. [0.4790] Rating: 4.0 | Singing Machine Kid's SMK250BG Mood LED Glowing Bluetooth Sing-Along Speaker
   > "Easy to pair with iphone and stream youtube songs. Grandkids (3,7,9) like it..."
4. [0.4765] Rating: 5.0 | Microphone Wireless Karaoke, Portable Microphone Bluetooth and Double Speaker
   > "Omg I wanted to keep this for myself lol, the sound and echo affect was so much fun..."
5. [0.4715] Rating: 5.0 | Guitar Picks - 20Pack Celluloid and Felt Picks for Guitar Bass Ukulele
   > "Gave to son-in-law in his xmas stocking... he obviously is a musician..."

---

### Query 10 — "portable keyboard that runs on batteries for an outdoor concert" [COMPLEX]

**BM25 Top 5:**
1. [7.5127] Rating: 4.0 | Casio CTK-3500 61-Key Touch Sensitive Portable Keyboard with Power Supply
   > "I purchased a cheap, no name brand keyboard for my teenager a year ago..."
2. [7.3691] Rating: 5.0 | 61 Key Keyboard Gig Bag Case, Portable Electric Keyboard Piano Waterproof 600D Oxford Cloth
   > "Seems to work for the recipient..."
3. [7.3256] Rating: 5.0 | Liquid Stands Keyboard Stand w/ Wheels - Z Style Adjustable & Portable Professional
   > "I purchased this item based on the ratings. I was very pleased with this keyboard stand..."
4. [7.2210] Rating: 5.0 | Hotec Karaoke Machine for Adults and Kids PA Speaker with Two Wireless Microphones
   > "Welcome to the 80s my friends!! I've always tried to explain to my kiddos what a boom box is..."
5. [7.1906] Rating: 5.0 | Microphone Wireless Karaoke, Portable Microphone Bluetooth and Double Speaker
   > "Omg I wanted to keep this for myself lol, the sound and echo affect was so much fun..."

**Semantic Top 5:**
1. [0.5604] Rating: 5.0 | Yamaha MX49 Music Production Synthesizer, Black
   > "This is an awesome keyboard/synthesizer, but there are a few things you should know..."
2. [0.5400] Rating: 5.0 | Casio CTK-3200 61-key Keyboard with Casio Bench, Stage Rocker Stand and Behringer Headphones
   > "great for kids. if you dont want to go super cheap, this is the next tier up with pressure sensitive keys..."
3. [0.5269] Rating: 5.0 | Starfavor 61 Key Portable Electric Keyboard Electronic Piano Music for Beginners Adults Kids
   > "My son loves this. Great price..."
4. [0.5226] Rating: 4.0 | Casio CTK-3500 61-Key Touch Sensitive Portable Keyboard with Power Supply
   > "I purchased a cheap, no name brand keyboard for my teenager a year ago..."
5. [0.5170] Rating: 5.0 | YAMAHA PSR-E263 61-Key Portable Keyboard
   > "About a year ago, I bought my teenage daughter a cheaper, no name keyboard..."

---

## Comparison (5 Selected Queries)

We selected Queries 1, 4, 5, 6, and 8 to compare as we felt that they best illustrate the strengths and failure modes of each method across all three difficulty levels.

---

### Query 1 — "acoustic guitar strings" [KEYWORD]

| | BM25 | Semantic |
|---|---|---|
| Top result | Elixir 80/20 Bronze Acoustic Strings | D'Addario XL Nickel Electric Strings |
| Relevance | High as top 3 are acoustic strings specifically | Medium since it returns guitar strings more broadly |

**Overall Comments:**  
To us it seems pretty evident that BM25 performs better here, which is exactly what we expect for a short,
precise keyword query. The terms "acoustic", "guitar", and "strings" appear directly in the product titles BM25 retrieves, and it rewards that exact match with high scores. Semantic search returns guitar strings more generally including electric and bass since it captures the broader concept of "guitar strings" without distinguishing the specific word "acoustic".

---

### Query 4 — "instrument for someone who just started music lessons" [SEMANTIC]

| | BM25 | Semantic |
|---|---|---|
| Top result | RockJam Acoustic Guitar Superkit  | ADM Soprano Ukulele Beginner Kit |
| Relevance | Medium matches overall | High since all 5 haev beginner friendly reviews and mention starter kits/beginners in product |

**Overall Comments:**  
Semantic search is clearly better here. Its top 5 are a set of beginner-friendly instruments such as ukuleles that genuinely suit someone starting lessons. BM25 matches on instrument and lessons but ranks Ernie Ball Super Locks and Yamaha P71 Digital Piano highly and  because the review .Semantic search encodes the full meaning of "starting music lessons" and maps it to accessible, learner-friendly instruments rather than individual keywords.

---

### Query 5 — "something to keep my guitar in tune" [SEMANTIC]

| | BM25 | Semantic |
|---|---|---|
| Top result | Musician's Gear Hardshell Guitar **Case** (irrelevant) | D'Addario Micro Headstock **Tuner** (highly relevant) |
| Relevance | Low as only 1 of 5 is a tuner | High as all 5 are guitar tuners |

**Overall Comments:**  
This is the strongest example of semantic search outperforming BM25 in the entire evaluation. The query never says the word tuner but they they describe what the product does. BM25 scores the guitar case first because "guitar" appears
in its title, and finds only one tuner in the top 5. The remaining results (a ukulele starter pack, guitar stand, guitar starter package) share the word "guitar" but have nothing to do with tuning. Semantic search correctly maps "keep my guitar in tune" to the concept of a tuner and returns five relevant tuner products. 

---

### Query 6 — "practice without disturbing neighbours" [SEMANTIC]

| | BM25 | Semantic |
|---|---|---|
| Top result | COWEEN Pocket Guitar Practice Gadget (relevant) | The String Centre Metal Practice Mute Violin (relevant) |
| Relevance | Medium — 2 of 5 directly relevant, 3 are noise | Low as only 1 relevant, 2–5 are amplifiers and microphones |


**Overall Comments:**  
This is a surprising result as we'd expected semantic search to win, but BM25 poduces a more useful top-5 list overall. BM25 seems to pick up relevant products because reviews for quiet practice gear naturally contain words like
"practice", "without", and "silent" that match the query. Semantic search understands the general intent (1 is a violin mute which is correct) but then drifts badly, returning voice amplifiers and wireless microphone systems at ranks 2–5. The very low similarity scores (0.17–0.37) also indicate the model was uncertain as when semantic scores are this low no result in the corpus closely matches the query, which is a useful signal that both methods are struggling.

---

### Query 8 — "best beginner electric guitar for rock under 300 dollars" [COMPLEX]

| | BM25 | Semantic |
|---|---|---|
| Top result | Kids acoustic guitar starter kit (acoustic, not electric) | Same kids acoustic guitar starter kit |
| Relevance | Low as no actual standalone electric guitar in top 5 | Low as one electric guitar at 4 |

**Overall Comments:**  
Both methods struggle with this query, but for different reasons. BM25 seems to fragment the query and scores high for any document matching "beginner", "guitar", "rock", or "300", this leads to choosing a kids acoustic kit and even
a Moog synthesizer case because a review mentions "300". It has no mechanism to require that all constraints apply simultaneously. Semantic search does slightly better as the Squier Mini Strat at rank 4 is a genuine
beginner electric guitar however it still returns three acoustic guitars before it.
retrieved reviews.

---

## 4.4 Summary of Insights

### Strengths and weaknesses of each method

| Method | Strengths | Weaknesses |
|---|---|---|
| **BM25** | Fast and interpretable. It was excellent on short, precise keyword queries where product names or feature words appear verbatim. It works well when the user already knows what the product is called. | Breaks down on paraphrased or indirect queries. Cannot infer from similar infor "tuner" vs "tune", and is susceptible to false matches where a query term appears in an unrelated review. |
| **Semantic Search** | Handles paraphrase and concept queries well and is robust to vocabulary mismatch between query and document. Encodes full query meaning as a single vector which is useful when no single keyword captures the intent. Produces a more diverse and instrument-appropriate result set for open-ended queries. | Always returns top-k regardless of actual relevance even when low scores give no indication of poor coverage. It Cannot enforce multiple simultaneous constraints. |

### Query types that were challenging for both methods

- **Multi-constraint queries** (Queries 8, 10): when a query specifies instrument type, skill level, genre, and price together, neither method can require that all constraints are satisfied simultaneously. BM25 rewards any match and semantic search compresses all constraints into one vector and loses precision on individual requirements.
- **Price-constrained queries** (Query 8: "under 300 dollars"): price is absent from most review text and missing for 37% of products in our corpus. Neither method can filter by price at retrieval time.

### Where more advanced methods would help:

- **Reranking**: this akes a query and a single document as joint input, scoring them together rather than independently. This would meaningfully improve Queries 8 and 10, where the correct document exists somewhere in the top-20 pool but is not ranked first because of individual constraint matching being imprecise.
- **RAG (Retrieval-Augmented Generation)**: an LLM reading the top-k retrieved reviews could synthesise a direct answer better this would directly address Queries 8, 9, and 10, where the user wants a reasoned recommendation rather than a ranked list of documents.