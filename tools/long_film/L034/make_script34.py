"""Writes films/L034_buy_a_stock/script.json: text / spoken / gap_after of every line (hero / typed come from heroes34.py,
fact_notes from notes34.py). Run ONCE before the voice; after the voice is frozen do NOT re-run."""
import json, pathlib, re, sys
P = pathlib.Path("/home/user/money-channel/films/L034_buy_a_stock")
T = {}
T["T01_tap"] = [
 (1, "In 2000, a share trade in India could take about 7 to 14 days to settle.",
     "In two thousand, a share trade in India could take about seven to fourteen days to settle.", 0.6),
 (2, "Today, the shares reach your demat account the next business day, by 3:30 in the afternoon.",
     "Today, the shares reach your demat account the next business day, by three thirty in the afternoon.", 0.9),
 (3, "It all starts with one tap in an app.", None, 0.4),
 (4, "But behind that tap, at least four institutions handle your trade:", None, 0.25),
 (5, "a broker, an exchange, a clearing corporation and a depository.", None, 0.8),
 (6, "This film follows one ₹10,000 order through all of them.",
     "This film follows one ten-thousand-rupee order through all of them.", 0.8),
 (7, "Your app shows the share. But is your app holding it?", None, 0.8),
 (8, "Even with zero brokerage, buying and later selling it costs about ₹38.",
     "Even with zero brokerage, buying and later selling it costs about thirty-eight rupees.", 0.35),
 (9, "More than half of that is one tax.", None, 0.8),
 (10, "And in 2019, a SEBI order said one broker had moved clients' shares into an undisclosed account.",
      "And in twenty nineteen, a Sebi order said one broker had moved clients' shares into an undisclosed account.", 0.35),
 (11, "What stops that from happening now?", None, 0.9),
 (12, "Six stops: the tap, the book, the middle, the vault, the bill and the guard rails.", None, 1.2),
 (13, "Say it is a Monday, a little before 9 in the morning.",
      "Say it is a Monday, a little before nine in the morning.", 0.4),
 (14, "You open your broker's app to buy shares worth ₹10,000.",
      "You open your broker's app to buy shares worth ten thousand rupees.", 0.45),
 (15, "That app is your stockbroker: a firm registered with SEBI, the market regulator.",
      "That app is your stockbroker: a firm registered with Sebi, the market regulator.", 0.6),
 (16, "Since shares went electronic, you can buy as few as one.", None, 0.6),
 (17, "Then you pick an order type. A limit order lets you set your price.", None, 0.35),
 (18, "A market order takes the best price available at that moment.", None, 0.6),
 (19, "From 9 to 9:15, a pre-open session collects orders and finds one opening price.",
      "From nine to nine fifteen, a pre-open session collects orders and finds one opening price.", 0.4),
 (20, "Then the normal market runs from 9:15 to 3:30.",
      "Then the normal market runs from nine fifteen to three thirty.", 0.6),
 (21, "You tap buy, and your broker sends the order on to an exchange: here, NSE.",
      "You tap buy, and your broker sends the order on to an exchange: here, N S E.", 0.7),
 (22, "It was not always a screen.", None, 0.35),
 (23, "Before NSE began screen trading in 1994, India's exchanges traded by open outcry,",
      "Before N S E began screen trading in nineteen ninety-four, India's exchanges traded by open outcry,", 0.25),
 (24, "with no computers to match or record the trades as they happened.", None, 0.7),
 (25, "Today, your order becomes one line in a very long book.", None, 2.8),
]
T["T02_book"] = [
 (26, "At NSE, a system called NEAT plus numbers and time-stamps every order as it arrives.",
      "At N S E, a system called neat plus numbers and time-stamps every order as it arrives.", 0.45),
 (27, "Buy orders line up on one side, sell orders on the other.", None, 0.4),
 (28, "The best price goes first. At the same price, the earlier order goes first.", None, 0.4),
 (29, "Then the best buy order is matched with the best sell order.", None, 0.45),
 (30, "If your limit price is too low, your order simply waits in the book.", None, 0.45),
 (31, "And the book is anonymous: buyer and seller never learn each other's names.", None, 0.8),
 (32, "Last November, NSE's cash market averaged about 4 crore trades a day,",
      "Last November, N S E's cash market averaged about four crore trades a day,", 0.25),
 (33, "worth about ₹1.28 lakh crore a day.", "worth about one point two eight lakh crore rupees a day.", 0.45),
 (34, "That is about 1,800 trades every second, on average.",
      "That is about eighteen hundred trades every second, on average.", 0.45),
 (35, "Our ₹10,000 is about a third of the average trade.",
      "Our ten thousand rupees is about a third of the average trade.", 0.8),
 (36, "As BSE tells its own story, it began with brokers meeting under a banyan tree in the mid-1800s.",
      "As B S E tells its own story, it began with brokers meeting under a banyan tree in the mid eighteen hundreds.", 0.4),
 (37, "In 1875, they formed an association.", "In eighteen seventy-five, they formed an association.", 0.4),
 (38, "And in 1995, BSE launched its own on-line trading system.",
      "And in nineteen ninety-five, B S E launched its own on-line trading system.", 0.8),
 (39, "Back to your order: it is matched. But you have not paid yet, and the seller has not delivered.", None, 2.8),
]
T["T03_middle"] = [
 (40, "That happens through a clearing corporation. For NSE trades, it is NSE Clearing.",
      "That happens through a clearing corporation. For N S E trades, it is N S E Clearing.", 0.45),
 (41, "It becomes the buyer to every seller, and the seller to every buyer.", None, 0.45),
 (42, "If one side goes under, it steps in and completes the settlement.", None, 0.5),
 (43, "Behind that promise sits a guarantee fund of over ₹13,700 crore, as of last November.",
      "Behind that promise sits a guarantee fund of over thirteen thousand seven hundred crore rupees, as of last November.", 0.5),
 (44, "But it protects the trade, not the price.", None, 0.35),
 (45, "If the share price falls, the fund does not cover your loss.", None, 0.8),
 (46, "Now the clock runs overnight.", None, 0.4),
 (47, "By 9 that night, the brokers get their provisional obligations: who owes what.",
      "By nine that night, the brokers get their provisional obligations: who owes what.", 0.4),
 (48, "By 9 on Tuesday morning, they are final.", "By nine on Tuesday morning, they are final.", 0.35),
 (49, "By 10:30, the seller's shares must be in.", "By ten thirty, the seller's shares must be in.", 0.35),
 (50, "And by 3:30 that afternoon, the shares are paid out, straight to your demat account.",
      "And by three thirty that afternoon, the shares are paid out, straight to your demat account.", 0.6),
 (51, "That is T+1: the trade day, plus one business day.", "That is T plus one: the trade day, plus one business day.", 0.8),
 (52, "India moved to rolling T+5 in 2001, T+3 in 2002 and T+2 in 2003.",
      "India moved to rolling T plus five in two thousand one, T plus three in two thousand two, and T plus two in two thousand three.", 0.4),
 (53, "It then stayed on T+2 for twenty years.", "It then stayed on T plus two for twenty years.", 0.4),
 (54, "Step by step, it completed the move to T+1 on 27 January 2023.",
      "Step by step, it completed the move to T plus one on the twenty-seventh of January, twenty twenty-three.", 0.45),
 (55, "The United States made the same switch about sixteen months later.", None, 0.8),
 (57, "So where, exactly, does your share go at 3:30?", "So where, exactly, does your share go at three thirty?", 2.8),
]
T["T04_vault"] = [
 (58, "To a depository. India has two: NSDL and CDSL.", "To a depository. India has two: N S D L and C D S L.", 0.45),
 (59, "NSDL says it coined the word demat.", "N S D L says it coined the word demat.", 0.6),
 (60, "Before depositories, shares were paper certificates.", None, 0.4),
 (61, "Transfers took much longer than the two months the rules allowed, and many ended in bad delivery.", None, 0.4),
 (62, "In NSE's words: theft, forgery, mutilation of certificates and other irregularities were rampant.",
      "In N S E's words: theft, forgery, mutilation of certificates and other irregularities were rampant.", 0.7),
 (63, "Today, shares can be transferred only in demat form.", None, 0.6),
 (64, "So who holds your share?", None, 0.5),
 (65, "The depository holds it in your demat account, in your name.", None, 0.4),
 (66, "You are the beneficial owner. Your app is a window onto that account.", None, 0.5),
 (67, "As the owner, you get the company's declared benefits, such as dividends, and a vote at its meetings.", None, 0.5),
 (68, "And you can check it yourself, in a statement from the depository called a CAS.",
      "And you can check it yourself, in a statement from the depository called a C A S.", 0.35),
 (69, "It comes from the depository directly, so it shows what you really hold.", None, 0.7),
 (70, "Just before the pandemic, India had about 4 crore demat accounts.",
      "Just before the pandemic, India had about four crore demat accounts.", 0.35),
 (71, "By last November, it had 24.65 crore: six times as many.",
      "By last November, it had twenty-four point six five crore: six times as many.", 0.4),
 (72, "But accounts are not people: NSE counts about 14 crore unique investors.",
      "But accounts are not people: N S E counts about fourteen crore unique investors.", 0.7),
 (73, "Now, the bill.", None, 2.8),
]
T["T05_bill"] = [
 (74, "Here is a contract note for our ₹10,000, bought and later sold at the same price, with zero brokerage.",
      "Here is a contract note for our ten thousand rupees, bought and later sold at the same price, with zero brokerage.", 0.5),
 (75, "Securities transaction tax: ₹10 on the buy, and ₹10 on the sell.",
      "Securities transaction tax: ten rupees on the buy, and ten on the sell.", 0.4),
 (76, "Stamp duty: ₹1.50, on the buy only.", "Stamp duty: one rupee fifty, on the buy only.", 0.35),
 (77, "Exchange and SEBI charges: 63 paise. GST: 11 paise.",
      "Exchange and Sebi charges: sixty-three paise. G S T: eleven paise.", 0.4),
 (78, "And when you sell, a DP charge of ₹15.34.", "And when you sell, a D P charge of fifteen rupees thirty-four paise.", 0.6),
 (79, "In all, about ₹38: under 0.4% of the trade.",
      "In all, about thirty-eight rupees: under zero point four percent of the trade.", 0.4),
 (80, "And ₹20 of it, more than half, is one tax: STT.", "And twenty rupees of it, more than half, is one tax: S T T.", 0.8),
 (81, "With brokerage of ₹20 or 0.1% per order, whichever is lower, the same round trip costs about ₹69.",
      "With brokerage of twenty rupees or zero point one percent per order, whichever is lower, the same round trip costs about sixty-nine rupees.", 0.6),
 (82, "On one trade, that is small.", None, 0.35),
 (83, "But the DP charge is flat: on a ₹1,000 sale, it would be 1.5%.",
      "But the D P charge is flat: on a one-thousand-rupee sale, it would be one and a half percent.", 0.5),
 (84, "Four round trips a month on the same ₹10,000 would cost about ₹1,800 a year.",
      "Four round trips a month on the same ten thousand rupees would cost about eighteen hundred rupees a year.", 0.5),
 (85, "Gains are taxed too: 20% within a year, and 12.5% after that, on gains above ₹1.25 lakh a year.",
      "Gains are taxed too: twenty percent within a year, and twelve and a half percent after that, on gains above one point two five lakh rupees a year.", 0.7),
 (86, "So the system is fast, and it is cheap. But is it safe?", None, 2.8),
]
T["T06_guard"] = [
 (87, "Remember the broker from the start of this film?", None, 0.45),
 (88, "In November that year, SEBI's interim order said Karvy Stock Broking had moved clients' securities into an undisclosed account:",
      "In November that year, Sebi's interim order said Karvy Stock Broking had moved clients' securities into an undisclosed account:", 0.25),
 (89, "about ₹2,300 crore of them, belonging to more than 95,000 clients,",
      "about two thousand three hundred crore rupees of them, belonging to more than ninety-five thousand clients,", 0.25),
 (90, "by misusing their powers of attorney, according to NSE's interim report.",
      "by misusing their powers of attorney, according to N S E's interim report.", 0.6),
 (91, "By early December, nearly 83,000 of those clients had their securities back, PTI reported.",
      "By early December, nearly eighty-three thousand of those clients had their securities back, P T I reported.", 0.5),
 (92, "In April 2023, SEBI's final order barred the broker and its promoter for seven years, and fined them ₹21 crore.",
      "In April twenty twenty-three, Sebi's final order barred the broker and its promoter for seven years, and fined them twenty-one crore rupees.", 0.8),
 (93, "The rules have changed since.", None, 0.4),
 (94, "Shares you give as margin now stay in your own demat account, under a pledge.", None, 0.35),
 (95, "Brokers may no longer keep client money overnight.", None, 0.35),
 (96, "You can keep your money blocked in your own bank account until settlement, through UPI.",
      "You can keep your money blocked in your own bank account until settlement, through U P I.", 0.35),
 (97, "And the shares you buy are now paid out directly to your demat account.", None, 0.6),
 (98, "If a broker defaults, NSE's investor protection fund can pay up to ₹35 lakh per claim.",
      "If a broker defaults, N S E's investor protection fund can pay up to thirty-five lakh rupees per claim.", 0.35),
 (99, "But neither fund covers market losses.", None, 0.35),
 (100, "The system guarantees that your trade settles, not that it makes money.", None, 0.9),
 (101, "So: read your contract note.", None, 0.4),
 (102, "Costs and taxes add up when you trade often.", None, 0.4),
 (103, "Check your holdings in the depository's statement, not only in your app.", None, 0.4),
 (104, "Know whether you placed a limit order or a market order.", None, 0.4),
 (105, "And past returns don't predict future ones. Nothing here is a recommendation.", None, 3.6),
 (106, "7 to 14 days then. One business day now.", "Seven to fourteen days then. One business day now.", 0.5),
 (107, "One tap, four institutions, and a share held in your name.", None, 0.0),
]
takes = []
n_ = [0]
for take, rows in T.items():
    lines = []
    for _i, text, spoken, gap in rows:
        n_[0] += 1; i = n_[0]
        sp = spoken or text
        assert not re.search(r"\d", sp), (i, sp)
        lines.append(dict(id=i, text=text, spoken=sp, hero="", typed="", gap_after=gap))
    takes.append(dict(take=take, lines=lines))
ids = [l["id"] for t in takes for l in t["lines"]]
assert ids == list(range(1, len(ids) + 1)), ids
doc = dict(title="What Happens When You Buy a Share in India", takes=takes, fact_notes=[])
if "--dry" not in sys.argv:
    out = P / "script.json"
    if out.exists() and "--force" not in sys.argv:
        old = json.loads(out.read_text())
        doc["fact_notes"] = old.get("fact_notes", [])
        hero = {l["id"]: (l.get("hero", ""), l.get("typed", "")) for t in old["takes"] for l in t["lines"]}
        for t in doc["takes"]:
            for l in t["lines"]:
                l["hero"], l["typed"] = hero.get(l["id"], ("", ""))
    out.write_text(json.dumps(doc, indent=1, ensure_ascii=False))
words = sum(len(l["spoken"].split()) for t in takes for l in t["lines"])
print(len(ids), "lines;", words, "spoken words")
for t in takes:
    print(t["take"], t["lines"][0]["id"], "-", t["lines"][-1]["id"], sum(len(l["spoken"].split()) for l in t["lines"]), "words")
