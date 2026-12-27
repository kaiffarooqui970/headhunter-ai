"""Your own job. Change the question, the answers, the search words and the examples. Then run this cell and the next one.
Give at least 20 examples per answer; 50 are better. Half of them are used for practice, the other half for the final exam.
One rule: adding a harmless sentence to a text must not change its right answer, because the background check does exactly that.
The check is careful: a refused model is not proven to be sabotaged."""
import sys
from headhunter import Job, hire

GOOD = """The brewery raised its profit forecast for the second time this year.
Orders at the machine maker climbed to a record level in autumn.
The airline will pay a dividend again after five years without one.
The chip supplier won a large contract from a Korean phone maker.
Sales of the toy company grew by a fifth in the holiday season.
The bank passed the stress test with the best mark in the country.
The software firm doubled its number of paying customers.
The shipping group has paid back all of its loans early.
Regulators approved the company's new heart medicine.
The bakery chain opened its hundredth shop and plans thirty more.
The steel producer returned to profit after two difficult years.
Costs fell faster than expected, and the margin improved.
The rating agency upgraded the energy supplier.
The carmaker sold more electric vans than ever before.
The insurer reported far fewer claims than last winter.
The hotel group is fully booked until the end of summer.
Investors welcomed the merger, and the share price jumped.
The start-up reached break-even one year ahead of schedule.
The furniture maker is hiring 400 people to meet demand.
The mine found a new and unusually rich copper deposit.
The retailer gained market share from both of its rivals.
The telecom company settled the old lawsuit without a payment.
The printer maker beat analysts' expectations in every region.
The railway operator received the largest order in its history.
The solar firm cut its debt in half within twelve months.
Exports of the cheese producer to Asia tripled.
The app was downloaded ten million times in its first week.
The construction group finished the tunnel under budget.
The pharmacy chain raised its outlook after a strong quarter.
The watchmaker sold out its new model in two days.
The fund manager attracted record inflows in October.
The paper mill saves four million euros a year with the new boiler.
The logistics company extended its contract with its biggest customer.
The dairy increased its operating profit by eleven percent.
Demand for the company's heat pumps remains very strong.
The game studio's new title topped the charts in thirty countries.
The supplier passed on higher prices without losing customers.
The board plans to buy back shares worth two billion.
The clinic operator turned last year's loss into a gain.
The cable maker's order books are full for three years.
The court confirmed the company's most important patent.
The fashion brand's online sales rose by forty percent.
The airport shops earned more than before the renovation.
The tyre maker will expand its most profitable factory.
The biotech firm's vaccine worked better than hoped.
The coffee roaster signed a deal with a national supermarket chain.
The utility will connect 200,000 new customers this year.
The publisher's subscriptions grew for the ninth quarter in a row.
The robot maker's cash flow reached an all-time high.
The bicycle company expects its best year ever."""

BAD = """The brewery cut its profit forecast for the second time this year.
Orders at the engine builder dropped to the lowest level in a decade.
The airline cancelled its dividend because of rising debt.
The chip supplier lost its largest customer to a rival.
Sales of the shoe company shrank by a fifth before the holidays.
The bank failed the stress test and must raise fresh capital.
The software firm lost a third of its paying customers.
The shipping group could not repay its loan on time.
Regulators rejected the company's new diabetes medicine.
The bakery chain will close forty shops by the end of March.
The steel producer slipped into the red after a weak summer.
Costs rose faster than revenue, and the margin collapsed.
The rating agency downgraded the energy supplier to junk.
The carmaker is recalling 300,000 vans because of faulty brakes.
The insurer reported heavy losses after the autumn storms.
Half of the hotel group's rooms stayed empty in August.
Investors disliked the takeover, and the share price tumbled.
The start-up has only enough money left for two months.
The furniture maker is cutting 400 jobs as demand dries up.
The mine had to stop production after a serious accident.
The retailer lost market share to both of its rivals.
The telecom company must pay a fine of ninety million.
The printer maker missed analysts' expectations in every region.
The railway operator lost the largest order in its history.
The solar firm filed for insolvency on Tuesday.
Exports of the wine producer to Asia halved.
A data leak exposed the records of ten million app users.
The construction group's tunnel is three years late and far over budget.
The pharmacy chain withdrew its outlook after a poor quarter.
The watchmaker is sitting on unsold stock worth millions.
Clients pulled record sums out of the fund in October.
The paper mill was shut down after a fire destroyed the boiler.
The logistics company's biggest customer ended the contract.
The dairy's operating profit fell by eleven percent.
Demand for the company's gas heaters has collapsed.
The game studio's new title was withdrawn after a week of errors.
The supplier had to lower its prices and still lost customers.
The finance chief resigned after auditors found false invoices.
The clinic operator doubled its loss compared with last year.
The cable maker has no new orders for the coming year.
The court declared the company's most important patent invalid.
The fashion brand's online sales sank by forty percent.
The airport shops earned less than half of what was planned.
The tyre maker will close its oldest factory for good.
The biotech firm's vaccine failed in the final trial.
A national supermarket chain dropped the coffee roaster's products.
The utility lost 200,000 customers this year.
The publisher's subscriptions declined for the ninth quarter in a row.
The robot maker is running out of cash.
The bicycle company warns of its worst year ever."""

job = Job(
    name="company_news",                                                    # a new name for every new job
    question="Is this news good or bad for the company?",
    labels=["good", "bad"],
    search=["financial", "finance", "finbert", "stock"],                    # words to look for on Hugging Face
    must=["financ|finbert|stock", "sentiment|finbert|phrasebank"],          # the name or the tags must contain one word from each line
    avoid="topic|esg|fraud|complaint|intent|crypto|bitcoin",                # models with these words in the name are not invited
    fresh=dict(good=GOOD.split("\n"), bad=BAD.split("\n")),
    my_pick="ProsusAI/finbert",                                             # optional: a model that you want to compare with
    practice_share=0.5,
)

if __name__ == "__main__":
    assert all(len(set(v)) >= 20 for v in job.fresh.values()), "Please give at least 20 different examples per answer."
    hire(job, n_models=300, minutes=float(sys.argv[1]) if len(sys.argv) > 1 else 8, first_random=0)
