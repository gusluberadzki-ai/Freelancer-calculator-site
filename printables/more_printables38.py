# Round 44 printables. exec()'d by build_round.py. Reuses all helpers from more_printables37.py (which pulls in 36, 35...).
_s37 = (HERE / "more_printables37.py").read_text(); exec(_s37[:_s37.rindex("PRODUCTS = [")])
_r.seed(44)
def _m(x): return f"−{-x}" if x < 0 else str(x)
def _lines1(qs, fs=13): return _qgrid(qs, 1, fs)

# 1. Kakurasu
def _kk_svg(p, sol=False):
    N = p["N"]; S = 50; o = ""; sh = {(r, c - 1) for r, cs in enumerate(p["sol"]) for c in cs}
    for r in range(N):
        for c in range(N):
            o += f'<rect x="{(c + 1) * S}" y="{(r + 1) * S}" width="{S}" height="{S}" fill="{"var(--c)" if sol and (r, c) in sh else "#fff"}" stroke="#868e96" stroke-width="1.2"/>'
            if sol and (r, c) not in sh: o += f'<text x="{(c + 1.5) * S}" y="{(r + 1.5) * S + 8}" font-size="22" fill="#ced4da" text-anchor="middle" font-family="sans-serif">×</text>'
    o += f'<rect x="{S}" y="{S}" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="3"/>'
    for i in range(N):
        o += f'<text x="{(i + 1.5) * S}" y="{S * 0.68}" font-size="19" fill="#868e96" text-anchor="middle" font-family="sans-serif">{i + 1}</text>'
        o += f'<text x="{S * 0.5}" y="{(i + 1.5) * S + 7}" font-size="19" fill="#868e96" text-anchor="middle" font-family="sans-serif">{i + 1}</text>'
        o += f'<text x="{(N + 1) * S + 22}" y="{(i + 1.5) * S + 9}" font-size="25" font-weight="700" text-anchor="middle" font-family="sans-serif">{p["rows"][i]}</text>'
        o += f'<text x="{(i + 1.5) * S}" y="{(N + 1) * S + 32}" font-size="25" font-weight="700" text-anchor="middle" font-family="sans-serif">{p["cols"][i]}</text>'
    return f'<svg viewBox="0 0 {(N + 1) * S + 48} {(N + 1) * S + 44}" style="width:100%;height:100%;display:block">{o}</svg>'
def kakurasu():
    P = _json.load(open(HERE / "kakurasu_round44.json")); lev = {5: "Easy", 6: "Medium", 7: "Hard"}
    ex = {"N": 3, "rows": [4, 2, 3], "cols": [1, 2, 4], "sol": [[1, 3], [2], [3]]}
    intro = pg("Kakurasu Puzzles", f"{len(P)} puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Shade some squares in the grid:<br>1. Each square is worth the small grey number above its column when you add up a <b>row</b>.<br>2. Each square is worth the small grey number beside its row when you add up a <b>column</b>.<br>3. The bold number at the end of each row and column is the total of its shaded squares.<br>Every puzzle has exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· A total of 1 means only the first square is shaded; the biggest possible total means every square is shaded.<br>· Write the ways to make each total in the margin: in a 5-wide row, 6 can be 1+5, 2+4 or 1+2+3.<br>· Put a small cross in squares you know are empty, and check each choice against the columns.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example (3 × 3)</div><div style="width:130pt;height:130pt">{_kk_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:130pt;height:130pt">{_kk_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–10|Easy|5 × 5", "11–20|Medium|6 × 6", "21–30|Hard|7 × 7"], 24, True))
    pages = [intro]
    for i in range(0, len(P), 2):
        pair = P[i:i + 2]; p = pair[0]
        pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']}", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_kk_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>'))
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_kk_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

# 2. Grammar
def grammar():
    sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=1, fs=13): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + _qgrid(qs, cols, fs))); ans.append((t, a))
    S1 = [("The dog chased the ball.", "dog, ball"), ("My sister has a red bike.", "sister, bike"), ("The baker made bread and cakes.", "baker, bread, cakes"), ("A bird sat on the fence.", "bird, fence"), ("We ate apples in the garden.", "apples, garden"),
          ("The teacher read a story.", "teacher, story"), ("Grandad lost his glasses.", "Grandad, glasses"), ("The cat slept on the sofa.", "cat, sofa"), ("Paris is a big city.", "Paris, city"), ("The children played with a kite.", "children, kite"),
          ("A frog jumped into the pond.", "frog, pond"), ("Sam put his coat on the chair.", "Sam, coat, chair"), ("The farmer milked the cows.", "farmer, cows"), ("Our school has a library.", "school, library"), ("The rain fell on the roof.", "rain, roof"), ("Mia gave her friend a present.", "Mia, friend, present")]
    add("Nouns", "A noun is a person, place, animal or thing: girl, London, dog, table.", "Underline every noun in each sentence, then write them on the line.", [f"{s} &nbsp; <span class='small'>Nouns:</span> _______________" for s, _ in S1], [a for _, a in S1])
    S2 = [("my friend lives in london.", "My, London"), ("we went to spain in july.", "We, Spain, July"), ("tom and lily play football.", "Tom, Lily"), ("the river thames is long.", "The, River Thames"), ("on monday i have swimming.", "On, Monday, I"),
          ("our dog is called max.", "Our, Max"), ("mrs patel is my teacher.", "Mrs Patel"), ("we visited paris on friday.", "We, Paris, Friday"), ("ben was born in march.", "Ben, March"), ("the eiffel tower is in france.", "The, Eiffel Tower, France"),
          ("i read a book about africa.", "I, Africa"), ("my birthday is in december.", "My, December"), ("grandma lives in scotland.", "Grandma, Scotland"), ("can zara come on saturday?", "Can, Zara, Saturday")]
    add("Proper nouns and capital letters", "Names of people, places, days and months are proper nouns and always start with a capital letter. So does the first word of a sentence, and the word I.", "Write each sentence again with capital letters in the right places.", [f"{s}<br>______________________________________________" for s, _ in S2], [f"Capitals: {a}" for _, a in S2], fs=12.5)
    S3 = [("The boy kicked the ball.", "kicked"), ("Birds fly south in winter.", "fly"), ("She sings in the choir.", "sings"), ("We swam in the sea.", "swam"), ("The baby cried all night.", "cried"), ("Dad cooks dinner every day.", "cooks"),
          ("The horse galloped across the field.", "galloped"), ("I write in my diary.", "write"), ("The sun shines brightly.", "shines"), ("They built a sandcastle.", "built"), ("The cat drank the milk.", "drank"), ("Leo climbed the tree.", "climbed"),
          ("The bell rang loudly.", "rang"), ("My mum drives a van.", "drives"), ("The leaves fell from the tree.", "fell"), ("We laughed at the joke.", "laughed")]
    add("Verbs", "A verb is a doing or being word: run, jump, think, is. Ask: what is someone or something doing?", "Circle the verb in each sentence and write it on the line.", [f"{s} &nbsp; <span class='small'>Verb:</span> __________" for s, _ in S3], [a for _, a in S3])
    S4 = [("The tall giraffe ate leaves.", "tall"), ("I have a fluffy, white rabbit.", "fluffy, white"), ("The old house was dark.", "old, dark"), ("She wore a beautiful dress.", "beautiful"), ("The hungry lion roared.", "hungry"), ("We saw a huge, grey whale.", "huge, grey"),
          ("My new shoes are shiny.", "new, shiny"), ("The cold wind blew.", "cold"), ("He told a funny story.", "funny"), ("The tiny ant carried a crumb.", "tiny"), ("It was a sunny, warm day.", "sunny, warm"), ("The soup was hot and tasty.", "hot, tasty"),
          ("A noisy crowd cheered.", "noisy"), ("The brave knight rode a black horse.", "brave, black")]
    add("Adjectives", "An adjective describes a noun: a <b>red</b> car, a <b>happy</b> girl. Adjectives tell you what something is like.", "Underline the adjectives in each sentence and write them on the line.", [f"{s} &nbsp; <span class='small'>Adjectives:</span> _______________" for s, _ in S4], [a for _, a in S4])
    S5 = [("quick", "quickly"), ("slow", "slowly"), ("quiet", "quietly"), ("happy", "happily"), ("loud", "loudly"), ("careful", "carefully"), ("easy", "easily"), ("sad", "sadly"), ("gentle", "gently"), ("angry", "angrily"), ("brave", "bravely"), ("soft", "softly"),
          ("busy", "busily"), ("kind", "kindly"), ("lucky", "luckily"), ("polite", "politely"), ("sudden", "suddenly"), ("noisy", "noisily"), ("simple", "simply"), ("neat", "neatly")]
    add("Adverbs", "An adverb tells you how something is done: she ran <b>quickly</b>. Most add -ly. If the word ends in y, change y to i first (happy → happily). Words ending in -le drop the e (gentle → gently).", "Turn each adjective into an adverb.", [f"{a} → __________________" for a, _ in S5], [b for _, b in S5], cols=2, fs=14)
    S6 = [("<u>Tom</u> is my brother.", "He"), ("<u>Sara</u> likes pizza.", "She"), ("<u>The dog</u> wagged its tail.", "It"), ("<u>Ben and I</u> went to the park.", "We"), ("Mum gave <u>Ella</u> a hug.", "her"), ("<u>The children</u> are playing.", "They"),
          ("I saw <u>Max</u> at school.", "him"), ("Can you help <u>Ali and me</u>?", "us"), ("<u>The book</u> is on the table.", "It"), ("Dad called <u>the boys</u>.", "them"), ("<u>My aunt</u> lives in Wales.", "She"), ("Give the ball to <u>Jack</u>.", "him"),
          ("<u>Lucy and Kai</u> are twins.", "They"), ("The teacher thanked <u>Priya</u>.", "her")]
    add("Pronouns", "Pronouns take the place of nouns so we don't repeat them: he, she, it, we, they, him, her, us, them.", "Which pronoun could replace the underlined words? Write it on the line.", [f"{s} &nbsp; → __________" for s, _ in S6], [a for _, a in S6])
    S7 = [("go", "went"), ("see", "saw"), ("eat", "ate"), ("run", "ran"), ("swim", "swam"), ("write", "wrote"), ("take", "took"), ("make", "made"), ("buy", "bought"), ("think", "thought"), ("sing", "sang"), ("come", "came"),
          ("give", "gave"), ("drink", "drank"), ("fly", "flew"), ("catch", "caught"), ("break", "broke"), ("sleep", "slept"), ("teach", "taught"), ("find", "found")]
    add("Past tense: tricky verbs", "Most verbs add -ed for the past (walk → walked), but many common verbs change in their own way: go → went.", "Write the past tense of each verb. Then use three of them in sentences on the back.", [f"Today I {a}. Yesterday I __________." for a, _ in S7], [b for _, b in S7], cols=2, fs=12.5)
    S8 = [("cat", "cats"), ("box", "boxes"), ("baby", "babies"), ("bus", "buses"), ("leaf", "leaves"), ("child", "children"), ("dish", "dishes"), ("mouse", "mice"), ("toy", "toys"), ("church", "churches"), ("knife", "knives"), ("foot", "feet"),
          ("city", "cities"), ("tooth", "teeth"), ("fox", "foxes"), ("woman", "women"), ("day", "days"), ("sheep", "sheep"), ("wolf", "wolves"), ("lady", "ladies")]
    add("Plurals", "Most nouns add -s. Add -es after s, x, sh, ch. Consonant + y → -ies (baby → babies). Many f words → -ves. Some are irregular: child → children.", "Write the plural of each noun.", [f"one {a} → two __________" for a, _ in S8], [b for _, b in S8], cols=2, fs=14)
    S9 = [("The dogs (is / are) barking.", "are"), ("She (has / have) a cat.", "has"), ("We (was / were) late.", "were"), ("My brother (play / plays) chess.", "plays"), ("They (go / goes) to school by bus.", "go"), ("The cake (taste / tastes) good.", "tastes"),
          ("I (am / is) ten years old.", "am"), ("You (was / were) right.", "were"), ("The birds (sing / sings) every morning.", "sing"), ("He (don't / doesn't) like peas.", "doesn't"), ("There (is / are) three apples.", "are"), ("Each child (has / have) a book.", "has"),
          ("Ben and Zoe (live / lives) next door.", "live"), ("The team (was / were) very happy.", "was"), ("It (rain / rains) a lot here.", "rains"), ("My shoes (is / are) muddy.", "are")]
    add("Subject and verb agreement", "The verb must match who is doing it: one dog <b>is</b>, two dogs <b>are</b>. He/she/it usually adds -s: she <b>runs</b>, they <b>run</b>.", "Circle the correct word in brackets.", [s for s, _ in S9], [a for _, a in S9])
    S10 = [("I wanted to play outside ___ it was raining.", "but"), ("We had fish ___ chips for tea.", "and"), ("She was tired ___ she went to bed.", "so"), ("Would you like juice ___ milk?", "or"), ("He wore a coat ___ it was cold.", "because"), ("I like cats ___ dogs.", "and"),
          ("The film was long ___ it was fun.", "but"), ("We stayed in ___ it was snowing.", "because"), ("It was sunny ___ we went to the beach.", "so"), ("You can walk ___ take the bus.", "or"), ("Leo was hungry ___ he ate a sandwich.", "so"), ("I tried hard ___ I didn't win.", "but"),
          ("The baby smiled ___ laughed.", "and"), ("We ran ___ we were late.", "because")]
    add("Conjunctions", "Conjunctions join ideas: <b>and</b> (adds), <b>but</b> (contrasts), <b>so</b> (result), <b>because</b> (reason), <b>or</b> (choice).", "Write and, but, so, because or or to join each sentence.", [s.replace("___", "__________") for s, _ in S10], [a for _, a in S10])
    S11 = ["apple", "dog", "egg", "umbrella", "house", "orange", "car", "ice cream", "elephant", "book", "owl", "hour", "igloo", "tree", "unicorn", "ant", "hat", "octopus", "banana", "island"]
    A11 = ["an", "a", "an", "an", "a", "an", "a", "an", "an", "a", "an", "an", "an", "a", "a", "an", "a", "an", "a", "an"]
    add("A or an?", "Use <b>an</b> before a vowel <i>sound</i> (an apple, an hour) and <b>a</b> before a consonant sound (a dog, a unicorn, because unicorn starts with a 'yoo' sound).", "Write a or an in front of each word.", [f"______ {w}" for w in S11], [f"{a} {w}" for a, w in zip(A11, S11)], cols=2, fs=15)
    S12 = [("big", "bigger", "biggest"), ("small", "smaller", "smallest"), ("happy", "happier", "happiest"), ("tall", "taller", "tallest"), ("good", "better", "best"), ("bad", "worse", "worst"), ("hot", "hotter", "hottest"), ("funny", "funnier", "funniest"),
           ("fast", "faster", "fastest"), ("beautiful", "more beautiful", "most beautiful"), ("nice", "nicer", "nicest"), ("thin", "thinner", "thinnest"), ("busy", "busier", "busiest"), ("exciting", "more exciting", "most exciting")]
    add("Comparing: -er and -est", "Add -er to compare two things (taller) and -est for the most (tallest). Double a final consonant after a short vowel (big → bigger). Long words use more and most. Good and bad are irregular.", "Fill in the table.", [f'<span style="width:120pt">{a}</span> __________________ &nbsp; __________________' for a, _, _ in S12], [f"{b}, {c}" for _, b, c in S12], fs=14)
    intro = _intro("Grammar Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 6 to 10, each starting with a short rule: nouns, proper nouns and capitals, verbs, adjectives, adverbs, pronouns, irregular past tense, plurals, subject–verb agreement, conjunctions, a or an, and comparing with -er and -est, plus answers and a certificate.",
                   ["Read the rule box together and make up an example of your own before starting.", "Say each sentence out loud: it often sounds wrong when the grammar is wrong.", "Use a coloured pencil for underlining and circling."], ans, rows=20)
    return [intro] + sheets + _ans_pages("Answers", ans, 6) + [cert("GRAMMAR", "Grammar star!", "for finishing all the grammar sheets")]

# 3. Punctuation
def punctuation():
    sheets = []; ans = []
    def add(t, tip, inst, qs, a, fs=12.5, gap=True): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + _qgrid([q + ("<br>_______________________________________________" if gap else "") for q in qs], 1, fs))); ans.append((t, a))
    P1 = [("the cat is asleep", "The cat is asleep."), ("we went to the park", "We went to the park."), ("my name is amy", "My name is Amy."), ("it is raining today", "It is raining today."), ("i like to read books", "I like to read books."),
          ("sam has a new puppy", "Sam has a new puppy."), ("the bus was late again", "The bus was late again."), ("on tuesday we have art", "On Tuesday we have art."), ("my dad works in leeds", "My dad works in Leeds."), ("the ice cream melted", "The ice cream melted.")]
    add("Capital letters and full stops", "A sentence starts with a capital letter and ends with a full stop. Names, places, days and the word I always have capitals.", "Write each sentence correctly.", [a for a, _ in P1], [b for _, b in P1])
    P2 = [("What time is it", "?"), ("Watch out", "!"), ("I live in a flat", "."), ("Where are my shoes", "?"), ("What a lovely surprise", "!"), ("We are going swimming", "."), ("Can I have a biscuit", "?"), ("Ouch, that hurt", "!"), ("Do you like spiders", "?"),
          ("The shop is closed", "."), ("How old are you", "?"), ("Help me", "!"), ("The film starts at six", "."), ("Why is the sky blue", "?"), ("Hooray, we won", "!"), ("Is it your birthday", "?")]
    add("Full stop, question mark or exclamation mark?", "Use <b>.</b> for a statement, <b>?</b> for a question, and <b>!</b> for strong feelings, surprise or a command shouted out.", "Add the right punctuation mark to the end of each sentence.", [f"{a} ____" for a, _ in P2], [f"{a}{b}" for a, b in P2], fs=14, gap=False)
    P3 = [("I bought apples pears bananas and grapes.", "I bought apples, pears, bananas and grapes."), ("We need eggs flour and milk.", "We need eggs, flour and milk."), ("My pets are a dog a cat and a fish.", "My pets are a dog, a cat and a fish."),
          ("Red yellow and blue are colours.", "Red, yellow and blue are colours."), ("Pack your hat coat gloves and scarf.", "Pack your hat, coat, gloves and scarf."), ("Tom Ali Grace and Ben came to my party.", "Tom, Ali, Grace and Ben came to my party."),
          ("At the zoo we saw lions tigers zebras and monkeys.", "At the zoo we saw lions, tigers, zebras and monkeys."), ("I can swim skip run and jump.", "I can swim, skip, run and jump."), ("Mon Tue and Wed are school days.", "Mon, Tue and Wed are school days."), ("She likes painting singing and dancing.", "She likes painting, singing and dancing.")]
    add("Commas in lists", "Put a comma between items in a list. Before the last item, use <b>and</b> or <b>or</b> instead of a comma.", "Add the missing commas. Write the sentence correctly.", [a for a, _ in P3], [b for _, b in P3])
    P4 = [("do not", "don't"), ("I am", "I'm"), ("can not", "can't"), ("it is", "it's"), ("we are", "we're"), ("they have", "they've"), ("she is", "she's"), ("I will", "I'll"), ("did not", "didn't"), ("you are", "you're"), ("would not", "wouldn't"), ("he will", "he'll"),
          ("let us", "let's"), ("is not", "isn't"), ("we have", "we've"), ("I would", "I'd"), ("could not", "couldn't"), ("they are", "they're"), ("was not", "wasn't"), ("will not", "won't")]
    add("Apostrophes: short forms", "When two words are squashed together, an apostrophe shows where letters are missing: do not → don't (the o is missing). Will not is special: won't.", "Write the short form of each pair of words.", [f"{a} → __________" for a, _ in P4], [b for _, b in P4], fs=14, gap=False)
    sheets[-1] = sheets[-1].replace("grid-template-columns:repeat(1,1fr)", "grid-template-columns:repeat(2,1fr)")
    P5 = [("the bone belonging to the dog", "the dog's bone"), ("the hat belonging to Sam", "Sam's hat"), ("the toys belonging to the baby", "the baby's toys"), ("the car belonging to my mum", "my mum's car"), ("the tail belonging to the cat", "the cat's tail"),
          ("the bikes belonging to the boys", "the boys' bikes"), ("the coats belonging to the girls", "the girls' coats"), ("the books belonging to the children", "the children's books"), ("the nest belonging to the bird", "the bird's nest"), ("the classroom belonging to the teachers", "the teachers' classroom"),
          ("the house belonging to James", "James's house (or James' house)"), ("the hats belonging to the men", "the men's hats")]
    add("Apostrophes: belonging", "To show something belongs to one owner, add <b>'s</b> (the dog's bone). For a plural ending in s, just add <b>'</b> (the girls' coats). Plurals not ending in s add <b>'s</b> (the children's books).", "Write each phrase the short way, using an apostrophe.", [f"{a} → ______________________" for a, _ in P5], [b for _, b in P5], fs=13.5, gap=False)
    P6 = [("(Its / It's) a lovely day.", "It's"), ("The dog wagged (its / it's) tail.", "its"), ("(Your / You're) my best friend.", "You're"), ("Is this (your / you're) bag?", "your"), ("(There / Their / They're) house is big.", "Their"), ("Put the box over (there / their / they're).", "there"),
          ("(There / Their / They're) going to the beach.", "They're"), ("(Its / It's) time for bed.", "It's"), ("The bird hurt (its / it's) wing.", "its"), ("(Your / You're) shoes are untied.", "Your"), ("I think (your / you're) right.", "you're"), ("(There / Their / They're) is a spider!", "There"),
          ("The children ate (there / their / they're) lunch.", "their"), ("(Its / It's) been raining all day.", "It's")]
    add("Tricky pairs: its/it's, your/you're, there/their/they're", "<b>it's</b> = it is; <b>you're</b> = you are; <b>they're</b> = they are. Try saying the long form: if it makes sense, use the apostrophe. <b>their</b> = belongs to them; <b>there</b> = a place.", "Circle the correct word.", [a for a, _ in P6], [b for _, b in P6], fs=14, gap=False)
    P7 = [("Can I come too? asked Leo.", '"Can I come too?" asked Leo.'), ("It's cold outside, said Mum.", '"It\'s cold outside," said Mum.'), ("Grace shouted, Look at that!", 'Grace shouted, "Look at that!"'), ("I love pizza, said Ben.", '"I love pizza," said Ben.'),
          ("Where is my pen? asked Mia.", '"Where is my pen?" asked Mia.'), ("The teacher said, Line up please.", 'The teacher said, "Line up please."'), ("Hurry up! called Dad.", '"Hurry up!" called Dad.'), ("Zoe whispered, I have a secret.", 'Zoe whispered, "I have a secret."')]
    add("Speech marks", "Speech marks (inverted commas) go around the words someone actually says. Punctuation at the end of the speech goes <b>inside</b> the speech marks: \"Hello,\" said Sam.", "Write each sentence again with speech marks in the right places.", [a for a, _ in P7], [b for _, b in P7])
    P8 = [("After lunch we played outside.", "After lunch, we played outside."), ("Suddenly the lights went out.", "Suddenly, the lights went out."), ("In the morning I brush my teeth.", "In the morning, I brush my teeth."), ("Later that day it snowed.", "Later that day, it snowed."),
          ("Quietly the cat crept closer.", "Quietly, the cat crept closer."), ("At the park we fed the ducks.", "At the park, we fed the ducks."), ("Before bed I read a story.", "Before bed, I read a story."), ("Without a sound the owl flew away.", "Without a sound, the owl flew away."),
          ("Last summer we went camping.", "Last summer, we went camping."), ("Under the bed I found my sock.", "Under the bed, I found my sock.")]
    add("Commas after opening words", "When a sentence starts with words that say when, where or how (a fronted adverbial), put a comma after them: <b>After school,</b> we went home.", "Add the missing comma and write the sentence correctly.", [a for a, _ in P8], [b for _, b in P8])
    P9 = [("my friend jack lives in york", "My friend Jack lives in York."), ("where did you put the keys", "Where did you put the keys?"), ("we need pens pencils and glue", "We need pens, pencils and glue."), ("i cant find my coat", "I can't find my coat."),
          ("whats the time asked tom", '"What\'s the time?" asked Tom.'), ("the dogs ball is under the table", "The dog's ball is under the table."), ("on friday we are going to wales", "On Friday, we are going to Wales."), ("wow that was amazing", "Wow, that was amazing!")]
    add("Fix the mistakes", "Check every sentence for: capital letters, end punctuation, commas, apostrophes and speech marks.", "Each sentence has no punctuation. Write it out correctly.", [a for a, _ in P9], [b for _, b in P9])
    intro = _intro("Punctuation Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 6 to 11, each with a short rule box: capital letters and full stops, question and exclamation marks, commas in lists, apostrophes for short forms and belonging, its/it's and other tricky pairs, speech marks, commas after opening words, and a fix-the-mistakes challenge, plus answers and a certificate.",
                   ["Read each sentence out loud: pauses often show where commas go.", "Check your own work with a different coloured pen before looking at the answers.", "Spot punctuation in your reading book and talk about why it's there."], ans, rows=20)
    return [intro] + sheets + _ans_pages("Answers", ans, 4) + [cert("PUNCTUATION", "Punctuation pro!", "for finishing all the punctuation sheets")]

# 4. Negative numbers
def negatives():
    rnd = _r.Random(4404); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=2, fs=15, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    def nl(lo, hi, marks=None):
        W = 520; n = hi - lo; o = f'<line x1="10" y1="30" x2="{W - 10}" y2="30" stroke="#222" stroke-width="2"/>'
        for k in range(n + 1):
            x = 20 + k * (W - 40) / n; v = lo + k
            o += f'<line x1="{x}" y1="{22 if v else 16}" x2="{x}" y2="{38 if v else 44}" stroke="#222" stroke-width="{1.5 if v else 3}"/><text x="{x}" y="60" font-size="15" text-anchor="middle" font-family="sans-serif">{_m(v)}</text>'
        return f'<svg viewBox="0 0 {W} 70" style="width:100%;display:block">{o}</svg>'
    qs = []; a = []
    for _ in range(12):
        st = rnd.randint(-15, -2); d = rnd.choice([1, 1, 2, 3, 5]) * rnd.choice([1, -1]); seq = [st + d * k for k in range(7)]; hid = sorted(rnd.sample(range(1, 7), 3))
        qs.append(", ".join("____" if k in hid else _m(v) for k, v in enumerate(seq))); a.append(", ".join(_m(seq[k]) for k in hid))
    add("Counting through zero", "Below zero the numbers get <i>smaller</i> as they get further away: −8 is less than −3. Counting on from −3 by 2s: −3, −1, 1, 3.", "Fill in the missing numbers in each sequence.", qs, a, cols=1, fs=15, extra='<div class="box" style="flex:none;margin-bottom:6pt">' + nl(-10, 10) + '</div>')
    qs = []; a = []
    for _ in range(20):
        x, y = rnd.sample(range(-20, 21), 2); x = x if rnd.random() < 0.7 else -abs(x); y = y if rnd.random() < 0.7 else -abs(y)
        if x == y: y += 1
        qs.append(f"{_m(x)} &nbsp; ○ &nbsp; {_m(y)}"); a.append(f"{_m(x)} {'<' if x < y else '>'} {_m(y)}")
    add("Greater or less?", "The number further to the right on a number line is bigger. −2 > −7 because −2 is closer to zero. Write &lt; (less than) or &gt; (greater than).", "Write &lt; or &gt; in each circle.", qs, a, cols=2, fs=16)
    qs = []; a = []
    for _ in range(10):
        s = rnd.sample(range(-25, 26), 5); s = [v if rnd.random() < 0.6 else -abs(v) for v in s]
        while len(set(s)) < 5: s = [v + rnd.randint(1, 3) for v in s]
        qs.append(", &nbsp;".join(_m(v) for v in s) + " &nbsp; → &nbsp; ____________________________"); a.append(", ".join(_m(v) for v in sorted(s)))
    add("Ordering", "Put the negatives first, starting with the one furthest from zero: −9, −4, −1, 0, 3, 8.", "Write each set in order from smallest to largest.", qs, a, cols=1, fs=14.5)
    qs = []; a = []; seen = set()
    while len(qs) < 20:
        x = rnd.randint(-12, 8); y = rnd.randint(1, 12)
        if x >= 0 and x + y > 0 and rnd.random() < 0.6: continue
        if (x, y) in seen: continue
        seen.add((x, y)); qs.append(f"{_m(x)} + {y} = ______"); a.append(_m(x + y))
    add("Adding (moving up)", "Adding a positive number moves you to the right (up) on the number line: −5 + 8 → count up 5 to reach 0, then 3 more = 3.", "Work out each sum. Use the number line to help.", qs, a, extra='<div class="box" style="flex:none;margin-bottom:6pt">' + nl(-12, 12) + '</div>')
    qs = []; a = []; seen = set()
    while len(qs) < 20:
        x = rnd.randint(-8, 10); y = rnd.randint(2, 14)
        if x - y >= 0 or (x, y) in seen: continue
        seen.add((x, y)); qs.append(f"{_m(x)} − {y} = ______"); a.append(_m(x - y))
    add("Subtracting (moving down)", "Taking away moves you to the left (down): 4 − 9 → count down 4 to reach 0, then 5 more = −5.", "Work out each subtraction.", qs, a, extra='<div class="box" style="flex:none;margin-bottom:6pt">' + nl(-12, 12) + '</div>')
    CT = ["London", "Oslo", "Moscow", "Cairo", "Toronto", "Reykjavik", "Sydney", "Helsinki", "Beijing", "Madrid"]; TT = [4, -6, -12, 19, -9, -2, 23, -15, -5, 10]
    tbl = '<div class="box" style="flex:none;margin-bottom:6pt"><table style="width:100%;border-collapse:collapse;font-size:12.5pt;text-align:center"><tr>' + "".join(f'<th style="border:1pt solid #ccc;padding:3pt">{c}</th>' for c in CT) + '</tr><tr>' + "".join(f'<td style="border:1pt solid #ccc;padding:3pt">{_m(t)} °C</td>' for t in TT) + '</tr></table></div>'
    PR = [(0, 1), (1, 2), (3, 4), (2, 7), (5, 8), (6, 7), (4, 9), (1, 8), (0, 5), (3, 2), (8, 9), (2, 4)]
    qs = [f"Difference between {CT[i]} and {CT[j]}: ______ °C" for i, j in PR]; a = [f"{abs(TT[i] - TT[j])} °C" for i, j in PR]
    qs += ["Which city is coldest? ______________", "Which city is warmest? ______________", "How many cities are below 0 °C? ______", "Oslo warms up by 9 degrees. New temperature? ______ °C"]
    a += ["Helsinki", "Sydney", "5", "3 °C"]
    add("Temperature differences", "To find the difference between a temperature below zero and one above, add the two distances from zero: −6 °C to 4 °C → 6 + 4 = 10 degrees.", "Use the table of January temperatures to answer.", qs, a, cols=1, fs=13.5, extra=tbl)
    qs = []; a = []; seen = set()
    while len(qs) < 20:
        x = rnd.randint(-12, 12); y = rnd.randint(-12, 12); op = rnd.choice(["+", "−"])
        if y >= 0 or x == 0 or (x, y, op) in seen: continue
        seen.add((x, y, op)); qs.append(f"{_m(x)} {op} ({_m(y)}) = ______"); a.append(_m(x + y if op == "+" else x - y))
    add("Adding and subtracting negatives", "Adding a negative is the same as subtracting: 5 + (−3) = 5 − 3 = 2. Subtracting a negative is the same as adding: 5 − (−3) = 5 + 3 = 8.", "Work out each calculation.", qs, a)
    qs = []; a = []; seen = set()
    while len(qs) < 20:
        x = rnd.randint(-10, 10); y = rnd.randint(-10, 10)
        if x == 0 or y == 0 or (x > 0 and y > 0) or (x, y) in seen: continue
        seen.add((x, y))
        if rnd.random() < 0.5: qs.append(f"{_m(x)} × {_m(y) if y > 0 else '(' + _m(y) + ')'} = ______"); a.append(_m(x * y))
        else: qs.append(f"{_m(x * y)} ÷ {_m(y) if y > 0 else '(' + _m(y) + ')'} = ______"); a.append(_m(x))
    add("Multiplying and dividing", "Same signs give a positive answer: −4 × −3 = 12. Different signs give a negative answer: −4 × 3 = −12. The same rules work for dividing.", "Work out each calculation.", qs, a)
    WP = [("It is −4 °C at night and 7 °C at midday. How many degrees warmer is midday?", "11 degrees"), ("A diver is at −18 m. She swims up 7 m. How deep is she now?", "−11 m"), ("The freezer is −18 °C. The fridge is 4 °C. What is the difference?", "22 °C"),
          ("Ali's bank account is at −25. He pays in 40. What is his balance now?", "15"), ("A lift is on floor 3. It goes down 5 floors. Which floor is it on?", "−2 (2nd basement)"), ("At 6 pm it was 2 °C. By midnight it fell 9 degrees. What was the temperature?", "−7 °C"),
          ("In a quiz you score +3 for right and −2 for wrong. Mia gets 4 right and 5 wrong. Her score?", "2"), ("The lowest point of a lake is −40 m and a hill nearby is 85 m high. Height difference?", "125 m")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Draw a number line if it helps. Show your working.", _wp(WP))); ans.append(("Word problems", [x for _, x in WP]))
    intro = _intro("Negative Numbers Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 8 to 13: counting through zero, comparing and ordering, adding and subtracting on a number line, temperature differences, adding and subtracting negatives, multiplying and dividing, and word problems, plus answers and a certificate.",
                   ["Keep a number line handy for the first sheets: drawing the jumps makes it click.", "Thermometers, lifts and bank balances are great real-life examples to talk about.", "Check answers make sense: is the answer below or above zero?"], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("NEGATIVE NUMBERS", "Below zero, above average!", "for finishing all the negative numbers sheets")]

# 5. Factors, multiples and primes
def factors():
    rnd = _r.Random(4405); sheets = []; ans = []
    import math as _mt
    def F(n): return [d for d in range(1, n + 1) if n % d == 0]
    def isp(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
    def pf(n):
        o = []; d = 2
        while n > 1:
            while n % d == 0: o.append(d); n //= d
            d += 1
        return o
    def add(t, tip, inst, qs, a, cols=1, fs=14, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    N1 = [3, 4, 6, 7, 8, 9, 11, 12, 15, 25]
    add("Multiples", "Multiples of a number are in its times table: multiples of 4 are 4, 8, 12, 16, 20… They go on forever.", "Write the first six multiples of each number.", [f"Multiples of {n}: ____, ____, ____, ____, ____, ____" for n in N1], [", ".join(str(n * k) for k in range(1, 7)) for n in N1], fs=15)
    N2 = [(2, 3), (3, 4), (4, 6), (5, 6), (6, 8), (3, 5), (4, 10), (6, 9), (8, 12), (2, 7)]
    add("Common multiples and LCM", "A common multiple is in both times tables. The lowest common multiple (LCM) is the smallest one: multiples of 4 are 4, 8, <b>12</b>…; of 6 are 6, <b>12</b>… so LCM(4, 6) = 12.", "Write the first three common multiples, then the LCM.", [f"{a} and {b}: &nbsp; common multiples ____, ____, ____ &nbsp; LCM = ____" for a, b in N2], [f"{a * b // _mt.gcd(a, b)}, {2 * a * b // _mt.gcd(a, b)}, {3 * a * b // _mt.gcd(a, b)}; LCM {a * b // _mt.gcd(a, b)}" for a, b in N2], fs=14)
    N3 = [12, 18, 20, 24, 15, 30, 16, 36, 28, 40, 45, 48]
    add("Factors", "Factors divide into a number exactly with no remainder. Find them in pairs: 12 = 1 × 12, 2 × 6, 3 × 4, so the factors are 1, 2, 3, 4, 6, 12.", "List all the factors of each number.", [f"Factors of {n}: _______________________________________" for n in N3], [", ".join(map(str, F(n))) for n in N3], fs=15)
    N4 = [24, 36, 30, 42, 60, 64, 72, 50]
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column"><b style="font-size:18pt;text-align:center;color:var(--c)">{n}</b><div style="flex:1;display:flex;flex-direction:column;justify-content:space-around;font-size:14pt;text-align:center">' + "".join('<span>____ × ____</span>' for _ in range(5)) + '</div></div>' for n in N4) + '</div>'
    sheets.append(_ws("Factor pairs", len(sheets) + 1, "Find every factor pair of each number. You may not need all the lines.", _tip("Start at 1 × the number and work up: 1, 2, 3… When the pairs start to repeat, you've found them all. Square numbers have one pair with the same number twice (8 × 8).") + body))
    ans.append(("Factor pairs", [f"{n}: " + ", ".join(f"{d}×{n // d}" for d in F(n) if d * d <= n) for n in N4]))
    N5 = [(12, 18), (16, 24), (15, 25), (20, 30), (14, 21), (24, 36), (18, 27), (30, 45), (28, 42), (32, 48)]
    add("Common factors and HCF", "Common factors divide into both numbers. The highest common factor (HCF) is the biggest: factors of 12 are 1, 2, 3, 4, 6, 12; of 18 are 1, 2, 3, 6, 9, 18; so HCF = 6.", "List the common factors, then write the HCF.", [f"{a} and {b}: &nbsp; common factors _______________ &nbsp; HCF = ____" for a, b in N5], [", ".join(str(d) for d in F(a) if b % d == 0) + f"; HCF {_mt.gcd(a, b)}" for a, b in N5], fs=14)
    grid = '<div class="box" style="flex:1;display:grid;grid-template-columns:repeat(10,1fr);grid-auto-rows:1fr;gap:0;padding:0;min-height:0">' + "".join(f'<div style="border:.6pt solid #ced4da;display:flex;align-items:center;justify-content:center;font-size:15pt">{k}</div>' for k in range(1, 101)) + '</div>'
    sheets.append(_ws("Sieve of Eratosthenes", len(sheets) + 1, "Find all the prime numbers up to 100 using a method invented over 2,000 years ago.", _tip("1. Cross out 1 (it is not prime). 2. Circle 2, then cross out every other multiple of 2. 3. Circle 3 and cross out its multiples. 4. Do the same for 5 and 7. 5. Every number left is prime: circle them!") + grid))
    ans.append(("Sieve of Eratosthenes", ["The 25 primes: " + ", ".join(str(k) for k in range(2, 101) if isp(k))]))
    L7 = rnd.sample([k for k in range(2, 80)], 24); L7.sort()
    add("Prime or not?", "A prime number has exactly two factors: 1 and itself (2, 3, 5, 7, 11…). 1 is not prime. 2 is the only even prime. If a number has other factors, it is composite.", "Write P for prime or C for composite. For composite numbers, write one factor pair.", [f"{n}: ____ &nbsp; <span class='small'>pair:</span> ______" for n in L7], [f"{n} P" if isp(n) else f"{n} C ({next(d for d in range(2, n) if n % d == 0)}×{n // next(d for d in range(2, n) if n % d == 0)})" for n in L7], cols=3, fs=13)
    N8 = [12, 18, 20, 28, 30, 36, 45, 48, 60, 72, 84, 90]
    body = '<div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;align-items:center"><b style="font-size:20pt;color:var(--c)">{n}</b><svg viewBox="0 0 100 50" style="width:60%"><line x1="50" y1="5" x2="25" y2="45" stroke="#adb5bd" stroke-width="2"/><line x1="50" y1="5" x2="75" y2="45" stroke="#adb5bd" stroke-width="2"/></svg><span style="margin-top:auto;font-size:12pt">{n} = ____________</span></div>' for n in N8) + '</div>'
    sheets.append(_ws("Factor trees", len(sheets) + 1, "Split each number into two factors, then keep splitting until every branch ends in a prime. Write the number as a product of primes.", _tip("Circle each prime as you reach it. Write the primes in order from smallest: 36 = 2 × 2 × 3 × 3, or with powers, 2² × 3².") + body))
    ans.append(("Factor trees", [f"{n} = " + " × ".join(map(str, pf(n))) for n in N8]))
    qs = [f"{k}² = ____" for k in range(1, 13)] + [f"{k}³ = ____" for k in range(1, 6)] + ["√49 = ____", "√81 = ____", "√144 = ____", "Which number up to 100 is both a square and a cube (not 1)? ____", "Is 50 a square number? ____", "Find two square numbers that add up to 25: ____ + ____", "Which square numbers are between 30 and 70? __________"]
    a = [str(k * k) for k in range(1, 13)] + [str(k ** 3) for k in range(1, 6)] + ["7", "9", "12", "64 (8² and 4³)", "No", "9 + 16", "36, 49, 64"]
    add("Square and cube numbers", "A square number is a number times itself: 5² = 5 × 5 = 25. A cube is a number times itself three times: 2³ = 2 × 2 × 2 = 8. √ means square root: √25 = 5.", "Work out each one.", qs, a, cols=2, fs=13.5)
    WP = [("Buses leave every 6 minutes and trams every 8 minutes. Both leave at 9:00. When do they next leave together?", "9:24 (LCM 24)"), ("Hot dogs come in packs of 10, buns in packs of 8. What is the fewest of each so none are left over?", "40 (4 packs of hot dogs, 5 of buns)"),
          ("A teacher has 24 pencils and 36 rubbers to share equally into as many bags as possible. How many bags?", "12 (HCF)"), ("Can 29 sweets be shared equally between more than one child with none left? Explain.", "No: 29 is prime"),
          ("A gardener plants 48 trees in equal rows. Give three different ways she could do it.", "e.g. 6 × 8, 4 × 12, 3 × 16 (also 2 × 24, 1 × 48)"), ("Two lights flash every 4 and 10 seconds. They flash together now. When next?", "20 seconds"),
          ("I am a prime number between 40 and 50. My digits add up to 7. What am I?", "43"), ("A square patio uses 64 tiles. How many tiles along each side?", "8")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Decide whether you need multiples (LCM), factors (HCF) or primes. Show your working.", _wp(WP))); ans.append(("Word problems", [x for _, x in WP]))
    intro = _intro("Factors, Multiples and Primes Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 9 to 13: multiples, common multiples and LCM, factors, factor pairs, common factors and HCF, the Sieve of Eratosthenes, prime or composite, factor trees, square and cube numbers, and word problems, plus answers and a certificate.",
                   ["Know your times tables first: they make every sheet easier.", "Find factors in pairs so you don't miss any.", "For word problems: 'together again' or 'next at the same time' usually means LCM; 'share equally into the most groups' means HCF."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("FACTORS & PRIMES", "Number detective!", "for finishing all the factors, multiples and primes sheets")]

PRODUCTS = [("Kakurasu-Puzzles", "#d6336c", "#fff0f6", kakurasu), ("Grammar-Worksheets", "#0b7285", "#e3fafc", grammar), ("Punctuation-Worksheets", "#e8590c", "#fff4e6", punctuation),
            ("Negative-Numbers-Worksheets", "#1864ab", "#e7f5ff", negatives), ("Factors-Primes-Worksheets", "#2b8a3e", "#ebfbee", factors)]
