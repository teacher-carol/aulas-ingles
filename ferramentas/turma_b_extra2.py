"""Turma B: aula extra (coringa) The Big Announcement. going to x will, continuação da Family Gossip. Conteúdo original."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build import page, boxes

R = os.path.join(os.path.dirname(__file__), "..", "turma-b")
ST = ""
SHOW = "Record your audio mission and send it to me too! 🎙️"
def B(x): return f'<p class="big">{x}</p>'
def P(x): return f'<p>{x}</p>'
def model(read, frame):
    return ('<div class="cards"><div class="box"><p class="k">📖 Read</p>' + "".join(f'<p class="big">{r}</p>' for r in read) +
            f'</div><div class="box good"><p class="k">✍️ Your turn</p><p class="big">{frame}</p></div></div>')

STORY = (
    "<p>Everybody was eating when my cousin Bia stood up. \"I have news!\" she said. \"I'm going to move to Canada... with Leo!\"</p>"
    "<p>Silence. Leo is her boyfriend. They met online three weeks ago.</p>"
    "<p>Aunt Rita dropped her fork. \"Canada? You'll freeze!\"</p>"
    "<p>Grandma shook her head. \"It will never work. Mark my words.\"</p>"
    "<p>My uncle laughed. \"Don't worry. She'll be back in a month.\"</p>"
    "<p>Bia didn't care. \"We're going to rent a small apartment in Toronto. I'm going to study English, and Leo is going to work as a chef.\"</p>"
    "<p>Then Leo's phone rang. He went outside, came back and said: \"Bad news... my visa didn't arrive.\"</p>"
    "<p>Everybody looked at Bia. She smiled. \"No problem. I'll go first!\" 😱</p>")

PHRASES = [(a, b, a) for a, b in [("I'm going to move.", "a plan"), ("It will never work.", "a prediction"),
           ("She'll be back in a month.", "a prediction"), ("I'll go first!", "a decision now"),
           ("Mark my words.", "you'll see I'm right"), ("No way!", "surprise!"),
           ("Bad news...", "something went wrong"), ("Good for her!", "support")]]

GOSSIP_QS = [
    "Are you going to celebrate Christmas with your whole family this year?",
    "Where are you going to celebrate it? Whose house is it going to be at?",
    "What about New Year's Eve? Where are you going to spend it? With who?",
    "Has your family ever had a fight at Christmas or New Year's dinner? What happened? 😬",
    "Who is the biggest gossip at family gatherings? 👀",
    "What's the most common question relatives ask you at family parties? 😂",
    "Has anyone ever made a big announcement at a family dinner? What did they say?",
    "Who always arrives late to family gatherings?",
    "Who always brings the same food every year? Is it good? 🍗",
    "Has anyone ever said something embarrassing at a family party?",
    "Who talks about politics or football and starts a discussion? 🔥",
    "Which relative always gives advice that nobody asked for?",
    "Who do you avoid sitting next to at family dinners? Why? 🙈",
    "What's the funniest thing that ever happened at a family gathering?",
    "What do you think will happen at the next family gathering?"]
REVEAL = ('<style>.rvg{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:10px}'
          '.rv{background:rgba(0,0,0,.18);border-radius:14px;padding:10px;min-height:110px;cursor:pointer;display:flex;align-items:center;justify-content:center;text-align:center}'
          '.rv b{font-size:34px}.rv span{display:none;font-size:18px;line-height:1.25}'
          '.rv.on{background:#fff;color:#1c1a17}.rv.on b{display:none}.rv.on span{display:block}'
          '@media(max-width:700px){.rvg{grid-template-columns:repeat(3,1fr)}}</style><div class="rvg">' +
          "".join('<div class="rv" onclick="this.className=&quot;rv on&quot;"><b>%d</b><span>%s</span></div>' % (i, q.replace("'", "&#39;"))
                  for i, q in enumerate(GOSSIP_QS, 1)) + '</div>')

d = "extra-big-announcement"
page("The Big Announcement (aula)", ST, "aula:b:" + d, [
    {"cls": "dark", "k": "Extra class · going to × will", "h": "The Big Announcement 📣", "h1": True,
     "html": B("Family gossip, part 2 ☕👀")},
    {"k": "Warm-up · 4 min", "h": "Remember Sunday lunch?", "html": boxes([
        "<h3>What gossip did we read last class?</h3>", "<h3>Has anyone in your family ever made a big announcement?</h3>",
        "<h3>Who reacts the most in your family? 😂</h3>"])},
    {"cls": "dark", "k": "Read · 5 min", "h": "Sunday lunch, part 2 🍝", "html": STORY},
    {"k": "Notice it 👀", "name": "Notice", "h": "Look at the story", "tip": "Find it in the story!",
     "qs": [{"t": "Which sentence is a PLAN Bia already decided?", "o": ["We're going to rent a small apartment.", "It will never work.", "She'll be back in a month."]},
            {"t": "Which sentence is Grandma's PREDICTION (opinion about the future)?", "o": ["It will never work.", "I'm going to study English.", "I have news!"]},
            {"t": "Which sentence is a DECISION Bia made right now?", "o": ["I'll go first!", "I'm going to move to Canada.", "Leo is going to work as a chef."]}]},
    {"cls": "dark", "k": "Grammar · 5 min", "h": "going to or will?", "html":
        boxes(["<h3>going to</h3><p>a plan you already decided</p><p class=\"big\">I'm going to move to Canada.</p>",
               "<h3>will</h3><p>a prediction or opinion</p><p class=\"big\">It will never work.</p>",
               "<h3>will</h3><p>a decision NOW</p><p class=\"big\">No problem. I'll go first!</p>"]) +
        model(["Bia is going to study English. Grandma thinks it will never work."],
              "Next year, I'm going to ______. I think it will ______.")},
    {"k": "Practice 1", "name": "going to or will", "h": "going to or will?",
     "qs": [{"t": "Bia bought the tickets. She ___ travel in March.", "o": ["is going to", "will"]},
            {"t": "Aunt Rita: \"I think they ___ break up.\"", "o": ["will", "are going to"]},
            {"t": "\"The phone is ringing!\" \"I ___ answer it.\"", "o": ["'ll", "am going to"]},
            {"t": "Leo already decided: he ___ cook in a restaurant.", "o": ["is going to", "will"]},
            {"t": "Grandma: \"Mark my words. She ___ miss us!\"", "o": ["will", "is going to"]},
            {"t": "\"I'm hungry.\" \"OK, I ___ make you a sandwich.\"", "o": ["'ll", "am going to"]}]},
    {"cls": "dark", "k": "Practice 2", "name": "Which is correct", "h": "Which sentence is correct?",
     "qs": [{"o": ["They're going to rent an apartment.", "They going to rent an apartment.", "They're going rent an apartment."]},
            {"o": ["It will be cold.", "It will to be cold.", "It wills be cold."]},
            {"o": ["Is she going to move?", "She is going to move?", "Does she going to move?"]},
            {"o": ["I won't tell anyone.", "I willn't tell anyone.", "I won't to tell anyone."]},
            {"o": ["What are you going to do?", "What you are going to do?", "What are you going do?"]}]},
    {"cls": "accent", "k": "Your turn · 22 min", "h": "The family reacts! 💬", "html":
        P("<b>Round 1 · React to Bia (5 min):</b> you are a family member. Make 2 predictions and 1 piece of advice.") +
        model(["I think she'll love Canada! / I think she'll come back in a month. / She should wait for Leo."],
              "I think Bia will ______. She should ______.") +
        P("<b>Round 2 · Your big announcement (10 min):</b> invent a crazy plan! Use going to (3 plans). I'm your family: I react with predictions. Then we switch!") +
        P("<b>Round 3 · Debate (7 min):</b> moving abroad with someone you met 3 weeks ago: brave or crazy? 👍 / 👎")},
    {"cls": "dark", "k": "Wrap-up", "h": "Today's summary 🎯", "html": boxes([
        "<h3>going to</h3><p>plans: I'm going to move.</p>", "<h3>will</h3><p>predictions: It will never work.</p>",
        "<h3>will</h3><p>decision now: I'll go first!</p>"])},
    {"cls": "accent", "k": "Last class of the year? 🎓", "h": "Congratulations!", "html":
        B("You finished the year! 🎉") + P("Your certificate is here! And your vacation challenge is on the website. See you on February 2! 💙")},
    {"cls": "dark", "k": "Homework 📝", "h": "Your homework this week", "html": boxes([
        "<h3>📱 Games + 🎙️ audio</h3><p>Play the 4 games and record a 1-minute audio: your big announcement (3 plans with going to) and how your family will react (2 predictions with will). The link is on WhatsApp.</p>"])},
    {"cls": "accent", "k": "Extra time? ⭐ Bonus", "h": "Family gatherings: spill the tea! ☕", "html":
        P("Click a number to see the question. Answer it, then ask me!") + REVEAL},
], f"{R}/{d}/aula/index.html")

page("The Big Announcement (homework)", ST, "tarefa:b:" + d, [
    {"cls": "dark", "k": "Homework · going to × will", "h": "Announcement Training 📣", "h1": True, "html":
        P("1. Listen to the phrases and repeat out loud.") + P("2. Play the 4 games.") +
        P("3. Do the audio mission and send your score. 📲") + '<p class="tip">🔊 Turn on the sound of your phone.</p>'},
    {"k": "Listen and repeat", "h": "Phrases from the story", "cards": PHRASES},
    {"k": "Game 1", "name": "going to or will", "h": "going to or will?",
     "qs": [{"t": "We already booked the hotel. We ___ stay in Toronto.", "o": ["are going to", "will"]},
            {"t": "\"I think it ___ snow tomorrow.\"", "o": ["will", "is going to"]},
            {"t": "\"The baby is crying!\" \"I ___ get her.\"", "o": ["'ll", "am going to"]},
            {"t": "My sister decided: she ___ study medicine.", "o": ["is going to", "will"]},
            {"t": "\"Don't worry. You ___ love it!\"", "o": ["'ll", "are going to"]},
            {"t": "I have the tickets! I ___ see the concert on Friday.", "o": ["am going to", "will"]}]},
    {"cls": "dark", "k": "Game 2", "name": "Which is correct", "h": "Which sentence is correct?",
     "qs": [{"o": ["She's going to move.", "She going to move.", "She's going move."]},
            {"o": ["They will be happy.", "They will to be happy.", "They wills be happy."]},
            {"o": ["Are you going to tell her?", "You are going to tell her?", "Do you going to tell her?"]},
            {"o": ["It won't work.", "It willn't work.", "It won't to work."]},
            {"o": ["Where is he going to live?", "Where he is going to live?", "Where is he going live?"]}]},
    {"k": "Game 3 · Listen 🎧", "name": "Listen", "h": "Listen and choose", "tip": "Click 🔊, then choose the sentence you heard.",
     "qs": [{"listen": "I'm going to move to Canada.", "label": "1", "o": ["I'm going to move to Canada.", "I'm going to live in Canada.", "I moved to Canada."]},
            {"listen": "It will never work.", "label": "2", "o": ["It will never work.", "It will never walk.", "It won't work today."]},
            {"listen": "She'll be back in a month.", "label": "3", "o": ["She'll be back in a month.", "She's back in a month.", "She'll be back in a week."]},
            {"listen": "I'll go first!", "label": "4", "o": ["I'll go first!", "I go first!", "I'll go fast!"]},
            {"listen": "Mark my words.", "label": "5", "o": ["Mark my words.", "Mark the words.", "Mind my words."]},
            {"listen": "Good for her!", "label": "6", "o": ["Good for her!", "Good for him!", "Good for you!"]}]},
    {"cls": "dark", "k": "Game 4", "name": "Story", "h": "What happened at lunch?", "story": [
        "Bia said she ", ["was", "is"], " going to move to Canada. Grandma said it ", ["would", "will"],
        " never work. Bia ", ["is", "will"], " going to study English, and Leo is going to ", ["work", "working"],
        " as a chef. But Leo's visa didn't arrive, so Bia said: \"I", ["'ll", "'m"], " go first!\""]},
    {"cls": "accent", "k": "Audio mission 🎙️", "h": "Your big announcement", "html":
        P("Record a 1-minute audio on WhatsApp and send it to me.") +
        boxes([B("3 plans with going to"), B("2 family reactions with will")]) +
        P("Example: I have news! I'm going to quit my job and open a café in Italy. My mom will cry. My brother will say I'm crazy!")},
    {"cls": "dark", "k": "Final score", "h": "Well done! 🏆", "final": "Now you can talk about plans and predictions! 🔮", "show": SHOW},
], f"{R}/{d}/index.html")
print("ok")
