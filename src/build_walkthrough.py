import re
s=open('index.html').read()
head=s[:s.index('<body')]
head=re.sub(r'<title>.*?</title>','<title>The Quantum Dream · a night, walked through</title>',head)
m=s.index('<main>'); hdr_css=s[m+6:s.index('</style>',m)+8]
plate_css=s[s.index('<style>\n.plate{'):s.index('</style>',s.index('<style>\n.plate{'))+8]
extra_css='''<style>
.plan{position:relative;background:#050403}
.plan canvas{display:block;width:100%;height:auto}
.hud{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:rgba(210,58,42,.5);border-top:1px solid rgba(210,58,42,.7)}
.hud div{background:#0d0b0a;padding:10px 8px;text-align:center}
.hud b{display:block;font:600 22px var(--head);color:var(--gold);text-shadow:0 0 12px rgba(242,193,78,.45)}
.hud span{font:500 10px var(--caps);letter-spacing:.2em;color:var(--soft);text-transform:uppercase}
.ctrl{display:flex;justify-content:center;gap:10px;flex-wrap:wrap;padding:12px;border-top:1px solid rgba(210,58,42,.7)}
.ctrl button{font:500 12px var(--caps);letter-spacing:.22em;color:var(--gold);background:none;border:1px solid var(--gold);padding:0 16px;min-height:40px;cursor:pointer}
.ctrl button[aria-pressed=true]{background:var(--gold);color:#0a0908}
.stop{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:1px solid rgba(210,58,42,.7)}
.stop>div{padding:14px 18px 18px}
.stop>div+div{border-left:1px solid rgba(210,58,42,.35);background:rgba(242,193,78,.03)}
.stop h4{margin:0 0 6px;font:500 11px var(--caps);letter-spacing:.26em;color:var(--shu)}
.stop p{margin:0 0 8px;font-size:16px;line-height:1.75}
.when{font:500 11px var(--caps);letter-spacing:.24em;color:var(--gold);text-align:center;padding-bottom:12px;text-transform:uppercase}
.fut{background:#050403;border-top:1px solid rgba(210,58,42,.7)}.fut canvas{display:block;width:100%;height:auto}.fcap{display:flex;gap:12px;align-items:center;justify-content:center;padding:10px 16px 16px;min-height:52px}.fcap #fNum{font:600 13px var(--caps);color:#0a0908;background:var(--gold);width:24px;height:24px;border-radius:50%;display:grid;place-items:center;flex:none}.fcap #fTxt{font-size:16px;color:var(--ink,#f1eadc);text-align:left}
.open{border-left:2px solid var(--shu);padding-left:12px;margin:10px 0}
@media(max-width:560px){.stop{grid-template-columns:1fr}.stop>div+div{border-left:0;border-top:1px solid rgba(210,58,42,.35)}.hud{grid-template-columns:repeat(2,1fr)}}
</style>'''
FUTON_ART='''<div class="art fut"><canvas id="futon" width="900" height="340" aria-label="Animation: a free futon glows gold, the usher points a guest to it, they lie down and the light goes out, after about twenty minutes a soft vibration and the light glows back, they get up and walk to the hall"></canvas><div class="fcap"><span id="fNum">1</span><span id="fTxt"></span></div></div>'''
def stop(num,kanji,title,when,feel,behind,openq='',art=''):
    oq=f'<div class="text" style="padding-top:0"><p class="open"><b>Open question.</b> {openq}</p></div>' if openq else ''
    return f'''<section class="plate"><div class="frame">
<div class="num" lang="ja"><span>{kanji}</span></div>
<h2>{title}</h2>
<div class="when">stop {num} · {when}</div>
{art}<div class="stop"><div><h4>what you feel</h4>{feel}</div><div><h4>behind the scenes</h4>{behind}</div></div>{oq}
</div></section>
'''
stops=''.join([
stop(1,'券','The Ticket','before you arrive · the front door',
 '<p>You book a time: five, six, seven or eight o\'clock. That is when to arrive, and the only time you need to remember.</p><p>At the door it is already dim. You keep your things with you, your phone too, with two rules: no flash anywhere, and phones away in the tree room. Then you are handed your ticket: a small, blank card of washi paper. Keep it. It becomes your night.</p>',
 '<p>Four tree shows a night, an hour each, including getting people in and out. Everyone on the same ticket time moves through the night together.</p><p>For now, guests keep their coats and bags with them. Whether there is a bag and coat check is still to be decided.</p><p>Phones are welcome, because the photos and videos people post are how the show sells itself. No flash, in any room. The one exception is the tree room, where phones stay away: people are lying still in the dark, and the mirror ceiling would show every lit screen twice. The host at the door explains it.</p><p>Each washi card has a tiny chip hidden inside. How it works is explained further down.</p>'),
stop(2,'池','The Pool','room 1 · the pool room · the first half hour',
 '<p>At the tea counter there is warm sleepy-time tea and water, both free. Nothing is for sale in this room. You wander around the pool, sunk a step or two into the floor. Above it hangs the Geiger counter lantern, glowing with every click.</p><p>Each click releases a single drop of water from above. It falls into the pool, and where it lands, rings of light spread across the surface. There are a few low couches around the edge if you want to sit. After half an hour, the doors to the tree room open.</p>',
 '<p>The pool room is a lounge, not a theatre. Most people are on their feet, wandering, so it can hold a whole show without a seat for everyone. It empties before the next show arrives, so it only ever holds one show at a time.</p><p>The free tea and water are a welcome: guests have already paid for a ticket, and the first thing that happens should feel like a gift. Nothing is sold in the pool room, no snacks and no alcohol. Everything that costs money comes at the end, in the bar and the shop, where people want to stay and talk about it. Cups stay in the pool room, so nothing gets spilled on the futons.</p>',
 'How deep is the pool sunk? That gets settled with the floor plan of a real space.'),
stop(3,'樹','The Tree','room 2 · the tree room · a fixed show, twenty-five minutes',
 '<p>Everyone goes in together. Ushers lead you to a futon, one of hundreds laid out in rings around a great tree. You put your phone away and lie down. When the last person is settled, the guide tells you the secret of the room: the tree listens; the stiller you all get, the deeper it dreams.</p><p>Above you, the mirror ceiling shows you lying among the branches, and everyone else too: every sleeper, the whole tree, the room. You see how small you are in the whole of it. A thin line of glass runs overhead, and with every click a pulse of gold passes silently through it, on its way to the dawn.</p><p>After twenty-five minutes the light under the tree slowly warms, and the whole room gets up together.</p>',
 '<p>One hour for each show: up to twenty minutes to bring everyone in, twenty-five minutes of dreaming, then fifteen to walk everyone out and straighten the room for the next show.</p><p>The futons are just futons, with nothing to power, wire or repair. Because everyone lies down at the same time, the tree can listen to the whole room at once, through microphones and motion sensors around the edges, and the audience hears itself settle.</p><p>The glass line carries the heartbeat: one Geiger tube drives both lanterns, in the pool room and at the dawn wall, so one universe decides for the whole building. In the tree room it is light only, no sound.</p>'),
stop(4,'暁','The Waking','room 3A · the shadow of the dawn room · straight from the tree',
 '<p>You walk straight from the tree into the shadow of the dawn room, still half asleep, with everyone you dreamed with. Nobody waits. You stand together in the dark, facing a great paper wall.</p><p>The second lantern hangs there, flashing with the same clicks you saw by the pool. The dawn begins: the wall glows red, then gold, doubled in the long reflecting pool. Everyone speaks the line together: <em class="t">I am lucid in this dream.</em> And the room answers with music made from every night so far: every drop, every melody from the tree, every audience\'s voice, with yours now on top.</p>',
 '<p>One waking for each show, about ten minutes: everyone in, the line, then five to seven minutes of music.</p><p>It is standing only, which is how a whole show fits in the front half of the room. A few seats stay at the side for anyone who cannot stand.</p><p>While this show wakes, the tree room is being made ready for the next one.</p>'),
stop(5,'朝','The Morning','room 3B · the New Awakening Bar · as long as you like',
 '<p>When the piece ends, you walk through the heavy curtain behind you into the New Awakening Bar. It is evening outside, and in here it is breakfast: coffee, pastries, breakfast bites, Bloody Marys and mimosas, all for sale. Couches, and somewhere to talk about what just happened. Stay long enough and you hear the next show wake up through the curtain.</p><p>At the bar, a wax seal is pressed onto your washi card. You take it home, and when you tap your phone to it, it plays your piece again.</p>',
 '<p>The shadow of the dawn room and the New Awakening Bar are one big room, split in two by a heavy curtain that runs the full width of the room: 3A at the front by the dawn wall, 3B behind the curtain. The curtain blocks light but lets sound through.</p><p>A whole show arrives at the bar at once, and people from the show before may still be there. If people stay forty-five minutes or so, plan for about 340 at the busiest moment, near 400 on a sold-out night.</p><p><b>There are two dawns.</b> One is quick: each show gets its own dawn on the paper wall in 3A, dark to gold. The other is slow: the light in the New Awakening Bar starts at evening dimness when doors open and rises very slowly across the whole night, warmer and brighter, until it is full morning by about 10:15 pm. No one is asked to leave. When it is fully morning, people know it is time to go home, and they drift out on their own.</p><p>The heavy curtain holds back the bar\'s light, so the last show of the night wakes in the same darkness as the first.</p><p>This is where people linger, and where the night starts to earn: breakfast and drinks here, then the shop next door.</p>'),
stop(6,'店','The Shop','a connecting room · on the way out',
 '<p>From the bar you step into a small, warm room on the way to the door. This is where you can take something of the night home with you, including a vinyl record of the piece your show woke to, ordered here and pressed for you afterwards.</p>',
 '<p>Its own room, not a table in the corner of the bar, so browsing never crowds the people sitting and talking. Everyone passes through it on the way out, and nobody has to stop.</p><p>Four shows a night means four pieces a night, so each record is pressed for a whole audience rather than for a handful of people.</p><p>It looks like the rest of the night: washi paper, black and vermilion, lantern light.</p>',
 'What else do we sell? The vinyl is the start of the list.'),
stop(7,'帰','Leaving','whenever you are ready',
 '<p>You step out of the shop. On the way you pass back by the pool room, and somewhere in the whispers you might hear your own voice from the line you spoke.</p>',
 '<p>The exit runs past the pool room so the whispers pay off, without crossing the path of people coming in.</p>'),
])
body='<body><main>'+hdr_css+plate_css+extra_css+'''
<header>
<div class="kicker">a working walkthrough · for refining</div>
<div class="mark" lang="ja">歩</div>
<h1>The Quantum Dream</h1>
<div class="sub">one guest, one night, walked through</div>
<div class="by">created by the artist Zack Meyers</div>
</header>
<p class="lede">This follows one guest through the night, stop by stop: what they feel, and what has to happen behind the scenes to make it work. First, a live plan shows a whole evening, four tree shows, moving through the rooms: room 1, the pool room; room 2, the tree room; and room 3, the shadow of the dawn room. Smaller spaces join them up: the ticket area at the front door, the New Awakening Bar, behind a heavy curtain at the back of room 3, and the shop on the way out.</p>

<section class="plate"><div class="frame">
<div class="num" lang="ja"><span>図</span></div>
<div class="art plan"><div class="room">THE WHOLE NIGHT · FROM ABOVE</div><canvas id="plan" width="900" height="600" aria-label="Animated floor plan: guests arrive at the door, wander in the pool room, lie under the tree in four shows, wake together in the shadow of the dawn room, and linger at the New Awakening Bar, and leave through the shop"></canvas></div>
<div class="hud">
<div><b id="hClock">5:00 pm</b><span>time tonight</span></div>
<div><b id="hTotal">0</b><span>guests so far</span></div>
<div><b id="hNext">&mdash;</b><span>next into the tree</span></div>
<div><b id="hPool">0</b><span>pool room</span></div>
<div><b id="hTree">0 / 300</b><span>tree room</span></div>
<div><b id="hBar">0</b><span>rooms 3A and 3B</span></div>
</div>
<div class="ctrl"><button id="bPlay" aria-pressed="true">playing</button><button id="bFast" aria-pressed="false">faster</button><button id="bReset">start the night again</button></div>
<div class="text">
<p>Gold dots are guests. The pool room fills over half an hour, then everyone goes in to the tree together. After the dream they walk straight into room 3A, the shadow of the dawn room, wake together, and go through the curtain into room 3B, the New Awakening Bar. The red is the Geiger counter: each click sends a red pulse along the line of glass, from the pool lantern, over the tree, to the dawn lantern.</p>
</div>
</div></section>

<section class="plate"><div class="frame">
<div class="num" lang="ja"><span>時</span></div>
<h2>Four Shows a Night</h2>
<div class="fr">how one show follows another</div>
'''+open('src/timetable.html').read()+'''
<div class="text">
<p>The tree room is the anchor: a fixed show, once an hour. Everything else is timed from it. Take the five o\'clock ticket:</p>
<table>
<tr><td>5:00</td><td>the time on the ticket: into the pool room; tea, the pool, the first clicks</td></tr>
<tr><td>5:30</td><td>into the tree room, up to twenty minutes to get everyone settled</td></tr>
<tr><td>5:50</td><td>the dream, twenty-five minutes</td></tr>
<tr><td>6:15</td><td>up, and straight into the shadow of the dawn room</td></tr>
<tr><td>6:20</td><td>the waking, about ten minutes</td></tr>
<tr><td>6:30</td><td>the New Awakening Bar, for as long as they like</td></tr>
</table>
<p>That is ninety minutes from the time on your ticket to the bar. The six o\'clock guests walk into a pool room that has just emptied, and go in to the tree at half past six. By the time they wake, the dawn room has been empty for most of an hour, so no show ever meets another one until the bar.</p>
<h3>The numbers</h3>
<table>
<tr><td>guests</td><td>about 1,000 a night at 250 a show; 1,200 when sold out at 300 a show</td></tr>
<tr><td>the pool room</td><td>a whole show: 250, up to 300</td></tr>
<tr><td>the tree room</td><td>a futon for everyone: up to 300</td></tr>
<tr><td>the dawn room (3A)</td><td>a whole show, standing: up to 300</td></tr>
<tr><td>new awakening bar (3B)</td><td>up to about 340 at once, near 400 when sold out, if people stay forty-five minutes or so</td></tr>
<tr><td>closing</td><td>the last waking ends at 9:30; the bar is full morning by about 10:15, and the doors close at 10:30</td></tr>
</table>
<p>Every number here is a placeholder to tune once we know the space.</p>
</div>
</div></section>

<section class="plate"><div class="frame"><div class="num" lang="ja"><span>間</span></div>
<h2>Where It Is Tight</h2>
<div class="fr">for Cedd · what the ninety minutes depends on</div>
<div class="text">
<p>The ninety minutes works, but there is not much room in it. These are the places it could slip.</p>
<div class="scroll"><table class="tl">
<tr><td>the front door</td><td>A whole show arrives in about half an hour. At 300 people that is ten a minute, each one greeted and handed a card.</td></tr>
<tr><td>lying down</td><td>Everyone has to be settled on a futon, in the dark, in twenty minutes. Every minute over that pushes back the bar and eats into the time to reset.</td></tr>
<tr><td>resetting the futons</td><td>The dream ends at 6:15 and the next show comes in at 6:30. In those fifteen minutes 300 people walk out and every futon is straightened. If the dream starts five minutes late, that drops to ten.</td></tr>
<tr><td>five minutes to the dawn</td><td>People are getting up half asleep, 300 at once. The doors between the tree room and the dawn room need to be wide.</td></tr>
<tr><td>latecomers</td><td>Twenty minutes late still works: you lose some of the pool and keep the dream. Once everyone is lying down, nobody else can come in.</td></tr>
</table></div>
<p><b>A question for Cedd.</b> The dream is now twenty-five minutes, down from thirty. It gives us five more minutes to get everyone lying down, and people are less likely to really fall asleep. Does that feel like the right length?</p>
</div></div></section>
'''+stops+'''
<section class="plate"><div class="frame">
<div class="num" lang="ja"><span>札</span></div>
<h2>How the Card Works</h2>
<div class="fr">from blank paper to a piece you can play</div>
'''+open('src/card.html').read()+'''
<div class="text">
<table>
<tr><td>made ahead</td><td>Each card is two thin sheets of washi with a tiny chip pressed between them, the same kind of chip that is in a contactless sticker. The chip holds one web link with its own number, and nothing is ever written to it after that. Cards are made in batches before the run, blank except for the title.</td></tr>
<tr><td>at the front door</td><td>The blank card is your ticket. As it is handed to you, it is tapped on a small reader, which ties it to your show.</td></tr>
<tr><td>the waking</td><td>The system records the piece your show wakes to and notes the all-time click count at that moment. Both are stored online, ready for every card from that show.</td></tr>
<tr><td>at the bar</td><td>A host presses a wax seal onto your card, to mark that you have woken. It happens here, and not at a door, because sealing a whole show's cards takes time and this is where people have it.</td></tr>
<tr><td>at home</td><td>Tap your phone to the card. Its link opens a quiet page that plays your piece and shows your click count. No app, and no printer anywhere.</td></tr>
</table>
<p><b>A simpler version:</b> print a code on the card to scan with the phone camera instead of the chip. No chips and no readers, but it loses the magic of just touching the card.</p>
<p class="open"><b>Open questions.</b> Cost per card for every guest, every night, and the design of the wax seal.</p>
</div>
</div></section>

<section class="plate"><div class="frame">
<div class="num" lang="ja"><span>音</span></div>
<h2>The Hum</h2>
<div class="fr">a low tone beneath each room</div>
'''+open('src/hum.html').read()+'''
<div class="text">
<p>Cedd\'s idea: beneath the sound design in every room, so low you may not notice it, there is a soft hum with a slow pulse inside it. These are binaural beats, each tuned to a different stage of the night.</p>
<table>
<tr><td>the pool room</td><td>theta, the drowsy state just before sleep, as people wind down</td></tr>
<tr><td>the tree room</td><td>delta, the slowest, the rhythm of deep sleep</td></tr>
<tr><td>the dawn room</td><td>where alpha and theta cross over, the edge between dreaming and awake</td></tr>
</table>
<p>Classic binaural beats are heard on headphones, with a slightly different tone in each ear. Here both tones play in the room and beat against each other in the air, so the pulse is something everyone shares.</p>
</div>
</div></section>

<section class="plate"><div class="frame">
<div class="num" lang="ja"><span>問</span></div>
<h2>Still Open</h2>
<div class="fr">to decide before pricing</div>
<div class="text">
<table>
<tr><td>shows a night</td><td>Decided: four, with tickets for five, six, seven and eight. Doors open at five and close at 10:30, so the last guests get an hour at the bar.</td></tr>
<tr><td>guests a show</td><td>250 as the estimate, 300 sold out. To settle: how many futons really fit around the tree.</td></tr>
<tr><td>loading in</td><td>Can 300 people be lying down, in the dark, in twenty minutes? The whole ninety minutes depends on it, so it is the first thing to test.</td></tr>
<tr><td>phones</td><td>Decided: guests keep their phones and can take photos and videos. No flash in any room, and no phones in the tree room.</td></tr>
<tr><td>bags and coats</td><td>TBD: should there be a bag and coat check, or not? Without one, the door is quicker, needs fewer staff, and there is no queue at the end. With one, nobody carries bags into the dark or lies down beside them.</td></tr>
<tr><td>rooms</td><td>TBD until we choose a stage. The pool room, the tree room and the dawn room each need to hold a full show of 300: standing, lying down, and standing.</td></tr>
<tr><td>the morning</td><td>TBD: how fast the light rises, so people leave on their own.</td></tr>
<tr><td>staff</td><td>Door, tea counter, tree ushers, waking guide, wax seals, bar and breakfast, shop: who and how many.</td></tr>
</table>
</div>
</div></section>

<section class="plate"><div class="frame">
<div class="num" lang="ja"><span>工</span></div>
<h2>Before the Stage</h2>
<div class="fr">the road there, in milestones</div>
<div class="text">
<p>Every week on a soundstage costs money before a single ticket is sold. So the night gets built small first.</p>
<p>Zack takes an artist studio, about 1,000 to 1,500 square feet, and builds a working miniature: a small pool, the Geiger counter lantern, a smaller tree, a handful of futons and the music, all running together. When the whole night works at that scale, the stage only has to hold the big build: the tree, the pools, the rooms.</p>
<p>That also shapes the money. Investors commit up front, and each piece is called only when its milestone is reached:</p>
<table>
<tr><td>one</td><td>the studio prototype: the tech and the feeling, working in a small room</td></tr>
<tr><td>two</td><td>the soundstage build: the full-size rooms</td></tr>
<tr><td>three</td><td>opening night</td></tr>
</table>
</div>
</div></section>
</main>
<script>
'''+open('src/floorplan.js').read()+'''
</script>
</body></html>'''
open('walkthrough.html','w').write(head+body)
