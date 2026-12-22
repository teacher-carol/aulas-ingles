"""Turma A: aula extra (coringa) Christmas Time. Conteúdo original."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build import page, boxes

R = os.path.join(os.path.dirname(__file__), "..", "turma-a")
ST = ""
def B(x): return f'<p class="big">{x}</p>'
def P(x): return f'<p>{x}</p>'
def model(read, frame):
    return ('<div class="cards"><div class="box"><p class="k">📖 Read</p>' + "".join(f'<p class="big">{r}</p>' for r in read) +
            f'</div><div class="box good"><p class="k">✍️ Your turn</p><p class="big">{frame}</p></div></div>')

XMAS = [("🎄 tree", "árvore", "tree"), ("⭐ star", "estrela", "star"), ("💡 lights", "luzes", "lights"),
        ("🎁 present", "presente", "present"), ("🎅 Santa Claus", "Papai Noel", "Santa Claus"),
        ("🦌 reindeer", "rena", "reindeer"), ("❄️ snow", "neve", "snow"), ("🍪 cookies", "biscoitos", "cookies"),
        ("🎀 decorate", "decorar", "decorate"), ("🍗 dinner", "jantar", "dinner")]
PIC = [{"t": "🎄", "o": ["tree", "star", "snow"]}, {"t": "🎁", "o": ["present", "cookies", "lights"]},
       {"t": "❄️", "o": ["snow", "star", "tree"]}, {"t": "🦌", "o": ["reindeer", "Santa Claus", "dinner"]},
       {"t": "⭐", "o": ["star", "snow", "present"]}, {"t": "🍪", "o": ["cookies", "dinner", "lights"]},
       {"t": "🎅", "o": ["Santa Claus", "reindeer", "tree"]}, {"t": "💡", "o": ["lights", "star", "snow"]}]
TF = [{"t": "In Brazil, Christmas is in summer. It's hot! ☀️", "o": ["True", "False"]},
      {"t": "In Japan, many people eat fried chicken at Christmas. 🍗", "o": ["True", "False"]},
      {"t": "In Australia, it snows a lot at Christmas. ❄️", "o": ["False", "True"]},
      {"t": "In Finland, Christmas is very cold and dark. 🌙", "o": ["True", "False"]},
      {"t": "Reindeer are small dogs. 🐕", "o": ["False", "True"]}]


RV_CSS = ('<style>.rvg{display:grid;gap:10px;margin:8px 0 12px}'
          '.rv{background:rgba(0,0,0,.18);border-radius:14px;padding:10px;min-height:92px;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}'
          '.rv b{font-size:30px}.rv span,.rv i{display:none}.rv span{font-size:18px;line-height:1.25}.rv i{font-size:14px;opacity:.7;margin-top:4px}'
          '.rv.on{background:#fff;color:#1c1a17}.rv.on b{display:none}.rv.on span,.rv.on i{display:block}'
          '@media(max-width:700px){.rvg{grid-template-columns:repeat(2,1fr)!important}}</style>')
def reveal_cards(items, cols=4):
    return ('<div class="rvg" style="grid-template-columns:repeat(%d,1fr)">' % cols +
            "".join('<div class="rv" onclick="this.className=&quot;rv on&quot;"><b>%d</b><span>%s</span><i>%s</i></div>' % (n, en.replace("'", "&#39;"), pt)
                    for n, (en, pt) in enumerate(items, 1)) + '</div>')
CONV = [("Is Christmas at your house this year? 🏠", "O Natal vai ser na sua casa?"),
        ("Who is at your Christmas dinner? 👨‍👩‍👧", "Quem vai estar na sua ceia?"),
        ("What do you want for Christmas? 🎁", "O que você quer de presente?"),
        ("What is your favorite Christmas food? 🍗", "Qual sua comida de Natal favorita?"),
        ("Where is your New Year's party? 🎆", "Onde vai ser seu Ano Novo?"),
        ("Do you watch the fireworks? ✨", "Você assiste aos fogos?"),
        ("What do you want to do on vacation? 🏖️", "O que você quer fazer nas férias?"),
        ("What do you want to learn in 2027? 📚", "O que você quer aprender em 2027?"),
        ("What game do you want to play in 2027? 🎮", "Que jogo você quer jogar em 2027?"),
        ("What was the best thing this year? ⭐", "Qual foi a melhor coisa deste ano?"),
        ("Do you want to travel in 2027? Where? ✈️", "Você quer viajar em 2027? Para onde?"),
        ("What is your goal for 2027? 🏆", "Qual é sua meta para 2027?")]

d = "extra-christmas"
page("Christmas Time (aula)", ST, "aula:a:" + d, [
    {"cls": "dark", "k": "Extra class · Christmas", "h": "Christmas Time! 🎄", "h1": True, "html": B("Words, fun facts and stories")},
    {"k": "Warm-up · 5 min", "h": "Let's talk!", "html": boxes([
        "<h3>Is it hot or cold in Brazil in December?</h3>", "<h3>What do people eat at Christmas?</h3>",
        "<h3>What is your favorite thing about December?</h3>", "<h3>What do you want to do on vacation?</h3>"])},
    {"cls": "dark", "k": "New words", "h": "Christmas words 🎁", "cards": XMAS, "html":
        model(["I see a big <b>tree</b> with <b>lights</b>.", "My family eats a big <b>dinner</b>."], "At Christmas, I see ______. 🎄")},
    {"k": "Exercise 1", "name": "Picture words", "h": "What is it?", "tip": "Look at the emoji and choose the word.", "qs": PIC},
    {"cls": "dark", "k": "Fun facts 🌍", "h": "Christmas around the world", "html": boxes([
        "<h3>🇧🇷 Brazil</h3><p>Christmas is in summer. It's hot! Some people go to the beach.</p>",
        "<h3>🇯🇵 Japan</h3><p>Many people eat fried chicken at Christmas.</p>",
        "<h3>🇦🇺 Australia</h3><p>It's summer too! People have barbecues.</p>",
        "<h3>🇫🇮 Finland</h3><p>It's very cold and dark. There is a lot of snow.</p>"])},
    {"k": "Exercise 2", "name": "True or false", "h": "True or false?", "qs": TF},
    {"cls": "accent", "k": "Speaking · 7 min", "h": "Christmas with your family 👨‍👩‍👧‍👦", "html":
        P("Answer: Yes, I do. / No, I don't. Then ask me!") + boxes([
        "<h3>Do you meet all your family?</h3><p>(Você se reúne com a família toda?)</p>",
        "<h3>Do you eat a big dinner?</h3><p>(Vocês fazem uma ceia grande?)</p>",
        "<h3>Do you give presents?</h3><p>(Vocês trocam presentes?)</p>",
        "<h3>Do you decorate a tree?</h3><p>(Vocês montam árvore?)</p>",
        "<h3>Do you stay up late?</h3><p>(Você fica acordado até tarde?)</p>",
        "<h3>Do you go to the beach?</h3><p>(Vocês vão à praia?)</p>"]) +
        model(["At Christmas, I meet my grandma and my cousins. We eat a big dinner."], "At Christmas, I meet my ______.")},
    {"cls": "dark", "k": "Remember the past?", "h": "Last December...", "html":
        model(["Last December, I <b>ate</b> a lot of food.", "I <b>got</b> a new ball. It <b>was</b> great!"], "Last December, I ______.") +
        P("Remember: <b>Did</b> you <b>get</b> a present? ➜ Yes, I <b>did</b>. / No, I <b>didn't</b>.")},
    {"k": "Exercise 3", "name": "December story", "h": "Complete the story", "story": [
        "Last December ", ["was", "were"], " great! My parents ", ["were", "was"], " at my grandma's house. We ",
        ["ate", "eat"], " a lot of food. I ", ["got", "getted"], " a new football, and my cousin ", ["gave", "gived"],
        " me an anime T-shirt. Did you get a present? Yes, I ", ["did", "do"], "! 🎁"]},
    {"cls": "accent", "k": "Speaking · 8 min", "h": "Interview time! 🎤", "html":
        P("Ask me, then I ask you. Answer: Yes, I did. / No, I didn't.") + boxes([
        B("Did you get a present last year?"), B("Did you eat a lot?"), B("Did you go to the beach?"), B("Did you watch a movie?")])},
    {"cls": "accent", "k": "Conversation cards 🎲", "h": "Click and answer!", "html":
        P("Click a number. Answer, then ask me! Help: Yes, it is. · Yes, I do. · No, I don't. · I want to ... · My ...") + RV_CSS + reveal_cards(CONV) +
        model(["I want to play football more in 2027. ⚽"], "In 2027, I want to ______.")},
    {"cls": "dark", "k": "Wrap-up", "h": "Great job today! 🎯", "html": boxes([
        "<h3>Words</h3><p>tree, star, present, snow...</p>", "<h3>Fun facts</h3><p>Brazil, Japan, Australia, Finland</p>",
        "<h3>Past</h3><p>Did you...? Yes, I did!</p>"])},
    {"cls": "accent", "k": "Last class of the year? 🎓", "h": "Congratulations!", "html":
        B("You finished the year! 🎉") + P("Your certificate is here! And your vacation challenge: 1 round per week. See you on January 26! 💙")},
    {"cls": "dark", "k": "Homework 📝", "h": "Your mission", "html": boxes([
        "<h3>📱 Games</h3><p>Play the games on your phone. The link is on WhatsApp. Send your score!</p>",
        "<h3>🎓 Teach mom</h3><p>Show mom your certificate and teach her 3 sentences you learned this year!</p>"])},
    {"cls": "accent", "k": "Extra time? ⭐ Bonus", "h": "Christmas mime! 🎭", "html":
        P("I say an action, you do it. Then you say one and I do it!") + boxes([
        B("decorate the tree"), B("open a present"), B("eat cookies"), B("play in the snow"), B("sleep"), B("dance")])},
], f"{R}/{d}/aula/index.html")

page("Christmas Time (homework)", ST, "tarefa:a:" + d, [
    {"cls": "dark", "k": "Homework · Christmas", "h": "Christmas Games 🎄", "h1": True, "html":
        P("1. Listen to the words and repeat out loud.") + P("2. Play the 4 games.") + P("3. Send your score. 📲") +
        '<p class="tip">🔊 Turn on the sound of your phone.</p>'},
    {"k": "Listen and repeat", "h": "Christmas words", "cards": XMAS},
    {"k": "Game 1", "name": "Picture words", "h": "What is it?", "qs": PIC},
    {"cls": "dark", "k": "Game 2", "name": "True or false", "h": "True or false?", "qs": TF},
    {"k": "Game 3 · Listen 🎧", "name": "Listen", "h": "Listen and choose", "tip": "Click 🔊, then choose the word you heard.",
     "qs": [{"listen": "present", "label": "1", "o": ["present", "reindeer", "cookies"]},
            {"listen": "snow", "label": "2", "o": ["snow", "star", "tree"]},
            {"listen": "decorate", "label": "3", "o": ["decorate", "dinner", "lights"]},
            {"listen": "Santa Claus", "label": "4", "o": ["Santa Claus", "star", "snow"]},
            {"listen": "Did you get a present?", "label": "5", "o": ["Did you get a present?", "Do you get a present?", "Did you eat a present?"]},
            {"listen": "Yes, I did.", "label": "6", "o": ["Yes, I did.", "Yes, I do.", "No, I didn't."]}]},
    {"cls": "dark", "k": "Game 4", "name": "December story", "h": "Complete the story", "story": [
        "Last December ", ["was", "were"], " fun! We ", ["ate", "eat"], " cookies and I ", ["got", "getted"],
        " a present. My friends ", ["were", "was"], " at the beach. Did you have fun? Yes, I ", ["did", "do"], "! 🎄"]},
    {"cls": "dark", "k": "Final score", "h": "Well done! 🏆", "final": "You are a Christmas English star! ⭐"},
], f"{R}/{d}/index.html")
print("ok")
