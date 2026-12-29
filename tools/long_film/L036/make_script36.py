"""Writes films/L036_scam_1992/script.json: text / spoken / gap_after of every line (stage 1). Hero / typed are set by
heroes36.py and fact_notes by notes36.py. Once the voice is built, do NOT re-run this (the voice is frozen)."""
import json, os, sys
P = "/home/user/money-channel/films/L036_scam_1992/script.json"
# (text, spoken or None (= text), gap_after)
T = {}
T["T01_two_markets"] = [
 ("On 25 January 1991, the Sensex closed at 956.",
  "On the twenty-fifth of January, nineteen ninety-one, the Sensex closed at nine hundred fifty-six.", 0.45),
 ("On 22 April 1992, it closed at 4,467.",
  "On the twenty-second of April, nineteen ninety-two, it closed at four thousand four hundred sixty-seven.", 0.35),
 ("Almost five times higher, in about fifteen months.", None, 0.7),
 ("The next day, the Times of India reported a shortfall in government securities held by the State Bank of India.", None, 0.5),
 ("By March 1993, the market had lost about 42% of its value.",
  "By March nineteen ninety-three, the market had lost about forty-two percent of its value.", 0.8),
 ("Part of the money behind that rise came from a market most people never see.", None, 0.35),
 ("Every day, it moved fifteen to eighty times as much money as the stock market.", None, 0.6),
 ("An RBI committee later said one kind of paper had become \"a kind of paper money\".",
  "An R B I committee later said one kind of paper had become a kind of paper money.", 0.3),
 ("What was it?", None, 0.6),
 ("And the surprise: India's market regulator already had its legal powers before any of this came out.", None, 0.35),
 ("So what actually fixed it?", None, 1.0),
 ("Start inside the banks, in 1991.", "Start inside the banks, in nineteen ninety-one.", 0.35),
 ("They had to keep 38.5% of their deposits in government securities.",
  "They had to keep thirty-eight point five percent of their deposits in government securities.", 0.3),
 ("And a quarter of every new deposit as cash with the Reserve Bank.", None, 0.35),
 ("By the committee's count, 63.5% of deposits earned no interest, or far below market rates.",
  "By the committee's count, sixty-three and a half percent of deposits earned no interest, or far below market rates.", 0.5),
 ("Banks, and public-sector companies with spare cash, wanted higher returns.", None, 0.6),
 ("Government securities traded in a market of their own: ₹3,000 to ₹4,000 crore a day.",
  "Government securities traded in a market of their own: three thousand to four thousand crore rupees a day.", 0.3),
 ("Shares traded in another: ₹50 to ₹200 crore a day.",
  "Shares traded in another: fifty to two hundred crore rupees a day.", 0.5),
 ("In the first, money cost about 18 to 20% a year.",
  "In the first, money cost about eighteen to twenty percent a year.", 0.3),
 ("In the second, brokers borrowing through badla paid 35 to 40%.",
  "In the second, brokers borrowing through badla paid thirty-five to forty percent.", 0.4),
 ("About double the price, for the same money.", None, 0.6),
 ("Banks lent in their market through ready forwards, also called repos.", None, 0.3),
 ("Two researchers at IIM Ahmedabad explained it in 1992.",
  "Two researchers at I I M Ahmedabad explained it in nineteen ninety-two.", 0.3),
 ("The bank lends against government securities, just as a pawnbroker lends against jewellery.", None, 0.4),
 ("A short loan, usually for a fortnight, with the securities as the bank's safety.", None, 0.6),
 ("In the committee's words, the stage was set", None, 0.15),
 ("for an era of irregular dealings in money disguised as securities transactions.", None, 2.8),
]
T["T02_the_paper"] = [
 ("To cross from one market to the other, the loan had to change shape.", None, 0.5),
 ("The IIM Ahmedabad paper traced three steps.", "The I I M Ahmedabad paper traced three steps.", 0.35),
 ("First, deals were settled through a broker, instead of directly between the two banks.", None, 0.35),
 ("Second, a cheque made out to a bank was credited to the broker's own account.", None, 0.35),
 ("Third, the security itself was dropped.", None, 0.5),
 ("Often, the lender got only a bank receipt, or BR: a promise that the securities were held for it.",
  "Often, the lender got only a bank receipt, or B R: a promise that the securities were held for it.", 0.5),
 ("The researchers called it something like an IOU: \"I owe you securities\".",
  "The researchers called it something like an I O U: I owe you securities.", 0.5),
 ("By their estimate, fake receipts made up a little more than half of the total.", None, 0.6),
 ("The RBI's Janakiraman Committee described what the receipts became.",
  "The R B I's Janakiraman Committee described what the receipts became.", 0.3),
 ("Receipts with no securities behind them, it wrote, created a kind of paper money.", None, 0.35),
 ("It circulated from bank to bank, like a stage army of soldiers.", None, 0.4),
 ("The same few soldiers, marching past again and again, to look like many.", None, 0.6),
 ("One small co-operative bank had less than ₹10 crore of assets.",
  "One small co-operative bank had less than ten crore rupees of assets.", 0.35),
 ("One large bank held its receipts and transfer forms for ₹576 crore.",
  "One large bank held its receipts and transfer forms for five hundred seventy-six crore rupees.", 0.35),
 ("More than fifty-seven times the small bank's total assets.", None, 0.6),
 ("Four foreign banks, with about 3% of deposits, were party to about two-thirds of the deals.",
  "Four foreign banks, with about three percent of deposits, were party to about two-thirds of the deals.", 0.5),
 ("And that bank money was looking for somewhere to go.", None, 2.8),
]
T["T03_the_boom"] = [
 ("In March 1991, shares on the Bombay Stock Exchange were worth ₹90,836 crore in all.",
  "In March nineteen ninety-one, shares on the Bombay Stock Exchange were worth ninety thousand eight hundred thirty-six crore rupees in all.", 0.4),
 ("Over the next year, the Sensex kept climbing.", None, 0.3),
 ("By January 1992, its monthly average was above 2,000.",
  "By January nineteen ninety-two, its monthly average was above two thousand.", 0.3),
 ("In March, it averaged 3,487. In April, 4,131.",
  "In March, it averaged three thousand four hundred eighty-seven. In April, four thousand one hundred thirty-one.", 0.5),
 ("By March 1992, the market was worth ₹3,23,363 crore: about three and a half times as much.",
  "By March nineteen ninety-two, the market was worth three lakh twenty-three thousand three hundred sixty-three crore rupees: about three and a half times as much.", 0.6),
 ("Everyone who held shares felt richer, including people who knew nothing about receipts.", None, 0.6),
 ("The committee later traced part of the money.", None, 0.3),
 ("In brokers' accounts at six banks, over ₹433 crore had gone into shares, debentures and mutual-fund units.",
  "In brokers' accounts at six banks, over four hundred thirty-three crore rupees had gone into shares, debentures and mutual fund units.", 0.5),
 ("At the State Bank of India, monthly securities deals grew nearly ninefold in under a year.", None, 0.35),
 ("More than a third of its government-securities deals that year, by value, were booked through one broker.", None, 0.6),
 ("Then the Reserve Bank asked it for a list of what it held.", None, 2.8),
]
T["T04_the_break"] = [
 ("The RBI had been looking into some banks' securities deals since January 1992.",
  "The R B I had been looking into some banks' securities deals since January nineteen ninety-two.", 0.35),
 ("On 2 April, it asked the State Bank of India for its investment statement.",
  "On the second of April, it asked the State Bank of India for its investment statement.", 0.3),
 ("SBI could give only January's.", "S B I could give only January's.", 0.5),
 ("The inquiry found a shortfall of ₹649 crore in its investments.",
  "The inquiry found a shortfall of six hundred forty-nine crore rupees in its investments.", 0.5),
 ("Within two weeks, about ₹623 crore was paid back.",
  "Within two weeks, about six hundred twenty-three crore rupees was paid back.", 0.35),
 ("But nearly ₹490 crore of it, the committee found, traced back to seven cheques drawn by another bank: the National Housing Bank.",
  "But nearly four hundred ninety crore rupees of it, the committee found, traced back to seven cheques drawn by another bank: the National Housing Bank.", 0.5),
 ("One hole had been filled by opening another.", None, 0.5),
 ("The committee compared it to a game of musical chairs.", None, 0.3),
 ("The hole moved from bank to bank, and was detected only when the music stopped.", None, 0.6),
 ("On 23 April 1992, the newspaper report appeared. A week later, the RBI set up the committee.",
  "On the twenty-third of April, nineteen ninety-two, the newspaper report appeared. A week later, the R B I set up the committee.", 0.5),
 ("Then the market fell.", None, 0.5),
 ("Over the next fifteen months, the Sensex's monthly average fell about 47%.",
  "Over the next fifteen months, the Sensex's monthly average fell about forty-seven percent.", 0.35),
 ("The committee later put the banks' problem exposure at over ₹3,500 crore: about 1% of the market's value.",
  "The committee later put the banks' problem exposure at over three thousand five hundred crore rupees: about one percent of the market's value.", 0.5),
 ("In 1992, the IIM Ahmedabad researchers argued that this money alone could not have caused so big a fall.",
  "In nineteen ninety-two, the I I M Ahmedabad researchers argued that this money alone could not have caused so big a fall.", 0.3),
 ("They pointed instead to panic over so-called tainted shares, under the new Special Court ordinance.", None, 0.5),
 ("And ordinary investors who lost money had done nothing wrong.", None, 0.6),
 ("So what exactly did the inquiries find?", None, 2.8),
]
T["T05_what_was_found"] = [
 ("In May 1992, the committee found a systematic diversion of funds from the banking system to the individual accounts of certain brokers.",
  "In May nineteen ninety-two, the committee found a systematic diversion of funds from the banking system to the individual accounts of certain brokers.", 0.5),
 ("In July 1992, it put the total problem exposure at ₹3,542.79 crore.",
  "In July nineteen ninety-two, it put the total problem exposure at about three thousand five hundred forty-three crore rupees.", 0.35),
 ("That is bank money paid out with nothing real held in return.", None, 0.3),
 ("Not anyone's profit, and not the drop in share prices.", None, 0.35),
 ("About $1.2 billion at the time.", "About one point two billion dollars at the time.", 0.6),
 ("In August 1992, a Special Court law followed, for offences in these securities deals.",
  "In August nineteen ninety-two, a Special Court law followed, for offences in these securities deals.", 0.35),
 ("The CBI filed 32 cases under it.", "The C B I filed thirty-two cases under it.", 0.35),
 ("Why did nobody catch it sooner? The RBI's ledger of these securities was kept by hand.",
  "Why did nobody catch it sooner? The R B I's ledger of these securities was kept by hand.", 0.35),
 ("Compliance with the rules, the committee wrote, was like a motorist's with parking regulations.", None, 0.3),
 ("It was easier to park in a no-parking zone and pay the fine.", None, 0.5),
 ("And the RBI, it said, had no inkling that bank money was going into the stock market.",
  "And the R B I, it said, had no inkling that bank money was going into the stock market.", 0.6),
 ("In September 1999, in a case about ₹39 crore of Maruti Udyog's funds, the Special Court convicted Harshad Mehta.",
  "In September nineteen ninety-nine, in a case about thirty-nine crore rupees of Maruti Udyog's funds, the Special Court convicted Harshad Mehta.", 0.35),
 ("He died on 31 December 2001, while his appeal was still pending.",
  "He died on the thirty-first of December, two thousand one, while his appeal was still pending.", 0.35),
 ("In January 2003, the Supreme Court, by two judges to one, confirmed that conviction.",
  "In January two thousand three, the Supreme Court, by two judges to one, confirmed that conviction.", 0.6),
 ("Punishment came slowly. The plumbing changed faster.", None, 2.8),
]
T["T06_what_changed"] = [
 ("First, the surprise: SEBI, the market regulator, already had its legal powers.", None, 0.3),
 ("Its Act is dated nineteen days before that newspaper report, and took effect from the thirtieth of January.", None, 0.5),
 ("The first fixes came on the banking side.", None, 0.3),
 ("Within two months of the report, following the committee's first recommendations, the RBI barred ready forwards between banks in dated securities.",
  "Within two months of the report, following the committee's first recommendations, the R B I barred ready forwards between banks in dated securities.", 0.35),
 ("Government-securities deals had to go through the RBI's own ledger.",
  "Government securities deals had to go through the R B I's own ledger.", 0.3),
 ("A bank paid only after the transfer form arrived, and a broker could only bring the two sides together.", None, 0.35),
 ("The RBI began computerising that ledger.", "The R B I began computerising that ledger.", 0.3),
 ("And the committee called for a central depository for all the securities banks dealt in.", None, 0.6),
 ("In the years after, the new National Stock Exchange brought screen trading.", None, 0.35),
 ("The RBI's delivery-versus-payment system began moving securities and money together.",
  "The R B I's delivery versus payment system began moving securities and money together.", 0.35),
 ("Then came a clearing corporation, depositories and demat shares, and an end to carry-forward trading.", None, 0.5),
 ("How buying a share works today is the subject of another film on this channel.", None, 0.8),
 ("So what can an ordinary person take from all this?", None, 0.5),
 ("One: a market rising on borrowed or diverted money can fall fast. Ask where the money comes from.", None, 0.4),
 ("Two: paper is only as good as what stands behind it.", None, 0.3),
 ("Settlement, custody and records matter more than tips.", None, 0.4),
 ("Three: check that what you own is really held in your name. Your depository's statement shows it.", None, 0.5),
 ("And honestly: hindsight makes it look obvious.", None, 0.3),
 ("The reforms reduced the risk. They did not remove it.", None, 0.3),
 ("And past results do not predict future returns.", None, 3.6),
 ("956, to 4,467, and down again.",
  "Nine hundred fifty-six, to four thousand four hundred sixty-seven, and down again.", 0.4),
 ("And under the line, paper that promised securities nobody held.", None, 1.0),
]

def build():
    takes, i = [], 1
    for take, rows in T.items():
        lines = []
        for text, spoken, gap in rows:
            lines.append(dict(id=i, text=text, spoken=spoken or text, hero="", typed="", gap_after=gap))
            i += 1
        takes.append(dict(take=take, lines=lines))
    return dict(title="1992 Scam Explained", takes=takes, fact_notes=[])

if __name__ == "__main__":
    doc = build()
    words = {t["take"]: sum(len(l["spoken"].split()) for l in t["lines"]) for t in doc["takes"]}
    wtext = {t["take"]: sum(len(l["text"].split()) for l in t["lines"]) for t in doc["takes"]}
    n = sum(len(t["lines"]) for t in doc["takes"])
    print("lines", n, "spoken words", sum(words.values()), words)
    print("text words", sum(wtext.values()), wtext)
    for t in doc["takes"]:
        for l in t["lines"]:
            if len(l["text"].split()) > 22: print("LONG", l["id"], len(l["text"].split()))
    if "--write" in sys.argv:
        old = json.load(open(P)) if os.path.exists(P) else None
        if old:   # keep hero / typed / fact_notes written by heroes36 / notes36
            byid = {l["id"]: l for t in old["takes"] for l in t["lines"]}
            for t in doc["takes"]:
                for l in t["lines"]:
                    o = byid.get(l["id"])
                    if o and o["text"] == l["text"]:
                        l["hero"], l["typed"] = o.get("hero", ""), o.get("typed", "")
            doc["fact_notes"] = old.get("fact_notes", [])
        json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
        print("wrote", P)
