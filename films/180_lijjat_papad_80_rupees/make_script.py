"""Writes script.json for 180 from facts.py (every on-screen string comes from there).

    python3 films/180_lijjat_papad_80_rupees/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Lijjat Papad Started With \u20b980. Seven Women Built It"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join
RS = F.RS

takes = [
    ("T01_hook", [
        dict(id=1, text=f"{RS}{F.SEED_RS}. That's all seven women borrowed in {F.YEAR0} to start Lijjat Papad.",
             spoken="Eighty rupees. That's all seven women borrowed in nineteen fifty-nine to start Lijjat Pah-pud.",
             hero="frame 0, THE DRYING COTS: a polished red-oxide floor in late sun; \u20b980 poured in turmeric powder, "
                  "ringed by seven sun-dried papads (one per founder); BORROWED BY 7 WOMEN \u00b7 1959 and the question "
                  "HOW DID IT GROW TO \u20b91,600 CRORE A YEAR? in white rice-flour lettering",
             typed=J([F.A_KICK, F.A_BIG, F.A_SUB, F.A_Q1, F.A_Q2, F.A_Q_NOTE]), gap_after=0.3)]),
    ("T02_start", [
        dict(id=2, text=f"On March {F.FOUND_DAY}, they met on their building's terrace in Mumbai.",
             spoken="On March fifteenth, they met on their building's terrace in Mumbai.",
             hero="down the floor: 15 MARCH 1959 lands on 'fifteenth'; a rolling board and pin, flour dust; THE TERRACE "
                  "OF THEIR BUILDING / GIRGAUM, MUMBAI",
             typed=J([F.B_DATE, F.B_T1, F.B_T2]), gap_after=0.25),
        dict(id=3, text=f"First batch: {F.FIRST_PACKETS} packets of papad.",
             spoken="First batch: four packets of pah-pud.",
             hero="four paper packets of papad, tied with cotton string, set down one by one; 4 lands on 'four'",
             typed=J([F.C_HEAD, F.C_N, F.C_N_SUB]), gap_after=0.25),
        dict(id=4, text=f"First-year sales: just over {F.C_SALES}.",
             spoken="First-year sales: just over six thousand rupees.",
             hero="JUST OVER \u20b96,000 lands on 'six'; SALES IN THE FIRST YEAR \u00b7 1959",
             typed=J([F.C_SALES_PRE, F.C_SALES, F.C_SALES_SUB, F.C_SRC]), gap_after=0.4)]),
    ("T03_rules", [
        dict(id=5, text="They took no donations. Every woman who joined became a co-owner.",
             spoken="They took no donations. Every woman who joined became a co-owner.",
             hero="NO DONATIONS poured in flour; then EVERY MEMBER / A CO-OWNER with a ring of papads closing round it",
             typed=J([F.D_T1, F.D_T2, F.D_T3, F.D_SRC1]), gap_after=0.25),
        dict(id=6, text="Only someone who can roll papads can become its president.",
             spoken="Only someone who can roll pah-puds can become its president.",
             hero="a rolling pin rolls a papad out on its board; the president's own words to AFP in flour",
             typed=J([F.D_Q1 + " " + F.D_Q2 + " " + F.D_Q3, F.D_QSRC]), gap_after=0.25),
        dict(id=7, text="If the salt is off, the whole batch is destroyed.",
             spoken="If the salt is off, the whole batch is destroyed.",
             hero="a lot of papads on a muslin sheet: SALT OFF? then a turmeric cross, the lot crumbles: THE WHOLE LOT: "
                  "DESTROYED",
             typed=J([F.E_HEAD, F.E_T1, F.E_T2, F.E_T3, F.E_SRC]), gap_after=0.4)]),
    ("T04_scale", [
        dict(id=8, text=f"Yearly sales were reported at over {RS}{F.inr(F.SALES_CR)} crore.",
             spoken="Yearly sales were reported at over sixteen hundred crore rupees.",
             hero="\u20b91,600 CRORE+ lands on 'sixteen' (a dashed blank before it); YEARLY SALES \u00b7 REPORTED FOR "
                  "2019",
             typed=J([F.G_SUB, F.G_BIG, F.G_REP, F.G_SRC, F.G_FROM]), gap_after=0.3),
        dict(id=9, text=f"By {F.MEMBERS_YEAR}, the seven had grown to {F.inr(F.MEMBERS)} women.",
             spoken="By twenty twenty-one, the seven had grown to forty-five thousand women.",
             hero="TRUE SCALE, 1 papad = 1 woman: close on seven papads on a muslin sheet (THE 7 OF 1959), the camera "
                  "rises over fifteen charpais of drying papads, 45,000 of them; 45,000 WOMEN IN 2021 on 'forty-five'",
             typed=J([F.F_SEVEN, F.F_KEY, F.F_N, F.F_N_SUB, F.F_N_SUB2, F.F_SRC]), gap_after=0.3),
        dict(id=10, text="That year, co-founder Jaswantiben Popat received the Padma Shri.",
             spoken="That year, co-founder Jaswantiben Popat received the Padma Shri.",
             hero="PADMA SHRI \u00b7 2021, JASWANTIBEN JAMNADAS POPAT, CO-FOUNDER \u00b7 TRADE AND INDUSTRY, in flour",
             typed=J([F.H_BIG, F.H_YEAR, F.H_NAME, F.H_SUB, F.H_SRC]), gap_after=0.4)]),
    ("T05_lesson", [
        dict(id=11, text="The lesson: tiny capital can scale, with strict quality and shared ownership.",
             spoken="The lesson: tiny capital can scale, with strict quality and shared ownership.",
             hero="THE LESSON: TINY CAPITAL / CAN SCALE / + STRICT QUALITY / + SHARED OWNERSHIP, poured in "
                  "flour; NOT FINANCIAL ADVICE",
             typed=J([F.I_HEAD, F.I_T1, F.I_T2, F.I_T3, F.I_T4, F.I_NOTE]), gap_after=0.25),
        dict(id=12, text="And it all began with just...",
             spoken="And it all began with just...",
             hero="the camera glides back across the floor to the frame-0 ring (\u20b980): the loop into line 1",
             typed="", gap_after=0.0)]),
]

WIPO = f"{F.WIPO_NAME} ({F.WIPO_PUB}): {F.WIPO_URL}"
AFP = f"{F.AFP_NAME} ({F.AFP_PUB}): {F.AFP_URL}"
AJ = f"{F.AJ_NAME} ({F.AJ_PUB}): {F.AJ_URL}"
FE = f"{F.FE_NAME} ({F.FE_PUB}): {F.FE_URL}"
TBI = f"{F.TBI_NAME} ({F.TBI_PUB}): {F.TBI_URL}"
PIB = f"{F.PIB_NAME} ({F.PIB_PUB}): {F.PIB_URL}"
notes = [
    f"Rs 80 borrowed by seven women in 1959 to start what became Lijjat Papad: {WIPO} ('created in 1959 by seven ... "
    f"women neighbors'; they borrowed '80 rupees'); {AJ} ('came together in 1959 with a borrowed capital of Rs 80'); "
    f"{AFP} ('founded by seven women ... in 1959 with seed capital of 80 rupees'). The hook question's Rs 1,600 crore "
    f"is the REPORTED 2019 figure of line 8 (labelled on screen). lijjat.com (the lead) answered 509 Bandwidth Limit "
    f"Exceeded on 29 Dec 2026 and was not opened.",
    f"On 15 March 1959 they met on their building's terrace in Mumbai: {FE} ('They convened on the terrace of their "
    f"building on March 15, 1959'). Girgaum, Mumbai: {AJ} ('Lohana Niwas, an old residential building in Mumbai's "
    f"Girgaum area'). AFP: 'gathered on a Mumbai rooftop'.",
    f"First batch: four packets of papad: {WIPO} ('Their initial output was four packets of papad'); {AFP} ('to "
    f"prepare four packets of papads'); {FE} ('four packs of papads').",
    f"First-year sales just over Rs 6,000: {AFP} ('annual sales in 1959 amounting to just over 6,000 rupees'); {TBI} "
    f"('The annual sales came up to Rs 6,000 ... back in 1959'). Shown as JUST OVER Rs 6,000 (1959).",
    f"They took no donations: {FE} ('resolved from the start that they would not ask anyone for money or assistance, "
    f"even if the group suffered losses'); {AJ} ('Lijjat also does not accept donations'). Every woman who joined "
    f"became a co-owner: {WIPO} (each member 'considered an equal and a co-owner of the cooperative'); {AFP} ('a job "
    f"for life as \"co-owners\"').",
    f"Only someone who can roll papads can become its president: {AFP}, Lijjat president Swati Ravindra Paradkar: 'We "
    f"believe that only someone who can roll out papads can become president.' Quoted on screen with her name, AFP, "
    f"2021.",
    f"If the salt is off, the whole batch is destroyed: {AJ}, vice president Pratibha Sawant: 'We get papads for "
    f"testing from all centres everyday and if we find any deviation from our quality, for example, if the salt is "
    f"less or more we immediately intimate that particular centre to destroy the entire lot'. Also {WIPO}: samples and "
    f"batches that fail standards are destroyed. On screen: AL JAZEERA, 2013.",
    f"Yearly sales reported at over Rs 1,600 crore (2019): {FE} ('According to a report by Livemint ... an annual "
    f"revenue of more than Rs. 1600 crore in 2019'); {TBI} ('As per a report by Femina, it grew ... to a business "
    f"worth Rs 1,600 crores'). SECOND-HAND (no filing or company figure could be opened): labelled REPORTED FOR 2019 "
    f"on screen and spoken as 'reported'. Rs 1,600 crore = Rs 16 billion (asserted). For scale: WIPO put 2013 turnover "
    f"at about Rs 650 crore (not shown).",
    f"By 2021, the seven had grown to 45,000 women: {AFP} ('The cooperative employs 45,000 women across India, offering them a "
    f"job for life as \"co-owners\"'). WIPO 2013: 'more than 40,000 members'. Shown TRUE SCALE: 45,000 papads, 1 papad "
    f"= 1 woman, on 15 charpais of 75 x 40 (3 x 5 x 75 x 40 = 45,000, asserted). The lead's '45,000 (2019, "
    f"second-hand)' is replaced by AFP's own 2021 report.",
    f"That year (2021), co-founder Jaswantiben Popat received the Padma Shri: {PIB}, Padma Shri list: 'Ms. Jaswantiben "
    f"Jamnadas Popat, Trade and Industry, Maharashtra'. Co-founder (one of the seven): {FE}. Her death in 2023 is not "
    f"used.",
    "The lesson: tiny capital can scale, with strict quality and shared ownership: drawn from lines 1-9 (no new "
    "figure). Not financial advice (on screen).",
    "And it all began with just...: loops into line 1 ('Eighty rupees'). No new figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
