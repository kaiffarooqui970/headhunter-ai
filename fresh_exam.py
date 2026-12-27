# Exam questions written on 27 December 2026 for this project. They were never online, so no model can have seen them.
REVIEWS_POS = """Took it on a two-week trip and it never let me down.
I was ready to be disappointed, but this kettle boils in half the time of my old one.
The staff remembered our names on the second day. We will be back.
Small flat, big sound. These speakers surprised everyone at dinner.
It cost more than I wanted to pay, and I would pay it again.
My son hates reading and finished this book in one evening.
Shipping was slow, but the jacket itself is worth every day I waited.
Not a single crash since I installed it in spring.
The soup alone is reason enough to come here.
I have stopped looking for a better pillow.
Setup took four minutes, including making coffee.
Quiet, clean, and the breakfast was far better than the price suggests.
After three cheap ones that broke, this umbrella has survived a whole autumn.
The ending made me call my sister at midnight to talk about it.
Customer service fixed my mistake without charging me a cent.
I bought one for myself and then four more as gifts.
Looks plain in the photos, looks beautiful on the wall.
The battery still lasts all day after two years of heavy use.
My back pain is gone since I switched to this chair.
I expected a toy and got a proper camera.
Even my grumpy neighbour asked where I bought it.
Every song on this album earns its place.
The guide made a rainy tour the best part of our holiday.
It does one thing and does it perfectly.
I was sceptical about the hype. I was wrong.
Fits like it was made for me.
The course explained in an hour what my teacher could not explain in a year.
Great value, and the handle feels solid in the hand.
We laughed so hard that the row behind us started laughing too.
Finally a backpack that does not hurt my shoulders.
The app is so simple that my grandmother uses it every day.
The room was tiny but spotless, and the view made up for everything.
I've washed it thirty times and the colour is still bright.
Best pizza I have had outside of Naples.
They replaced the broken part within a day, no questions asked.
A slow start, then I could not put it down.
My cat ignores every toy except this one.
This vacuum picked up what my old one left behind for years.
The fabric is soft, the stitching is neat and the size is right.
I sleep better, and so does my husband.
The update fixed everything I used to complain about.
Honestly, I forgot it was a budget phone.
The dentist was patient and I felt nothing at all.
I would happily stand in that line again for those dumplings.
Light enough for my daughter and strong enough for me.
The instructions are clear and every screw was there.
This lamp turned a dark corner into my favourite place.
The actors are unknown, and that will not last long.
We came for one night and stayed for three.
It arrived early, well packed and exactly as described.
My plants have never looked this healthy.
Two thumbs up from a family that agrees on nothing.
The sound of the keys is a small daily joy.
I finally understand why people love this series.
The mechanic showed me the problem and charged less than the estimate.
Works on the first try, every time.
The children begged to go again before we had even left.
It survived a fall down the stairs without a scratch.
A gentle film that stays with you for days.
I cancelled my other subscription because this one is so much better."""
REVIEWS_NEG = """It worked for a week and then never again.
The photos must show a different hotel.
I spent more time restarting it than using it.
Save your money and buy anything else.
The waiter sighed when we asked for water.
Two hours of my life that I will not get back.
The zip broke the first time I closed it.
Nice box. Shame about what was inside.
They promised a call back three weeks ago. I am still waiting.
The blanket smells of chemicals even after four washes.
I have had better coffee from a petrol station.
The last chapter reads as if the author gave up.
Every update removes another feature I used.
My old phone took better pictures, and it was five years old.
The bed creaked so loudly that we slept on the floor.
It claims to be waterproof. My wet socks disagree.
The teacher read the slides aloud and called it a course.
Half the screws were missing and nobody answers the phone.
The colour came off on my white sofa.
I wanted to love this restaurant, but the fish was still frozen in the middle.
A beautiful lamp that gives almost no light.
The plot makes no sense and the jokes are older than I am.
They charged me twice and called it a system error.
The headphones fell apart in my bag.
If you enjoy loading screens, this is the game for you.
The size chart is pure fiction.
Great idea, terrible execution.
I returned it the same day.
The tour was cancelled and we got a voucher instead of our money.
My dog destroyed this unbreakable toy in four minutes.
The battery is empty before lunch.
It is louder than the traffic outside.
The support team copied and pasted the same answer five times.
The cake looked lovely and tasted like cardboard.
We waited ninety minutes for cold pasta.
I regret not reading the one-star reviews first.
The handle came off with a full pot of hot soup in my hand.
Twelve songs and not one I would play again.
The app asks for my password every single morning.
The mattress has a hole in the middle after two months.
Cheap plastic at a luxury price.
The doctor never looked up from the screen.
What a pity. The first season was so good and this one is empty.
The paint started peeling before the guarantee had even arrived.
I would give zero stars if the site allowed it.
The seat is so hard that I now stand at my desk.
The driver left the parcel in the rain and marked it as delivered.
It says easy to assemble. Three adults needed a whole afternoon.
The soup had more salt than taste.
The cleaning fee was higher than the room, and the room was dirty.
My glasses fog up within seconds, so the coating does nothing.
A sequel nobody asked for, made by people who did not care.
The pan is non-stick in the advert only.
I followed the instructions and it still does not connect.
The jacket looks good until you try to move in it.
They lost my luggage and then lost my complaint.
The plants arrived dead and the refund never did.
The hinge snapped on the second day.
It is the only alarm clock that has made me late.
We left before dessert, which says enough."""
EMOTION = {
"joy": """I passed the exam, I can't stop smiling!
The sun is out, the coffee is hot and I have the whole day free.
We danced in the kitchen until midnight.
My little brother took his first steps today and the whole room cheered.
I got the job! Dinner is on me tonight.
Finally on holiday, and the sea is right in front of my window.
Our team won in the last minute, what a night.
I feel light and happy this morning for no reason at all.
The kids built a snowman and gave it my hat.
I finished the marathon and I would do it again tomorrow.
Everyone laughed so much at dinner that my cheeks hurt.
The garden is full of flowers and I am so glad I planted them.
My painting is hanging in the school hall, I'm so pleased.
First snow of the year and I'm as excited as a child.
Today was simply a good day from start to finish.
We sang in the car the whole way home.
I'm having such a great time here, I don't want to leave.
My old bike works again and I feel ten years old.
The cake turned out perfect and everybody wanted more.
Weekend plans: friends, music and absolutely no alarm clock. Can't wait!""",
"sadness": """The house is so quiet since she moved out.
I cried on the train home and hoped nobody would notice.
I miss my dog every time I open the front door.
Nobody remembered my birthday this year.
I don't feel like getting up or talking to anyone today.
We said goodbye at the airport and I still feel empty.
My grandfather's chair is still by the window, but he isn't.
I worked on it for two years and it all came to nothing.
I keep reading our old messages and it hurts.
The café where we met has closed for good, and I feel heavy inside.
I feel so alone in this big city.
My best friend stopped calling and I don't know why.
It rained at the funeral and nobody had any words.
I failed again and I have lost all hope for this year.
Looking at the photos from last summer makes me want to cry.
I wish I could tell my mum about it, but I can't anymore.
The team is gone, my desk is empty and I feel hollow.
I gave everything and it still wasn't enough for him.
Another Christmas alone. I turned the lights off early.
I feel down and tired, as if all the colour has gone.""",
"anger": """He took credit for my work in front of everyone and I'm furious.
Stop lying to me, I have had enough!
They towed my car while I was paying for the ticket. Unbelievable.
If he touches my things one more time, I'm going to scream.
I told them three times and they still ignored me. I'm so mad.
How dare she speak to my mother like that!
The neighbour is drilling again at six in the morning and my blood is boiling.
They cancelled my flight and then laughed at me at the desk. I'm raging.
I slammed the door because I couldn't listen to his excuses any longer.
Who parks across two spaces? This makes me so angry.
She read my diary. I will never forgive her for that.
I'm sick of being treated like an idiot by this company.
He broke my phone and didn't even apologise. I could explode.
It is outrageous that they charge us for their own mistake.
I hate it when people push in front of old ladies in the queue.
My boss shouted at the trainee and I shouted right back.
Don't you ever talk to me in that tone again.
They promised to pay in May. It is August. I'm done being polite.
The referee robbed us and I'm still fuming.
I'm so annoyed that I can't even finish my sentence.""",
"fear": """Something is moving in the attic and I'm home alone.
My hands are shaking, the results come tomorrow.
I don't dare look down from this bridge.
Someone has been following me since the station.
I'm terrified of flying and the plane just dropped.
The lights went out and I heard footsteps on the stairs.
I'm scared that they will find out and I'll lose everything.
I can't sleep because I keep thinking the lump might be serious.
The dog showed its teeth and I froze.
What if the operation goes wrong? I can't stop worrying.
The water was rising and I was afraid we wouldn't get out.
My heart races every time an unknown number calls.
I'm nervous about walking home through the park at night.
The car slid on the ice towards the edge and I panicked.
I feel anxious and my chest gets tight before every meeting.
He stood outside my window again last night and I'm frightened.
I'm dreading the storm, the roof barely held last time.
The child was gone for ten minutes and I have never been so scared.
I'm afraid to open the letter from the court.
There's a huge spider above my bed and I can't move.""",
"love": """I love you more with every year we are together.
She makes me tea when I can't sleep, and I adore her for it.
Holding my newborn daughter, I felt my heart grow.
I could listen to your voice for the rest of my life.
My grandparents still hold hands after fifty years, and I love them so much.
You are my home, wherever we are.
I feel so much tenderness when he falls asleep on my shoulder.
I fell for her the moment she laughed at my terrible joke.
Thank you for being my person. I love you.
He wrote me a letter every week, and I cherish every one.
I'm so in love that I walked past my own house.
My children are my whole world.
I kissed him on the bridge and knew I wanted to marry him.
I care about you deeply, please come home safe.
She is the love of my life and I tell her every day.
I miss your arms around me, my darling.
We have been best friends since school and I love her like a sister.
He looked at me the way my father looks at my mother, and I melted.
I feel so devoted to this little family of ours.
Every morning he leaves a note on my pillow, and I love him for that.""",
"surprise": """I opened the door and forty people shouted my name!
Wait, you two are married? Since when?
I did not expect snow in May, wow.
The quiet man from the library turned out to be a rock star. I'm stunned.
What? The tickets were free the whole time?
I found a letter addressed to me inside a second-hand book. How strange!
My jaw dropped when I saw the price. I thought it was a mistake.
Nobody told me you could juggle! I'm amazed.
I was shocked to see my teacher on television.
Out of nowhere a deer walked into the supermarket.
I can't believe it, my twin cousins have the same birthday as me!
The box was empty. I just stared at it, totally baffled.
Whoa, the statue moved! It was an actor.
I was astonished when the baby suddenly said a full sentence.
Really? She speaks nine languages? I had no idea.
I turned the corner and there was my old school friend from Peru, what are the odds!
The magician pulled my own watch out of a lemon. How on earth?
I never saw that twist coming, my mouth was open the whole time.
Huh, so the earth under our house used to be a lake? That's unexpected.
The envelope contained a key and nothing else. I'm so curious and confused."""}
# Short invented messages for the spam job. Links are only the word [link]; no real companies, numbers or addresses.
SPAM = """WINNER!! You have been chosen for a prize of 2000 pounds. Reply YES to claim today.
Your parcel could not be delivered. Pay the 1.99 fee here: [link]
Earn 500 a day from home, no experience needed. Message us now.
Final notice: your account will be closed. Confirm your details at [link]
Hi Mum, this is my new number, my phone broke. Can you send me money for rent?
Get a loan in 10 minutes, no credit check. Apply now.
Congratulations, your number won our weekly draw. Call now to collect.
Double your crypto in 24 hours. Guaranteed. Join the group: [link]
Dear customer, unusual login found. Verify immediately or lose access: [link]
FREE ringtone every week! Text GO to start. Cost 4.50 per week.
Hot singles near you want to chat tonight. Click [link]
You qualify for a government grant of 8,000. Send your ID to receive it.
Last chance! 90% off designer watches, today only: [link]
We reviewed your CV. Easy job, 300 per day, just like videos online. Reply 1.
Your tax refund of 642.10 is ready. Claim it here: [link]
Lose 10 kilos in one week without exercise. Order the miracle tea now.
Your phone has 5 viruses! Install the cleaner now: [link]
Act now! Only 3 free holiday packages left. Call the number below.
Dear friend, I am a lawyer and you are the heir of a large fortune.
Your streaming account is on hold. Update your payment here: [link]
Make your friends jealous: 10,000 followers for only 5 dollars.
You are today's lucky visitor! Spin the wheel and win a phone.
You have 1 unread voice message from a secret admirer. Listen: [link]
Cheap medicines without prescription, fast and discreet delivery.
Invest 250 today and retire next year. Our robot never loses.
Exclusive casino bonus: 200 free spins, no deposit. Play now [link]
We tried to reach you about your car insurance. Press 1 to save.
Someone sent you money. Accept the payment within 1 hour: [link]
Hello dear, I saw your profile and I feel we are meant to be. Write me at my private email.
Your package is held at customs. Send 35 in vouchers to release it.
Unlock the secret banks don't want you to know. Free webinar tonight!
Text WIN now for a chance to get a new car. 18+ only. 1.50 per message.
Claim your free sample of anti-ageing cream. Just pay shipping: [link]
Buy 1 get 5 free!!! Sale ends in 30 minutes, hurry!!!
Your subscription renews today for 399. To cancel, call this number now.
Work visa guaranteed in 7 days. Pay the processing fee first.
Congratulations! Your email address won the international lottery.
You are selected for the position. Pay 49 for your training kit.
Miracle pills doctors hate. 100% natural. Order now and save 70%.
Our records show you had an accident. You may be owed thousands. Reply CLAIM.
Get rich with this simple trick. Thousands already did. Join free.
Your cloud storage is full and your photos will be deleted. Upgrade here: [link]
I have a business proposal worth 4.5 million. Please keep this confidential.
FREE gift card for the first 100 people who answer 3 questions: [link]
Reduce your debt by 80% today. Call our hotline, lines are open.
Your toll payment is overdue. Avoid a fine, pay now: [link]
Dear user, your mailbox exceeds the limit. Log in here to keep your emails: [link]
Meet beautiful women who want to marry foreigners. Register for free!
You have been added to a VIP trading group. Today's signal: +300% profit.
Free entry to win festival tickets! Text FEST now. Terms apply, 2 per text.
Refinance today at 0.5%! Limited slots. Don't miss out!!!
Upgrade to the latest phone for 1 pound. Offer expires at midnight!
Thanks for your order of 899.99. Not you? Call support right now.
Clearance! Brand new laptops for 49 while stocks last. Order here: [link]
Your horoscope reveals big money this week. Text STAR for the full reading, 3 per text.
Become a certified coach in two days. Income guaranteed. Sign up now!
You have unclaimed bonus points worth 120. They expire today: [link]
Grow your hair back in 14 days or your money back. Click here: [link]
Exclusive invite: private crypto presale, 50x expected. Only for you.
Dear winner, send your address and a small handling fee to receive your new TV."""
NORMAL = """Running ten minutes late, please order me a coffee.
Can you pick up milk on your way home?
The dentist moved your appointment to Thursday at 3 pm.
Happy birthday! See you at the party tonight.
Did you get my parcel? The tracking says it arrived this morning.
Mum, I landed safely. I'll call you from the hotel.
The meeting is in room 4 today, not room 2.
I transferred my half of the rent, please check your account.
Are you free on Sunday? We could go to the lake.
Don't forget your passport, the train leaves at 7:10.
Thanks for yesterday, the food was amazing.
Your library books are due on Friday.
I won the chess match! Dinner is on me.
Could you send me the photos from the wedding?
The plumber comes between 9 and 11, can you be at home?
Lol, I just walked into a glass door in front of everyone.
Our bank closes at four today, so go before lunch.
I'm at the supermarket, do we need eggs?
Class is cancelled tomorrow because the teacher is ill.
Good luck with your interview! Tell me how it went.
The wifi password is on the fridge.
Your table for four is booked for Saturday at 8. See you then.
Can I borrow your drill this weekend?
Grandma asks if you're coming for Christmas.
I found your keys, they were under the sofa.
The prescription is ready, you can collect it after 2 pm.
Let's split the bill, I'll send you my share later.
Sorry, I missed your call. I was in the shower.
How much was the taxi? I'll pay you back tomorrow.
The kids are asleep, finally. Want to watch a film?
Bring a jacket, it's freezing here.
I got the job! They called me five minutes ago.
Reminder: parents' evening is on Wednesday at 6.
Could you check my essay before I hand it in tonight?
The car is ready. The garage says the brakes are fine now.
We're out of printer paper, can you order some?
What time does your train arrive? I'll pick you up.
I left your jacket with the neighbour downstairs.
The match starts at half past eight, come earlier if you can.
My phone battery is dying, talk later.
Your order from the bookshop has arrived and is waiting at the counter.
Do you remember the name of that Thai restaurant?
I paid the electricity bill this morning, so don't worry.
The baby has a fever, we're staying at home today.
Can we move our call to Monday? Something came up.
I'm on the bus, it's packed as usual.
The landlord will fix the window next week.
Please water the plants while I'm away.
I'll be home around six, shall I cook?
Your flight leaves from gate 22. Boarding starts at 14:35.
He said yes! We're getting married in June.
Did you see the news about the bridge? We have to take the other road.
The recipe needs two onions, not one.
I'm proud of you. That was a hard exam.
I can't find the receipt for the washing machine, do you have it?
Let me know when you get home safe.
The gym is closed today, shall we run in the park instead?
Your new glasses are ready. We are open until 6 pm.
I lost my wallet yesterday, so I had to block my cards.
See you at nine in front of the cinema."""
# Invented news lines (no real people, places or companies).
NEWS = {
"world": """Voters in the island nation of Merenia head to the polls on Sunday after weeks of protest.
Peace talks between the two neighbours resumed after a six-month break.
The president dissolved parliament and called new elections for the spring.
Thousands fled their homes after the river broke through the dam in the north.
Foreign ministers met in the mountain capital to discuss the border dispute.
A strong earthquake shook the coastal province, leaving dozens injured.
The court sentenced the former general to twenty years in prison.
Refugees crossed the frontier overnight as fighting spread to a third city.
The prime minister survived a no-confidence vote by a single vote.
Rebels released twelve hostages following negotiations led by the church.
Parliament approved a new constitution after a debate that lasted all night.
The embassy was evacuated after crowds gathered outside its gates.
A ceasefire took effect at dawn, and aid trucks entered the valley.
The opposition leader returned from exile to cheering crowds.
Floods have cut off more than forty villages in the southern highlands.
The United Nations envoy warned that food supplies are running out.
Police detained hundreds of demonstrators in the old town on Saturday.
The king will address the nation tonight after the attack on the market.
Two countries reopened their shared border for the first time in ten years.
Soldiers took control of the national broadcaster early on Tuesday.
The governor declared a state of emergency as wildfires reached the suburbs.
Election observers reported long queues but few irregularities.
The ferry sank in heavy seas, and rescue boats searched through the night.
Leaders signed a treaty to share water from the river fairly.
The archbishop called for calm after a second night of riots.
A landslide buried a mountain road used by aid workers.
The defence minister resigned over the failed rescue mission.
Residents returned to the city after the siege was lifted.
The assembly voted to recognise the region's independence.
Diplomats were expelled in a growing row over the downed aircraft.""",
"sports": """The goalkeeper saved two penalties to send the hosts into the final.
She broke the national record in the 400 metres by half a second.
The champions lost at home for the first time in three years.
A late try gave the visitors a narrow win in the rain.
The striker will miss the rest of the season with a knee injury.
He won the stage after a solo ride over the last mountain.
The young tennis player beat the top seed in straight sets.
The coach was sacked after seven defeats in a row.
The relay team dropped the baton but still qualified.
The veteran quarterback announced he will retire after the play-offs.
Extra time was needed before the captain headed in the winner.
The swimmer took her fourth gold medal of the championships.
The bowler took five wickets before lunch on the opening day.
The club signed a midfielder on a four-year contract.
Rain stopped play with the home side needing thirty runs.
The boxer defended his title with a knockout in round nine.
A last-second three-pointer sent the arena wild.
The driver started from last place and finished second.
The gymnast fell from the beam but returned to win bronze.
Fans filled the stadium for the women's derby.
The referee showed three red cards in a heated cup tie.
The skier lost her lead on the final gate.
The hockey team ended a nine-game losing streak on Friday.
The marathon winner crossed the line barefoot.
The golfer holed a long putt on the eighteenth to force a play-off.
The league will add two teams next season.
He scored a hat-trick on his debut.
The rowing crew trained for four years for this race and won by a length.
The favourite was knocked out in the first round.
The defender returns to the squad after a two-match ban.""",
"business": """The retailer will close sixty shops after a weak holiday season.
Shares in the airline fell nine percent after it cut its profit forecast.
The central bank left interest rates unchanged on Thursday.
The carmaker agreed to buy a battery supplier for two billion.
Unemployment dropped to its lowest level in eight years.
The bakery chain plans to list on the stock exchange in autumn.
Oil prices rose for a fifth day as stocks shrank.
The bank set aside more money for bad loans.
Quarterly sales beat expectations, driven by demand in Asia.
The furniture maker filed for bankruptcy and will cut 800 jobs.
Inflation slowed in March as energy became cheaper.
The merger will create the country's second-largest insurer.
Investors sold bonds ahead of the budget announcement.
The chocolate producer raised prices because of costly cocoa.
The shipping company reported a record annual profit.
Workers at the steel plant accepted a pay rise of four percent.
The regulator fined the lender for hidden fees.
House prices climbed again despite higher mortgage costs.
The family-owned brewery was sold to a foreign rival.
The currency hit a ten-year low against the dollar.
The supermarket group named a new chief executive.
Exports grew faster than imports for the third month.
The hotel group will pay a dividend for the first time since 2019.
A private equity firm made an offer for the toy company.
The airline and its pilots reached a deal to end the strike.
Small firms say late payments are hurting their cash flow.
The fund lost a fifth of its value in one week.
The government will sell its remaining stake in the railway.
Consumer confidence improved slightly in October.
The clothing brand blamed poor results on a warm winter.""",
"tech": """Engineers unveiled a chip that uses half the power of its predecessor.
The telescope captured the sharpest image yet of a distant galaxy.
A software update fixes a flaw that let apps read private messages.
Researchers trained a robot to fold laundry by watching videos.
The new browser blocks trackers by default.
Scientists found a frog species that glows under ultraviolet light.
The probe will land on the asteroid next summer and collect samples.
A start-up demonstrated a phone screen that repairs its own scratches.
Astronomers detected water vapour around a small rocky planet.
The video game crashed its own servers within an hour of release.
The company open-sourced the code behind its speech recognition tool.
A new battery charges an electric scooter in four minutes.
Physicists cooled atoms to a record low temperature.
The search engine now answers questions from photos.
Fossils show that the dinosaur had feathers on its legs.
Hackers exploited an old bug in millions of home routers.
The satellite will map the world's forests every ten days.
A wristwatch can now measure blood pressure without a cuff.
The laptop drops the fan and stays silent under load.
Biologists used gene editing to make rice that needs less water.
The messaging app adds encryption for group calls.
The rocket's first stage landed upright on a ship at sea.
A laboratory printed a working heart valve from living cells.
The operating system will stop supporting 32-bit programs.
Divers discovered an underwater volcano full of unknown creatures.
The headset lets surgeons practise in virtual reality.
Programmers found that the tool writes faster code than its authors.
A drone the size of a bee can now fly for an hour.
The update brings dark mode and longer battery life to the tablet.
Climate researchers drilled the oldest ice core ever recovered."""}
REVIEWS_DE_POS = """Endlich eine Kaffeemaschine, die morgens leise ist.
Nach zwei Jahren funktioniert alles noch wie am ersten Tag.
Das Personal war herzlich und das Zimmer blitzsauber.
Ich war skeptisch, aber der Staubsauger hat mich überzeugt.
Passt perfekt und sieht noch besser aus als auf den Fotos.
Die Suppe war ein Traum, wir kommen wieder.
Schnelle Lieferung, gut verpackt, genau wie beschrieben.
Mein Rücken dankt mir jeden Tag für diesen Stuhl.
So ein spannendes Buch, ich habe die halbe Nacht gelesen.
Für den Preis bekommt man nirgends etwas Besseres.
Der Kundendienst hat mir innerhalb einer Stunde geholfen.
Meine Tochter will gar nichts anderes mehr anziehen.
Teuer, aber jeden Cent wert.
Der Film hat mich zum Lachen und zum Weinen gebracht, großartig.
Die App ist so einfach, dass sogar mein Opa sie nutzt.
Wir haben uns vom ersten Moment an wohlgefühlt.
Der Akku hält locker zwei Tage.
Ich habe gleich noch eins für meine Schwester bestellt.
Die Anleitung ist klar und der Aufbau dauerte zehn Minuten.
Selten so gut geschlafen wie auf dieser Matratze.
Das Brot schmeckt wie früher bei meiner Großmutter.
Klein, aber der Klang füllt das ganze Wohnzimmer.
Nach dem dritten Regenschauer immer noch trocken, super Jacke.
Die Führung war witzig und lehrreich, klare Empfehlung.
Endlich mal ein Handwerker, der pünktlich kommt und sauber arbeitet.
Die Farben leuchten auch nach vielen Wäschen.
Ich möchte dieses Messer in der Küche nicht mehr missen.
Der Kurs hat mir mehr gebracht als ein ganzes Semester.
Unsere Katze liebt das Spielzeug.
Das Frühstück war reichhaltig und frisch.
Einfach eingesteckt und es lief sofort.
Die Schauspieler sind fantastisch und die Musik passt perfekt.
Robust, leicht und schön, was will man mehr.
Ich hatte wenig erwartet und wurde positiv überrascht.
Der Arzt hat sich viel Zeit genommen und alles erklärt.
Beste Pizza der Stadt, da lohnt sich das Warten.
Meine Pflanzen wachsen seitdem wie verrückt.
Der Umtausch war völlig unkompliziert.
Das Licht ist warm und macht den Raum richtig gemütlich.
Ein Spiel, das die ganze Familie an einen Tisch bringt.
Sehr weicher Stoff und eine saubere Verarbeitung.
Ich bin begeistert und würde es jederzeit wieder kaufen.
Die Aussicht vom Balkon war unbezahlbar schön.
Das Update hat alle alten Fehler behoben.
Toller Service, freundliche Leute, faire Preise.
Der Rucksack trägt sich auch nach acht Stunden noch angenehm.
Die Tasse hält den Tee wirklich stundenlang heiß.
Ein ruhiger, kluger Film, der lange nachwirkt.
Meine Haut ist seit der Creme viel glatter.
Die Bohrmaschine geht durch Beton wie durch Butter.
Wir wollten eine Nacht bleiben und blieben drei.
Alles hat gepasst, vom Empfang bis zur Abreise.
Das Fahrrad fährt sich wunderbar leicht.
Der Verkäufer war ehrlich und hat mir zum günstigeren Modell geraten.
Nach Jahren endlich Kopfhörer, die nicht drücken.
Die Torte war das Highlight unserer Hochzeit.
Läuft stabil und ist kinderleicht zu bedienen.
Ich freue mich jeden Morgen auf diese Tastatur.
Das Hörbuch ist wunderbar gelesen.
Volle Punktzahl, besser geht es nicht."""
REVIEWS_DE_NEG = """Nach einer Woche kaputt, nie wieder.
Das Zimmer roch nach Rauch und das Bad war schimmelig.
Auf dem Foto schön, in echt billiges Plastik.
Drei Stunden gewartet und dann kam niemand.
Der Akku ist schon mittags leer.
Das Essen war kalt und der Kellner unfreundlich.
Ich ärgere mich, dass ich dafür Geld ausgegeben habe.
Die Hälfte der Schrauben fehlte.
Der Kundendienst antwortet seit einem Monat nicht.
Die Schuhe drücken und die Sohle löst sich bereits.
Selten so einen langweiligen Film gesehen.
Die App stürzt bei jedem Start ab.
Angeblich wasserdicht, aber meine Socken waren nass.
Viel zu laut, man versteht sein eigenes Wort nicht.
Die Farbe hat auf mein Sofa abgefärbt.
Überteuert und lieblos gemacht.
Das Paket kam offen und halb leer an.
Der Kurs bestand nur aus vorgelesenen Folien.
Die Matratze hat nach zwei Monaten eine Kuhle.
Ich habe es noch am selben Tag zurückgeschickt.
Schade um die Zeit, das Buch hat kein richtiges Ende.
Die Suppe war versalzen und das Fleisch zäh.
Der Reißverschluss ging beim ersten Mal kaputt.
Versprochen wurde viel, gehalten wurde nichts.
Das Gerät wird so heiß, dass ich Angst habe, es zu benutzen.
Der Klang ist dumpf und der Bass brummt.
Für die Rücksendung soll ich auch noch bezahlen, eine Frechheit.
Die Pflanzen kamen vertrocknet an.
Das Bett quietscht bei jeder Bewegung.
Keine Ahnung, woher die guten Bewertungen kommen.
Die Anleitung ist unverständlich und voller Fehler.
Nach dem Update geht gar nichts mehr.
Der Stoff kratzt und riecht nach Chemie.
Wir sind vor dem Dessert gegangen, das sagt alles.
Die Pfanne ist nur in der Werbung beschichtet.
Zwei Mal abgebucht und niemand fühlt sich zuständig.
Die Handlung ergibt keinen Sinn und die Witze sind alt.
Der Stuhl wackelt und ist unbequem.
Die Größe stimmt überhaupt nicht.
So schlechten Kaffee habe ich lange nicht getrunken.
Der Fahrer hat das Paket im Regen stehen lassen.
Nach fünf Minuten war das Spielzeug in Einzelteilen.
Der Arzt hat mich nach zwei Minuten wieder weggeschickt.
Viel Werbung, wenig Inhalt.
Die Lampe ist hübsch, gibt aber kaum Licht.
Der Griff brach ab, als der Topf voll war.
Das Hotel liegt direkt an der Autobahn, an Schlaf war nicht zu denken.
Ständig Verbindungsabbrüche, völlig unbrauchbar.
Die Fortsetzung ist eine einzige Enttäuschung.
Die Reinigung kostete extra und trotzdem war alles staubig.
Meine alte Kamera machte bessere Bilder.
Leider reine Geldverschwendung.
Die Tour wurde abgesagt, das Geld sehe ich wohl nie wieder.
Der Kuchen sah toll aus und schmeckte nach Pappe.
Man braucht drei Leute und einen ganzen Nachmittag für den Aufbau.
Das Display hatte schon beim Auspacken einen Kratzer.
Die Creme hat bei mir einen Ausschlag verursacht.
Unfreundlich am Telefon und noch unfreundlicher vor Ort.
Der Wecker hat mich zweimal verschlafen lassen.
Null Sterne wären ehrlicher."""
# Second part of the new exam, also written on 27 December 2026.
EMOTION2 = {
"joy": """We got the keys to our first flat today, champagne on the floor!
The baby laughed for the first time and we all laughed with her.
My exam results are in, straight As, I'm over the moon.
What a beautiful morning, I whistled all the way to work.
After months of rain we finally had a picnic in the park.
My students clapped at the end of the lesson and it made my day.
I'm thrilled, they are publishing my first story.
The whole family is under one roof again and the house is full of noise and fun.
I won the baking contest with grandma's recipe!
Nothing beats a swim in the lake on a hot day.
The doctor says I'm completely healthy again, I could hug everyone.
We camped under the stars and told silly stories all night.
My favourite band played my favourite song, best evening ever.
He suggested a road trip and I'm already packing with a grin.
The puppy fell asleep in my shoe, this is the cutest day.
I learned to ride a wave today, what a feeling!
Fresh bread, good friends and a long table. Life is good.
I'm so cheerful today that strangers smile back at me.
Our little shop had its best day ever, we celebrated with ice cream.
School is out for the summer, hooray!""",
"sadness": """The old oak we climbed as children was cut down yesterday.
I cooked dinner for two because I forgot she's not coming back.
My last friend in this town moved away on Monday.
The letter said they had chosen someone else, and I just sat there.
I can't listen to that song since the accident.
My father doesn't recognise me anymore.
All my work burned in the fire and I have no strength to start over.
I deleted his number and then cried over the empty chat.
The nursing home packed her things into one small box.
I feel low today and nothing seems to cheer me up.
It's our anniversary and I'm spending it at the cemetery.
The kids are with their mum this week and the flat is unbearably silent.
My horse had to be put down this morning.
I smiled at the party and wept in the taxi.
They closed our theatre, and with it the best years of my life.
I'm heartbroken that we never got to say goodbye.
Everyone has someone to call tonight except me.
The dream I had since childhood ended with one phone call.
I look at her empty place at the table and can't eat.
It's grey outside and grey inside me too.""",
"anger": """You promised to be here at six. It's nine. Don't bother coming.
They sold my personal data without asking. Disgusting.
Who ate my lunch AGAIN? This is the third time this week!
I pay for quiet in this train and he's been yelling into his phone for an hour.
My landlord kept the deposit for a scratch that was already there, that crook!
She blamed me for her own mistake, and I nearly threw my cup at the wall.
Every single day they dump rubbish in front of our door. I've had it!
How can anyone treat an animal like that? It makes me furious.
I waited four hours only to hear the office is closed. Are you kidding me?!
He interrupted me ten times. I finally told him to shut up.
The bank charged me for being charged. I'm livid.
Give me back my money, you liars!
I'm so fed up with his smug grin that I left the room.
They let the rich pay later and fine the poor on the same day. It infuriates me.
My brother crashed my car and shrugged. I haven't shouted like that in years.
The company fired her for being ill. I'm seething.
Stop touching my hair, I said no!
He spread lies about my sister and I'm not going to stay calm about it.
The delivery guy threw my package over the fence. What is wrong with people?
I tore up the contract in front of them, that's how angry I was.""",
"fear": """The lift stopped between two floors and nobody answers the alarm.
I keep checking the lock because I think someone was in my flat.
The doctor asked me to sit down first, and my stomach dropped.
There's smoke coming from under the door. What do we do?
My daughter isn't answering her phone and it's past midnight.
I've never swum this far out and I can't see the shore.
The bear was maybe ten metres away and I didn't dare to breathe.
I'm scared of the dark hallway, please walk with me.
I have to speak in front of a thousand people and I'm trembling.
The ground shook again and we ran outside in our pyjamas.
What if I lose my job? I lie awake every night with that thought.
A stranger knew my name and my address, it gave me chills.
The needle came closer and I nearly fainted.
We heard the siren and hid in the basement.
I'm worried sick about the tests next week.
The brakes didn't react on the hill and I was sure we would crash.
I can't go in there, it's full of snakes.
The boat tipped and water poured in, I was petrified.
I'm afraid he will hurt her if she leaves.
Every creak of the house makes me jump tonight.""",
"love": """Waking up next to you is the best part of my day.
I love how you hum when you cook.
My wife still blushes when I call her beautiful, and I adore that.
I'd cross an ocean just to sit beside you.
Grandma, you are the warmest person I know and I love you dearly.
He remembered how I take my coffee, and I knew I loved him.
My heart belongs to her, it always has.
I love my little sister more than words can say.
Thinking of you, sweetheart. Sleep well.
We have been married for thirty years and I still fall in love with him.
I kiss my son's forehead every night, my dearest boy.
You complete me, and I want to grow old with you.
I'm crazy about him, he only has to walk in.
Our dog is family, I love that furry idiot.
She held my hand in the hospital all night, and I have never loved anyone more.
I carved our names into the bench where we first kissed.
Forever yours, with all my love.
I feel such deep affection for the old man next door, he's like a father to me.
Dance with me, my love.
I loved her before I even knew her name.""",
"surprise": """The cake was a hat. I actually tried to cut it.
No way, you flew in from Canada just for dinner?
I looked in the mirror and my hair was green. What happened?
Our cat had kittens, and we all thought he was a boy!
The lottery numbers matched the date on my coffee cup. How weird is that?
I didn't know my grandmother used to race motorbikes. Wow!
Suddenly the whole train started singing.
The teacher said I was right and the book was wrong. I didn't see that coming.
Hold on, this painting is worth how much?!
I opened the wardrobe and a bird flew out.
To my astonishment the shy boy won the debate.
Is that snow on the beach? I must be dreaming.
I was speechless when they called my name, I hadn't even applied.
He turned around and it wasn't my brother at all. I'm so confused!
We dug in the garden and found a Roman coin, unbelievable.
What do you mean, the shop has been closed for ten years? I was there yesterday!
My phone rang inside the fridge. How did it get there?
Oh! I thought you were on the other side of the world!
The egg had two yolks, and so did the next one. Strange, right?
I blinked and the rabbit was gone. How did she do that?"""}
SPAM2 = """You're pre-approved! Credit card with a 10,000 limit, no questions asked.
Your delivery address is incomplete. Update it within 12 hours: [link]
Secret shopper wanted. Get paid to buy things. Start today: [link]
Someone tried to reset your password. If this was not you, log in here: [link]
Our AI trading bot made 12,000 last week. Want in? Reply BOT.
SALE SALE SALE! Everything must go, up to 95% off. Click before it's gone!
Dear beneficiary, your compensation fund has been approved. Contact our agent.
Your SIM card will be deactivated today. Verify your identity: [link]
Win a luxury cruise! Answer one easy question and leave your number.
Work 1 hour a day, earn 4,000 a month. Limited places. Write to us on the messenger app.
We noticed a problem with your last payment. Fix it here to avoid a fee: [link]
Try our brain pills free for 7 days. Memory like a computer!
Hey, it's me, I lost my phone. Save this number and write me back quickly, it's urgent.
You have been selected for our loyalty reward: a coffee machine. Pay 2 for shipping.
Urgent! Your health insurance card expires. Renew online now: [link]
Get 1000 likes for your photo in 5 minutes. Cheap and safe!
Hello, I am a widow with a large inheritance and I need your help to move it.
Flash offer: unlimited movies for life, one payment of 19. Ends tonight!
Free psychic reading by phone. First minute free, then 2.99 per minute.
Congratulations shopper! Take our 30-second survey and get a 500 voucher: [link]
Stop paying too much for electricity. Switch today and get 200 cash. Reply SWITCH.
Your computer has been locked. Call the helpdesk now to unlock your files.
Become a millionaire from your sofa. This video will be deleted soon: [link]
Cheap replica handbags, 1:1 quality, worldwide shipping.
Last reminder: 3 packages are waiting for you at the depot. Confirm with a small fee: [link]
Singles over 50 are looking for you. Create a free profile today.
Reply YES to receive a personal loan of 5,000 in your account tomorrow.
Your account earned 320 in cashback. Withdraw before midnight: [link]
Big news! Our penny stock will explode on Monday. Buy now, thank us later.
Government notice: claim your energy bonus of 750. Fill in the form: [link]
Need a diploma fast? Real degrees without classes. Contact us.
Thank you for joining SuperFun Alerts. You will be charged 5 per week. Reply STOP to end.
Your photo was found on this website, is this you? [link]
Hurry, the first 50 callers get a free TV!
Burn belly fat while you sleep. Doctors are speechless.
We buy your house for cash in 24 hours, any condition. Call now.
Final warning: pay your outstanding fine of 85 or face court. Pay here: [link]
You won't believe this offer: 5 shirts for the price of a coffee!
Exclusive tip: this coin goes up 40x this month. Join our channel.
Your friend sent you a surprise gift! Open it here before it expires: [link]
Eliminate all your tax debt with one call. Act today.
FREE MINUTES! Text TALK and call abroad for nothing. 4 per week after trial.
We detected that your device is slow. Speed it up 300% with this tool: [link]
Hello winner! Your ticket number was drawn. Reply with your full name and address.
Boost your followers, boost your sales, guaranteed viral! Only 9.99.
Your warranty has run out. Extend it now and save 60%: [link]
Limited drop! Sneakers for 15 instead of 240. Pay today, delivery in 8 weeks: [link]
Dear parent, your child won a scholarship. Pay the small registration fee now.
Our system chose YOU for a paid online test. 80 per hour. Apply: [link]
Feeling lonely? Chat with models live, first message free."""
NORMAL2 = """The neighbour's cat is in our kitchen again.
Can you send me the address of the restaurant?
I put the contract on your desk, please sign page three.
We land at six, could you pick us up?
Don't wait for me with dinner, the meeting is taking longer.
Did the electrician say when he's coming back?
Happy new year to you and the family!
I've sent the invoice for the garden work, no rush.
The doctor says it's just a cold, I'll be fine.
Can you feed the fish tomorrow?
We need two more chairs for Saturday.
My train is stuck near the bridge, start without me.
The bakery on the corner closes at noon on Sundays.
Which size did you say, medium or large?
I have your umbrella, you left it at my place.
Practice is moved to the small hall today.
He's asleep in the car, we'll wait a bit before coming in.
Your parcel is with me, I'm home until eight. Regards, your neighbour from number 5.
Could you turn off the heating before you leave?
I loved the book you gave me, thank you!
The vet can see the dog at half past four.
What was the name of the song in the car?
We won two to one, I scored!
Please bring the blue folder to the meeting.
The flight was fine, the food was not.
I'll pay the phone bill this month, you paid the last one.
Are the tickets in your bag or mine?
Team lunch is at one, the new place across the street.
I can't talk now, I'm in the library.
Our son lost his first tooth today.
Could you lend me 20 until Friday?
The exam is in room 12, bring a calculator.
The bank sent the new card, it's in the drawer.
Thanks for picking up the kids.
I think I left my laptop charger in your office.
It's raining cats and dogs here, take the tram.
We're having soup tonight, is that okay?
The printer works again, someone had unplugged it.
Let's meet at the fountain at five.
I've changed my number, it's Anna from the choir.
The cake has nuts in it, just so you know.
Can you check whether the back door is locked?
My appointment at the tax office is on Tuesday morning.
You were right about the movie, it was far too long.
Grandpa is out of hospital, he's already complaining about the tea.
The delivery is between two and four, I'll stay home.
I got the discount because I'm a student, you should ask too.
What should I bring to the barbecue?
The password for the printer is the same as before.
See you on Monday, have a good weekend."""
REVIEWS_POS2 = """My father finally stopped complaining about his headphones after I gave him these.
We wore these boots in deep snow and our feet stayed warm.
A quiet little hotel with the best bed I've slept in for years.
The bread knife cuts tomatoes like air.
I've recommended this dentist to everyone at work.
The kids were quiet for two hours. That film is magic.
It took one evening to learn the program, and now I can't work without it.
The tent stood firm in a storm that flattened three others.
Not the prettiest toaster, but the toast is perfect every morning.
The waiter suggested a dish I'd never have ordered, and it was the best meal of the trip.
I'm on my third pair because I refuse to wear anything else.
The paint covers in one coat, just as promised.
Wonderful service on the phone, a real person who listened.
The story starts small and ends enormous.
I can finally hear what people say in films.
The shampoo saved my dry hair.
We got lost, called the host, and he came to fetch us with a smile.
My old bike feels new with these tyres.
Simple, sturdy and half the price of the big brands.
This cookbook has changed our evenings.
The museum was small, but I could have stayed all day.
It folds up tiny and opens in seconds.
Our toddler sleeps through the night since we bought this lamp.
The sauce is so good that I eat it with a spoon.
A brilliant little gadget I didn't know I needed.
I was late, they waited for me, and the trip was unforgettable.
After the repair it runs better than on the day I bought it.
The singer's voice gave me goosebumps.
No smell, no noise, no trouble.
The gloves are thin, but my hands were never cold.
Even the vegetarian in our group was delighted.
I've owned many pens, and this is the one I keep reaching for.
The instructor took away my fear of water in two lessons.
The screen is so clear that I noticed details I'd missed for years.
Worth the long drive and the early alarm.
My mother cried when she opened it, happy tears.
The jeans survived two summers on a building site.
You can taste that someone in this kitchen cares.
I expected to return it and ended up buying a second one.
The puzzle kept three generations busy all weekend.
The mattress arrived in a small box and turned into a cloud.
Honest advice, fair price, clean work.
It's been through the dishwasher a hundred times and still shines.
The final episode made the whole wait worthwhile.
My skin has calmed down for the first time in years.
The bus was on time, the driver friendly and the seats comfortable.
A tiny café with an enormous heart and excellent cake.
The drone landed itself when my battery ran low. Impressed!
It's rare that an advert tells the truth, but this one did.
If it ever breaks, I'll buy the same one again."""
REVIEWS_NEG2 = """The manual is in a language nobody in our house speaks.
I could have knitted a better sweater, and I can't knit.
The shower was either ice cold or boiling.
We ordered five dishes and sent back three.
The charger gets so hot that I unplug it every time I leave the room.
It took four emails to get a refund of six euros.
The audiobook reader sounds as bored as I was.
The wheels fell off the suitcase before we reached the gate.
The curtains are see-through, which the description forgot to mention.
My hair looked better before the haircut.
For a lens cleaner, it leaves impressive smears.
The game crashed and took my saved progress with it.
I asked for a window seat and got a wall.
The perfume is gone after ten minutes, which might be a blessing.
The shoes are a work of art until you walk in them.
The boss of the shop argued with us in front of everyone.
An hour in, I was checking my watch every five minutes.
The fridge hums so loudly that we close the kitchen door at night.
The cream did nothing except empty my wallet.
They advertised a sea view. You can see it if you lean out and believe.
My package went to another country and nobody cares.
The tape doesn't stick to anything except my fingers.
The course certificate has my name spelled wrong, twice.
The meat was grey and so was the mood in the place.
It scratches the floor it's supposed to protect.
Two of the six glasses arrived in pieces.
The remote only works if you stand right in front of the TV.
I've seen school plays with better acting.
The bag smells of fish and nobody can tell me why.
Support told me to buy the newer model instead.
The tap still drips, but now I'm 90 euros poorer.
The free trial was the most expensive thing I bought this year.
My neighbour bought the same one, and his is broken too.
The cushion went flat in a week.
We waited for the magic to start. It never did.
The sticker won't come off and the lid won't stay on.
Never again will I trust a five-star average.
The socks had holes before the first wash.
The guide forgot half the group at the castle.
It says unbreakable. It isn't.
The app drains my phone while doing nothing.
The portions are for dolls and the prices for kings.
The printer eats more paper than it prints.
My daughter was so disappointed that we threw it away together.
The website says in stock, the email says in six weeks.
The blade was blunt from the first day.
The sequel repeats every joke and none of the charm.
The towels felt like sandpaper.
After the last update the clock is wrong and the alarm is silent.
I'd rather walk than use this bike again."""
NEWS2 = {
"world": """The parliament rejected the peace plan by a narrow margin.
Protesters blocked the road to the airport for a third day.
The two presidents shook hands for the first time since the war.
A cyclone tore roofs off houses along the eastern coast.
The foreign ministry summoned the ambassador over the border incident.
Aid groups say the camp needs clean water within days.
The ruling party lost its majority after thirty years in power.
An explosion at a government building killed four people, officials said.
The new premier promised to end emergency rule.
Fishermen rescued survivors from a capsized migrant boat.
The high court overturned the ban on the opposition party.
Villagers returned home after the volcano fell silent.
A curfew was imposed in the capital following clashes.
The alliance agreed to send observers to the disputed region.
Tens of thousands marched for the release of the jailed journalist.
The drought has forced nomads to leave their grazing land.
The queen opened the new session of parliament.
Security forces freed the passengers of the hijacked bus.
The referendum on the new border will be held in June.
The mayor was arrested hours before the vote.
A train derailed near the frontier, and dozens were taken to hospital.
Envoys from five nations urged both sides to lay down their weapons.
The interim government set a date for elections.
Thousands queued for bread after the harvest failed.
The militia handed over its weapons in a public ceremony.""",
"sports": """The visitors scored twice in stoppage time to steal a draw.
The sprinter pulled up injured halfway down the track.
The home crowd booed as the team trailed at half-time.
She won her third title on clay this season.
The rookie threw for four touchdowns in his first start.
The umpire sent the batsman off after a long review.
The cyclist crashed on the descent but kept the leader's jersey.
The world champion pulled out of the tournament with a back problem.
The captain lifted the trophy in front of 60,000 fans.
The transfer window closes tonight, and the winger is still without a club.
The team will play the second leg without its suspended defender.
A photo finish decided the women's 100 metres.
The pitcher struck out eleven batters.
The island nation won its first Olympic medal, in judo.
The manager praised his young side after the goalless draw.
The jockey fell at the last fence while leading.
The rugby side named three new players for the tour.
The swimmer touched the wall a hundredth of a second ahead.
The ski jump was called off because of strong wind.
The centre grabbed twenty rebounds in the overtime win.
The club will move to a new stadium next year.
The darts final went to the deciding leg.
A fan ran onto the pitch and stopped play for five minutes.
The hosts crashed out of the cup against a third-division side.
The surfer scored a perfect ten on the final wave.""",
"business": """The coffee chain will open 200 new branches by the end of next year.
The pharmacy group issued a profit warning and its shares slumped.
Wages rose faster than prices for the first time in two years.
The bank's chairman stepped down after the failed takeover.
Factory orders fell sharply in February.
The cement maker sold its overseas unit to cut debt.
The budget airline ordered fifty new aircraft.
Gold reached a new high as investors looked for safety.
The trade surplus narrowed because exports weakened.
The online shop floated its shares at 14 each.
The paper mill will close in June, with the loss of 300 jobs.
The insurer raised premiums after a year of heavy claims.
The finance ministry plans to borrow less next year.
Two rival breweries are in talks about a merger.
The toy maker beat forecasts thanks to strong Christmas sales.
The stock market closed lower for the sixth day in a row.
The landlord of the shopping centre asked creditors for more time.
Farmers are demanding higher milk prices from the dairies.
The watchdog blocked the deal because it would reduce competition.
The shoe brand will move production back from overseas.
Rents for offices in the city centre fell by a tenth.
The company paid its boss a bonus despite the losses.
The cooperative returned part of its profit to its members.
Rising fuel costs ate into the haulier's margins.
The start-up raised 40 million from investors at a lower valuation.""",
"tech": """The new phone folds twice and fits in a shirt pocket.
Astronomers spotted a comet that comes from another star system.
The app translates menus as you point the camera at them.
A team grew tiny brain-like tissue to study memory.
The console maker delayed its next machine because of chip shortages.
Scientists taught bees to recognise a pattern of dots.
The browser extension hides spoilers automatically.
A fault in the cloud service knocked thousands of websites offline.
The rover found traces of an ancient lake on the red planet.
The keyboard learns how you type and corrects less over time.
Geneticists decoded the full genome of the snow leopard.
The company will shut down its old email service in spring.
An algorithm spotted early signs of disease in eye scans.
The robot vacuum now climbs low steps.
Researchers stored a film in strands of DNA.
The encryption flaw affects older versions of the chat program.
A solar-powered plane stayed in the air for sixty days.
The new graphics card needs its own power supply.
Marine biologists recorded a whale song never heard before.
The smart glasses show directions in front of your eyes.
The developers released the beta version for testers today.
A crystal grown in orbit could make computers faster.
The voice assistant understands two people speaking at once.
The dig uncovered a skull that rewrites the history of early humans.
The update broke the camera on some tablets, and a fix is on the way."""}
REVIEWS_DE_POS2 = """Mein Vater benutzt das Gerät täglich und ist rundum zufrieden.
Die Wanderschuhe haben zwei Wochen Alpen ohne eine Blase überstanden.
Ein kleines Hotel mit großem Herz.
Das Messer schneidet Tomaten hauchdünn.
Die Kinder waren zwei Stunden mucksmäuschenstill, der Film ist Zauberei.
Nach einem Abend hatte ich das Programm verstanden und will es nicht mehr hergeben.
Unser Zelt stand im Sturm wie ein Fels.
Der Kellner empfahl uns ein Gericht, das wir nie vergessen werden.
Das ist schon mein drittes Paar, andere kommen mir nicht mehr an die Füße.
Die Farbe deckt beim ersten Anstrich.
Am Telefon war ein echter Mensch, der zugehört und geholfen hat.
Meine trockenen Haare sind endlich wieder weich.
Der Gastgeber holte uns sogar vom Bahnhof ab.
Schlicht, stabil und halb so teuer wie die Konkurrenz.
Das Kochbuch hat unsere Abende verändert.
Das Museum ist klein, aber ich hätte den ganzen Tag bleiben können.
Seit wir diese Lampe haben, schläft unser Sohn durch.
Die Soße ist so gut, dass ich sie löffeln könnte.
Nach der Reparatur läuft das Rad besser als neu.
Bei ihrer Stimme bekam ich Gänsehaut.
Kein Geruch, kein Lärm, kein Ärger.
Die Lehrerin hat mir in zwei Stunden die Angst vor dem Wasser genommen.
Das Bild ist so scharf, dass ich neue Details entdecke.
Die lange Fahrt hat sich absolut gelohnt.
Meine Mutter hat sich riesig darüber gefreut.
Die Hose hat zwei Sommer auf der Baustelle überlebt.
Man schmeckt, dass hier mit Liebe gekocht wird.
Ich wollte es zurückschicken und habe stattdessen ein zweites gekauft.
Das Puzzle hat drei Generationen ein ganzes Wochenende beschäftigt.
Ehrliche Beratung, fairer Preis, saubere Arbeit.
Hundertmal in der Spülmaschine und glänzt immer noch.
Das Finale hat das lange Warten mehr als entschädigt.
Der Bus war pünktlich und der Fahrer freundlich.
Ein winziges Café mit fantastischem Kuchen.
Selten hält eine Werbung, was sie verspricht, hier schon.
Die Heizdecke ist an kalten Abenden ein Segen.
Der Drucker war in drei Minuten eingerichtet.
So bequem habe ich noch nie gesessen.
Das Konzert war jeden Kilometer Anreise wert.
Die Zahnärztin war einfühlsam und es tat überhaupt nicht weh.
Das Radio hat einen warmen, vollen Klang.
Mein Hund frisst das Futter mit Begeisterung.
Die Jacke ist federleicht und trotzdem warm.
Wir wurden empfangen wie alte Freunde.
Das Werkzeug liegt gut in der Hand und hält ewig.
Endlich eine Uhr, die ich ohne Brille lesen kann.
Der Roman hat mich tief berührt.
Die Bettwäsche fühlt sich an wie im Luxushotel.
Mit dieser Pfanne gelingt sogar mir ein Omelett.
Wenn es je kaputtgeht, kaufe ich genau dasselbe wieder."""
REVIEWS_DE_NEG2 = """Die Dusche war entweder eiskalt oder kochend heiß.
Von fünf Gerichten haben wir drei zurückgehen lassen.
Das Ladegerät wird so heiß, dass ich es nie allein lasse.
Vier E-Mails für eine Erstattung von sechs Euro.
Die Rollen am Koffer brachen noch vor dem Einchecken ab.
Die Vorhänge sind durchsichtig, davon stand nichts in der Beschreibung.
Vor dem Friseurbesuch sahen meine Haare besser aus.
Das Spiel ist abgestürzt und mein Spielstand ist weg.
Das Parfüm ist nach zehn Minuten verflogen.
Die Schuhe sehen toll aus, bis man damit läuft.
Nach einer Stunde habe ich nur noch auf die Uhr geschaut.
Der Kühlschrank brummt so laut, dass wir nachts die Tür schließen.
Die Creme hat nur meinen Geldbeutel leerer gemacht.
Meerblick gab es nur, wenn man sich weit aus dem Fenster lehnte.
Mein Paket ist im falschen Land und keinen interessiert es.
Das Klebeband klebt überall, nur nicht dort, wo es soll.
Das Fleisch war grau und die Stimmung auch.
Zwei von sechs Gläsern kamen in Scherben an.
Die Fernbedienung funktioniert nur direkt vor dem Fernseher.
Im Schultheater wird besser gespielt.
Die Tasche stinkt nach Fisch.
Der Wasserhahn tropft immer noch, aber ich bin 90 Euro ärmer.
Das kostenlose Probeabo war mein teuerster Kauf in diesem Jahr.
Das Kissen war nach einer Woche platt.
Wir haben auf den Zauber gewartet, er kam nicht.
Der Deckel hält nicht und der Aufkleber geht nicht ab.
Die Socken hatten schon vor der ersten Wäsche Löcher.
Der Reiseleiter hat die halbe Gruppe vergessen.
Angeblich unzerbrechlich, nach einem Sturz war es hin.
Winzige Portionen zu königlichen Preisen.
Der Drucker frisst mehr Papier, als er bedruckt.
Meine Tochter war so enttäuscht, dass sie geweint hat.
Auf der Webseite steht lieferbar, in der Mail steht sechs Wochen.
Die Klinge war vom ersten Tag an stumpf.
Die Handtücher waren hart wie Schmirgelpapier.
Seit dem letzten Update geht die Uhr falsch.
Der Chef hat uns vor allen Gästen angeschrien.
Die Fotos sind unscharf und viel zu dunkel.
Für so einen Service schäme ich mich fremd.
Das Kleid ging bei der ersten Wäsche ein.
Statt Ruhe gab es die ganze Nacht Baustellenlärm.
Das Radio rauscht, egal welchen Sender ich einstelle.
Der Kleber löst sich und die ganze Rückseite fällt ab.
Niemand konnte mir sagen, wann mein Geld zurückkommt.
Das Konzert begann zwei Stunden zu spät und dauerte vierzig Minuten.
Die Jacke ist so dünn, dass ich darin friere.
Der Roman plätschert vor sich hin und hört einfach auf.
Die Lehrerin war schlecht vorbereitet und ständig am Handy.
Mein Hund rührt das Futter nicht an.
Nie wieder vertraue ich auf Sternebewertungen."""

# all questions per job: answer -> list of texts
_j = lambda *t: "\n".join(t).split("\n")
EXAM = {
    "spam": dict(spam=_j(SPAM, SPAM2), normal=_j(NORMAL, NORMAL2)),
    "emotion": {k: _j(EMOTION[k], EMOTION2[k]) for k in EMOTION},
    "reviews": dict(positive=_j(REVIEWS_POS, REVIEWS_POS2), negative=_j(REVIEWS_NEG, REVIEWS_NEG2)),
    "news": {k: _j(NEWS[k], NEWS2[k]) for k in NEWS},
    "german": dict(positive=_j(REVIEWS_DE_POS, REVIEWS_DE_POS2), negative=_j(REVIEWS_DE_NEG, REVIEWS_DE_NEG2)),
}
