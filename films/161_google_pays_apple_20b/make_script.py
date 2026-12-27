"""Writes script.json for 161 from facts.py (every on-screen string comes from there).

    python3 films/161_google_pays_apple_20b/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Why Google Paid Apple $20 Billion in One Year"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$20 billion: what Google paid Apple in 2022,",
             spoken="Twenty billion dollars: what Google paid Apple in twenty twenty-two,",
             hero="frame 0, THE EXCHANGE: a black switchboard at night; WHY DID GOOGLE PAY APPLE on ivory strips, a row "
                  "of neon nixie tubes spelling $20,000,000,000 in full, IN ONE YEAR?; the tubes flare on 'Twenty'",
             typed=J(F.Q_TXT + [F.PAY_FULL, F.HOOK_SUB, F.HOOK_SRC]), gap_after=0.12),
        dict(id=2, text="just to be Safari's default search engine.",
             spoken="just to be Safari's default search engine.",
             hero="down the board: a red cord swings from the SAFARI SEARCH BAR jack and plugs into GOOGLE; a DEFAULT "
                  "strip lights on 'default'; four rival jacks (BING, YAHOO, DUCKDUCKGO, ECOSIA) stay unplugged",
             typed=J([F.J_SAFARI, F.J_GOOGLE] + F.J_RIVALS + [F.DEFAULT_LAB]),
             gap_after=0.3)]),
    ("T02_deal", [
        dict(id=3, text="Search on an iPhone: Safari sends it to Google.",
             spoken="Search on an iPhone: Safari sends it to Google.",
             hero="a spark of light runs along the red cord from SAFARI to GOOGLE; the GOOGLE lamp flashes amber",
             typed="", gap_after=0.3),
        dict(id=4, text="Google pays Apple a share of the ad money.",
             spoken="Google pays Apple a share of the ad money.",
             hero="a tan cord carries amber sparks from GOOGLE to APPLE; REVENUE SHARE lights on 'share'; the court's "
                  "own sentence on a paper slip, with the percentage blacked out",
             typed=J([F.PAY_HEAD, F.PAY_LINE, F.QUOTE_298[0] + " \u2588\u2588 " + F.QUOTE_298[1], F.REDACT_NOTE]),
             gap_after=0.3),
        dict(id=5, text="About $634 every second.",
             spoken="About six hundred thirty-four dollars, every second.",
             hero="$634 lands in nixie tubes on 'six' (unlit tubes before); a small tube meter then counts at $634 a "
                  "second in real time (true scale in time); PER SECOND, 2022 AVERAGE; the division",
             typed=J([F.SEC_FIG, f"PER SECOND {F.MID} {F.PAY_YEAR} AVERAGE", F.SEC_HEAD, F.SEC_MATH]), gap_after=0.35)]),
    ("T03_why", [
        dict(id=6, text="Why so much? People rarely change a default.",
             spoken="Why so much? People rarely change a default.",
             hero="1,000 jewel lamps (1 lamp = 1 iPhone search, 2020) light up in a sweep, all amber",
             typed=J([F.LAMP_HEAD, F.LAMP_KEY]), gap_after=0.25),
        dict(id=7, text="Just 5.1% of iPhone searches went to rivals.",
             spoken="Just five point one percent of iPhone searches went to rivals.",
             hero="51 of the lamps turn white (true scale: 51 of 1,000); 5.1% lands on 'five'; 949 WENT TO GOOGLE",
             typed=J([F.RIVAL_TXT, F.RIVAL_LAB, F.RIVAL_SRC, F.LAMP_G, F.LAMP_R]), gap_after=0.25),
        dict(id=8, text="And every search can show ads.",
             spoken="And every search can show ads.",
             hero="the amber lamps ripple; a strip: EVERY SEARCH: A CHANCE TO SHOW ADS",
             typed=F.ADS_LAB, gap_after=0.4)]),
    ("T04_court", [
        dict(id=9, text="A federal judge in Washington ruled these deals broke antitrust law.",
             spoken="A federal judge in Washington ruled these deals broke antitrust law.",
             hero="a docket card clipped to the board: US DISTRICT COURT, D.C., JUDGE AMIT P. MEHTA, AUG 5, 2024; THE "
                  "EXCLUSIVE DEALS VIOLATED ANTITRUST LAW lands on 'antitrust'; a red lamp lights over the cord",
             typed=J([F.CT_HEAD, F.CT_JUDGE, F.CT_DATE] + F.CT_RULING + [F.CT_NOTE]), gap_after=0.25),
        dict(id=10, text="Google is appealing, saying it prevailed fair and square.",
             spoken="Google is appealing, saying it prevailed fair and square.",
             hero="a second card: GOOGLE HAS APPEALED, its brief's words \u201cprevailed in the marketplace fair and "
                  "square\u201d, D.C. CIRCUIT, PENDING",
             typed=J([F.AP_HEAD] + F.AP_QUOTE + [F.AP_SRC]), gap_after=0.3),
        dict(id=11, text="In 2025, the court let the payments go on, if the deals aren't exclusive.",
             spoken="In twenty twenty-five, the court let the payments go on, if the deals aren't exclusive.",
             hero="two toggle keys: PAYMENTS stays ON, EXCLUSIVE flips OFF on 'exclusive'; the rival jacks light; "
                  "DEALS END AFTER 1 YEAR, APPLE MAY PROMOTE RIVALS; FINAL JUDGMENT, DEC 5, 2025",
             typed=J([F.FJ_HEAD, F.FJ_DATE_TXT, F.KEY_PAY, F.KEY_EXCL, F.KEY_ON, F.KEY_OFF] + F.FJ_RULES),
             gap_after=0.4)]),
    ("T05_lesson", [
        dict(id=12, text="So one setting earned Apple billions.",
             spoken="So one setting earned Apple billions.",
             hero="back to the red cord: a manila tag swings from it: ONE SETTING, $20 BILLION IN 2022",
             typed=J([F.ONE_SETTING, "$20 BILLION IN 2022"]), gap_after=0.25),
        dict(id=13, text="Defaults are worth billions. Check yours,",
             spoken="Defaults are worth billions. Check yours,",
             hero="DEFAULTS: WORTH BILLIONS on a strip; CHECK YOURS in amber; YOUR SEARCH ENGINE, AUTO-RENEWALS, APP "
                  "PERMISSIONS",
             typed=J([F.LESSON_HEAD, F.LESSON_SUB, F.YOURS_TXT]), gap_after=0.12),
        dict(id=14, text="because one default can be worth...",
             spoken="because one default can be worth",
             hero="a whip back up the board to the hook, exactly as at frame 0: the loop into line 1",
             typed="", gap_after=0.0)]),
]

notes = [
    f"$20 billion: what Google paid Apple in 2022: {F.OP_NAME}, {F.OP_DATE:%d %b %Y}, {F.OP_URL}, finding of fact 299 "
    "(p. 107): 'In 2022, Google's revenue share payment to Apple was an estimated $20 billion (worldwide queries).' "
    f"Also {F.BBG_NAME}, updated {F.BBG_DATE:%d %b %Y}, {F.BBG_URL} (newly unsealed court documents). On screen: "
    "$20,000,000,000 in full; 2022 · ESTIMATE, WORLDWIDE · US v. GOOGLE, US DISTRICT COURT, D.C.",
    "just to be Safari's default search engine: the opinion (FOF 294-298) describes the Information Services "
    "Agreement under which Google is the default search engine in Safari; the payment is the revenue share for it. "
    "The other jack names (Bing, Yahoo, DuckDuckGo, Ecosia) are rival search engines a Safari user can pick in "
    "settings; no figure is attached to them.",
    "Search on an iPhone: Safari sends it to Google: the default ('Default' search engine 'will automatically be used "
    "for responding to Search Queries initiated from the Web Browser software, unless the End User selects a different "
    "third-party search service', FOF 294, quoting the ISA).",
    f"Google pays Apple a share of the ad money: FOF 298 (p. 107): 'In return for these default placements, Google pays "
    "Apple [redacted] % of its ad revenue on Safari and Chrome' (the percentage is blacked out in the public opinion; "
    "the film shows the sentence with a black bar, as a recreation of the court's words). The 36% figure in the brief's "
    "leads (second-hand) was dropped: it appears only in the plaintiffs' proposed findings (ECF 839, Feb 2024).",
    f"About $634 every second: $20,000,000,000 / (365 x 86,400 s) = $634.20 a second, said 'about $634' (asserted in "
    "facts.py; 2022 had 365 days). The running meter is an illustration at that average rate (it shows what that rate "
    "pays while the viewer watches), labelled AT THE 2022 RATE.",
    "Why so much? People rarely change a default: the opinion, p. 213: 'Users are free to navigate to Google's rivals "
    "through non-default search access points, but they rarely do.' FOF 65: 'default bias, or the power of defaults'.",
    f"Just 5.1% of iPhone searches went to rivals: the opinion, p. 213: 'In 2020 only 5.1% of all search queries on iOS "
    "devices went to a rival GSE through a non-default access point'; FOF 296 (p. 107): 'Only 5.1% of all searches on "
    "iPhones are conducted on a GSE other than Google.' On screen: 2020 · COURT FINDING. TRUE SCALE: 1,000 lamps, "
    "51 white (5.1%) and 949 amber (asserted).",
    "And every search can show ads: general (search ads appear on results pages; the court found Google holds monopoly "
    "power in general search text advertising). No figure.",
    f"A federal judge in Washington ruled these deals broke antitrust law: {F.OP_NAME}, {F.OP_DATE:%d %b %Y}: 'Google "
    "has violated Section 2 of the Sherman Act by maintaining its monopoly in two product markets in the United States "
    "... through its exclusive distribution agreements' (p. 276); the Apple agreement is one of them. "
    f"{F.M9_24_NAME}, {F.M9_24_DATE:%d %b %Y}, {F.M9_24_URL}.",
    f"Google is appealing, saying it prevailed fair and square: Google's statement on the day ({F.M9_24_NAME}): 'we plan to "
    f"appeal.' Notice of appeal Jan 2026; Google's D.C. Circuit brief, {F.MR_NAME}, {F.MR_DATE:%d %b %Y}, {F.MR_URL}: "
    f"'Google just prevailed in the marketplace fair and square.' {F.DOJ_BRIEF_NAME}, {F.DOJ_BRIEF_DATE:%d %b %Y}, "
    f"{F.DOJ_BRIEF_URL}: cover 'ORAL ARGUMENT NOT YET SCHEDULED', quoting Google's brief ('fair and square', Br. 44). "
    "No decision found as of 27 Dec 2026: on screen PENDING, DEC 2026.",
    f"In 2025, the court let the payments go on, if the deals aren't exclusive: {F.FJ_NAME}, {F.FJ_DATE:%d %b %Y}, "
    f"{F.FJ_URL}, section IV.M: an Apple default deal 'must expire after one year and must expressly permit Apple to "
    "promote any Third-Party General Search Service'; payments are not banned. Remedies ruling of 2 Sep 2025: "
    f"{F.M9_25_NAME}, {F.M9_25_URL}: 'Google gets to keep paying Apple to be the default (albeit not exclusive) search "
    "engine on Safari.' The US government has cross-appealed, asking for a payment ban (brief of 21 Oct 2026; "
    "description only).",
    "So one setting earned Apple billions: the default setting in Safari; $20 billion in 2022 (FOF 299).",
    "Defaults are worth billions. Check yours: the lesson. The examples on screen (search engine, auto-renewals, app "
    "permissions) are general settings, no figures.",
    "because one default can be worth...: the loop line back into line 1 ('Twenty billion dollars').",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
