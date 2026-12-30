import os
import json

# --- CUSTOMIZE THESE ---
PARTNER_NAME = "Bambi❤️"
YOUR_NAME = "Menace"
START_DATE = "August 30, 2026"
MESSAGE = (
    "Four months down and honestly, you've made every single day way better "
    "just by being in it. From our random late-night talks to all the laughs, "
    "I wouldn't trade this for anything. Here's to many more months (and years) with you, I love you babe❤️."
)

# Add up to 100 reasons here! Each one in quotes with a comma at the end.
REASONS = [
    "The way you always know how to make me laugh when I'm stressed.",
    "How effortless everything feels when we're just hanging out.",
    "Your terrible jokes that I secretly love anyway.",
    "How genuinely kind and real you are.",
    "Your smile whenever you're excited about something.",
    "The way you listen to me even when I'm just rambling.",
    "How safe and comfortable I feel around you.",
    "The little random texts that brighten my whole day.",
    "How you never fail to hype me up.",
    "Just being you — that's more than enough.",
    "The way your eyes light up when you talk about things you care about.",
    "How you remember tiny details I mentioned weeks ago.",
    "Your voice when we're on a call late at night.",
    "How you make boring errands feel like a mini adventure.",
    "The patience you have with me on my chaotic days.",
    "Your honesty, even when it's uncomfortable.",
    "How good it feels to finally exhale when I'm with you.",
    "The inside jokes nobody else would ever understand.",
    "How thoughtful you are without making a big show of it.",
    "The way you check in on me when I go quiet.",
    "Your sense of humor — dry, random, or completely unhinged.",
    "How you're ambitious and still grounded.",
    "The comfort of your hugs.",
    "How you turn ordinary plans into core memories.",
    "Your curiosity about the world.",
    "How you support my goals like they're your own.",
    "The way you say my name.",
    "How you make me want to be a better version of myself.",
    "Your style and the way you carry yourself.",
    "How we can sit in silence and it's never awkward.",
    "The way you react to good news.",
    "Your resilience when life gets heavy.",
    "How you always share the best memes and reels.",
    "The warmth you bring into a room.",
    "How you don't pretend to be someone you're not.",
    "Your energy when we're actually having a good day.",
    "The way you look out for people you love.",
    "How you make me feel chosen, not just convenient.",
    "Your spontaneity.",
    "How you're my first thought when something funny happens.",
    "The way you handle disagreements with maturity.",
    "Your random food cravings.",
    "How you can be both soft and strong at the same time.",
    "The way you celebrate my small wins.",
    "Your honesty about what you're feeling.",
    "How easy it is to lose track of time talking to you.",
    "Your loyalty.",
    "The way you're still surprising me after four months.",
    "How you make tough weeks survivable.",
    "The songs that automatically remind me of you.",
    "Your willingness to try things with me.",
    "How you notice when my mood shifts.",
    "The way you laugh — especially the real, unguarded one.",
    "Your stubbornness (only a little bit).",
    "How you respect my space and my mind.",
    "The way you turn 'nothing much' into a two-hour conversation.",
    "Your heart.",
    "How you make me feel like home.",
    "The way you show up when it actually counts.",
    "Your creativity.",
    "How you don't overcomplicate loving someone.",
    "The random voice notes.",
    "How you keep me grounded when I overthink.",
    "Your perspective on life.",
    "How you make me proud to call you mine.",
    "The way you text back when you finally get a free second.",
    "Your playfulness.",
    "How you're gentle with my flaws.",
    "The way you plan (or don't plan) things with me.",
    "Your ability to read the room.",
    "How you never make me feel like a burden.",
    "The way you light up in photos.",
    "Your determination.",
    "How you make mornings and nights feel connected.",
    "Your loyalty to your own standards.",
    "The way you forgive and move forward.",
    "Your chaotic good side.",
    "How you're still my favorite notification.",
    "The way you talk about your future.",
    "How you make me feel understood.",
    "Your small acts of care.",
    "How you're brave enough to be vulnerable.",
    "The way you turn bad days around.",
    "Your wit.",
    "How you remember my comfort things.",
    "The way we match each other's pace.",
    "Your warmth when you're tired.",
    "How you make distance feel smaller.",
    "Your standards and self-respect.",
    "How you make me smile at my screen for no reason.",
    "Your genuine appreciation for little moments.",
    "How you bring out my softer side.",
    "The way you keep things real.",
    "How much better these past four months have been with you.",
    "Your laugh after a long day.",
    "How you still give me butterflies.",
    "The memories we haven't even made yet.",
    "How you make 'us' feel natural.",
    "Every single day you choose to stay.",
    "Simply because it's you.",]
    # Keep adding lines here until you hit 100!

# --- HTML GENERATOR ---
reasons_html = "\n".join(
    f'<li><span class="num">{i+1}.</span> <span>{reason}</span></li>'
    for i, reason in enumerate(REASONS)
)
reasons_json = json.dumps(REASONS)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Happy 4 Months Anniversary, {PARTNER_NAME}</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
      background: linear-gradient(135deg, #2b1055, #7597de, #ff758c);
      background-size: 300% 300%;
      animation: gradientShift 12s ease infinite;
      color: #fff;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
      overflow-x: hidden;
    }}
    @keyframes gradientShift {{
      0% {{ background-position: 0% 50%; }}
      50% {{ background-position: 100% 50%; }}
      100% {{ background-position: 0% 50%; }}
    }}
    .card {{
      background: rgba(255, 255, 255, 0.14);
      backdrop-filter: blur(14px);
      border: 1px solid rgba(255, 255, 255, 0.25);
      border-radius: 24px;
      max-width: 580px;
      width: 100%;
      padding: 36px 28px;
      text-align: center;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.25);
      position: relative;
      z-index: 2;
    }}
    .badge {{
      display: inline-block;
      background: rgba(255, 255, 255, 0.2);
      padding: 6px 16px;
      border-radius: 999px;
      font-size: 0.85rem;
      letter-spacing: 1px;
      text-transform: uppercase;
      margin-bottom: 16px;
    }}
    h1 {{
      font-size: 2.2rem;
      margin-bottom: 10px;
      line-height: 1.2;
    }}
    .subtitle {{
      font-size: 0.95rem;
      opacity: 0.85;
      margin-bottom: 20px;
    }}
    .message {{
      font-size: 1.05rem;
      line-height: 1.65;
      margin-bottom: 24px;
    }}
    h2 {{
      font-size: 1.2rem;
      margin-bottom: 12px;
      letter-spacing: 0.5px;
    }}
    .spotlight {{
      background: rgba(255, 255, 255, 0.18);
      border: 1px solid rgba(255, 255, 255, 0.25);
      border-radius: 16px;
      padding: 18px 20px;
      margin-bottom: 14px;
      min-height: 76px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.02rem;
      line-height: 1.5;
    }}
    .btn-row {{
      display: flex;
      gap: 10px;
      justify-content: center;
      flex-wrap: wrap;
      margin-bottom: 24px;
    }}
    button {{
      background: #fff;
      color: #6a1b9a;
      border: none;
      padding: 12px 22px;
      border-radius: 999px;
      font-size: 0.95rem;
      font-weight: 700;
      cursor: pointer;
      transition: transform 0.2s, box-shadow 0.2s;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
    }}
    button.secondary {{
      background: rgba(255, 255, 255, 0.22);
      color: #fff;
      border: 1px solid rgba(255, 255, 255, 0.35);
    }}
    button:hover {{
      transform: translateY(-2px) scale(1.03);
      box-shadow: 0 12px 24px rgba(0, 0, 0, 0.25);
    }}
    .reasons-box {{
      max-height: 240px;
      overflow-y: auto;
      text-align: left;
      padding-right: 6px;
      margin-bottom: 22px;
      border-radius: 14px;
    }}
    .reasons-box::-webkit-scrollbar {{ width: 6px; }}
    .reasons-box::-webkit-scrollbar-thumb {{
      background: rgba(255, 255, 255, 0.35);
      border-radius: 999px;
    }}
    ul {{ list-style: none; }}
    li {{
      background: rgba(255, 255, 255, 0.12);
      padding: 10px 14px;
      border-radius: 10px;
      margin-bottom: 8px;
      font-size: 0.95rem;
      display: flex;
      gap: 10px;
      line-height: 1.45;
    }}
    .num {{
      font-weight: 700;
      color: #ffcad4;
      min-width: 26px;
    }}
    .footer {{
      margin-top: 10px;
      font-size: 0.9rem;
      opacity: 0.85;
    }}
    .floating-heart {{
      position: fixed;
      bottom: -30px;
      font-size: 24px;
      animation: floatUp 4s ease-in forwards;
      pointer-events: none;
      z-index: 1;
    }}
    @keyframes floatUp {{
      0% {{ transform: translateY(0) scale(1); opacity: 1; }}
      100% {{ transform: translateY(-110vh) scale(1.6); opacity: 0; }}
    }}
  </style>
</head>
<body>
  <div class="card">
    <div class="badge">Since {START_DATE}</div>
    <h1>Happy 4 Month Anniversary, {PARTNER_NAME} ❤️</h1>
    <p class="subtitle">4 months, countless memories, still my favorite person.</p>
    <p class="message">{MESSAGE}</p>

    <h2>{len(REASONS)} Reasons Why I Love You</h2>
    <div class="spotlight" id="spotlight">Tap "Next Reason" to start reading ✨</div>
    <div class="btn-row">
      <button onclick="nextReason()">Next Reason</button>
      <button class="secondary" onclick="sendHearts()">Tap for a hug</button>
    </div>

    <div class="reasons-box">
      <ul>
        {reasons_html}
      </ul>
    </div>

    <div class="footer">Always yours, <strong>{YOUR_NAME}</strong></div>
  </div>

  <script>
    const reasons = {reasons_json};
    let idx = 0;

    function nextReason() {{
      const box = document.getElementById("spotlight");
      box.textContent = "#" + (idx + 1) + ": " + reasons[idx];
      idx = (idx + 1) % reasons.length;
    }}

    function sendHearts() {{
      const emojis = ["❤️", "💖", "💜", "✨", "🥰"];
      for (let i = 0; i < 20; i++) {{
        setTimeout(() => {{
          const heart = document.createElement("div");
          heart.className = "floating-heart";
          heart.textContent = emojis[Math.floor(Math.random() * emojis.length)];
          heart.style.left = Math.random() * 100 + "vw";
          heart.style.fontSize = (Math.random() * 18 + 18) + "px";
          document.body.appendChild(heart);
          setTimeout(() => heart.remove(), 4000);
        }}, i * 80);
      }}
    }}
  </script>
</body>
</html>
"""

os.makedirs("dist", exist_ok=True)
with open("dist/index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Site built successfully with {len(REASONS)} reasons in dist/index.html!")
