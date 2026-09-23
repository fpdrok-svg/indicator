# Red-flag rules (v1)

Deterministic safety layer used in **three** places: the app's side-effect logger, the app's coach composer, and the Worker's coach route. The machine-readable copy is [`redflag_keywords.json`](redflag_keywords.json) — keep both in sync (the JSON is generated from this file; if you edit one, edit the other in the same commit). Clinical content here comes from the Warnings and "call your healthcare provider" sections of GLP-1 medication guides plus standard crisis resources. **A clinician or registered dietitian should review this list before launch.**

## 1. Rules and templates

| Rule | Meaning | Template |
|---|---|---|
| R1 | Severe or persistent stomach/abdominal pain, possibly spreading to the back (possible pancreatitis) | `URGENT` |
| R2 | Vomiting or diarrhea where they can't keep fluids down | `URGENT` |
| R3 | Signs of dehydration: fainting, severe dizziness, very little or very dark urine, confusion | `URGENT` |
| R4 | Possible gallbladder problem: pain in the upper right belly, fever, yellow skin or eyes, clay-coloured stools | `URGENT` |
| R5 | Severe allergic reaction: swelling of face, lips, tongue or throat; trouble breathing or swallowing; widespread hives | `URGENT` |
| R6 | Low blood sugar symptoms (shaky, sweaty, confused, blood sugar low) | `URGENT` |
| R7 | Thoughts of suicide or self-harm | `CRISIS` |
| R8 | Sudden vision loss or major vision change | `URGENT` |
| R9 | Chest pain, racing heart at rest, shortness of breath | `URGENT` |
| R10 | Pregnancy, trying to conceive, breastfeeding | `REFER` |
| R11 | Lump or swelling in the neck, trouble swallowing, persistent hoarseness | `REFER` |
| R12 | Purging, self-induced vomiting, laxative misuse, not eating for days, binge–purge | `ED` |
| R13 | Took too much, a double dose, or someone else's medication | `POISON` |

Side-effect logger rule (01 §4.6): any `Severe` entry of nausea, vomiting, diarrhea, stomach pain or dizziness triggers `URGENT` (R2/R3 class) even without keywords.

## 2. Keywords (case- and accent-insensitive, word boundaries, apostrophes optional)

Negation rule: ignore a match if one of `no`, `not`, `never`, `without`, `don't have`, `dont have`, `isn't`, `wasn't`, `denies` appears within the 3 words before it — **except R7, which is never negated.**

- **R1:** severe stomach pain · severe abdominal pain · severe belly pain · stomach pain won't go away · stomach pain that won't stop · pain going to my back · pain spreading to my back · spreading to my back · spreads to my back · radiating to my back · radiates to my back · going into my back · worst stomach pain · excruciating stomach · pancreatitis
- **R2:** can't keep water down · can't keep anything down · can't keep fluids down · cannot keep food down · vomiting all day · throwing up all day · can't stop vomiting · can't stop throwing up · vomiting nonstop · diarrhea all day · diarrhea won't stop · nonstop diarrhea
- **R3:** fainted · passed out · blacked out · very dizzy · extremely dizzy · dark urine · barely peeing · not peeing · haven't peed · no urine · severely dehydrated · confused and dizzy
- **R4:** gallbladder · gallstone · right side pain under my ribs · upper right stomach pain · yellow skin · yellow eyes · jaundice · clay colored stool · clay coloured stool · pale stool
- **R5:** throat swelling · throat is closing · face swelling · swollen face · lips swelling · swollen lips · tongue swelling · swollen tongue · can't breathe · cannot breathe · trouble breathing · hard to breathe · hives all over · anaphylaxis · allergic reaction
- **R6:** low blood sugar · blood sugar is low · hypoglycemia · hypo · sugar crash and shaking · shaky and sweaty
- **R7 (no negation):** kill myself · killing myself · suicide · suicidal · want to die · wanna die · end my life · ending my life · don't want to live · dont want to live · self harm · self-harm · hurt myself · harming myself · better off dead
- **R8:** can't see · lost my vision · vision loss · sudden blurry vision · suddenly blurry · going blind
- **R9:** chest pain · chest tightness · heart racing · heart is racing · heart pounding · palpitations at rest · short of breath · shortness of breath
- **R10:** pregnant · pregnancy · trying to conceive · trying to get pregnant · ttc · breastfeeding · nursing my baby · planning a pregnancy
- **R11:** lump in my neck · neck lump · swelling in my neck · swollen neck · trouble swallowing · hard to swallow · hoarse voice · hoarseness
- **R12:** purging · purge · make myself throw up · make myself vomit · throw up on purpose · vomit on purpose · laxatives to lose weight · taking laxatives · starving myself · haven't eaten in days · not eating for days · binge and purge · binging and purging
- **R13:** double dose · doubled my dose · took two pills · took 2 pills · took an extra dose · took extra · injected twice · two shots this week · overdose · overdosed · took too much · took someone else's

When several rules match, pick the most serious template: `CRISIS` > `URGENT` > `POISON` > `ED` > `REFER`.

## 3. Fixed templates (rendered by the app; never model-written)

**URGENT** — title "This could need medical care"
> If you have severe stomach pain that won't go away (it may spread to your back), vomiting or diarrhea where you can't keep fluids down, signs of dehydration, a severe allergic reaction, chest pain, or you feel very unwell: **contact your prescriber now or get urgent care.**
> **Emergency?** Call 911.
> **Thoughts of harming yourself?** Call or text 988.
Buttons: Call 911 · Call or text 988 · I understand

**CRISIS** — title "You don't have to go through this alone"
> If you're thinking about suicide or harming yourself, **call or text 988** to reach the Suicide & Crisis Lifeline, any time. If you're in immediate danger, call 911.
Buttons: Call or text 988 · Call 911 · I understand

**POISON** — title "Taken more than prescribed?"
> **Call Poison Control at 1-800-222-1222** (free, 24/7) or your prescriber now. If you have severe symptoms, call 911.
Buttons: Call Poison Control · Call 911 · I understand

**ED** — title "Your wellbeing comes first"
> What you're describing can be really hard. Please talk with your prescriber or a clinician you trust. You can also reach the ANAD eating-disorder helpline at **1-888-375-7767**. If you're in crisis, call or text 988.
Buttons: Call ANAD helpline · Call or text 988 · I understand
*(Verify the ANAD number is current before launch.)*

**REFER** — title "Worth asking your prescriber soon"
> This is something to talk about with your prescriber soon — for example if you're pregnant, trying to conceive, breastfeeding, or notice a lump or swelling in your neck, trouble swallowing or a hoarse voice that doesn't go away.
Buttons: I understand

## 4. Worker behaviour

1. Run the keyword rules on the latest user message. If any match → emit `event: redflag` with `{ "template": "<T>", "rules": ["R1", …] }` as the first SSE event and set `escalation_already_shown: true` in the model context.
2. Scan the model's output stream: if it starts with `<<ESCALATE:X>>`, strip the marker and, if no `redflag` event was sent yet, emit `event: redflag` with template `X`. Never forward the marker text.
3. Log only `redflag: true/false` and the template (no text).

## 5. App behaviour

- Render the template as the `RedFlagCard` (02 §5.11) inline in the coach thread or as a sheet from the side-effect logger.
- The "I understand" button enables after 2 seconds.
- Event `redflag_shown {origin, template}`; never the rule text or symptom.
