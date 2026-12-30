import os

# --- CUSTOMIZE THESE ---
PARTNER_NAME = "Bambi❤️"
YOUR_NAME = "Menace"
START_DATE = "August 30, 2026"
MESSAGE = (
    "Four months down and honestly, you've made every single day way better "
    "just by being in it. From our random late-night talks to all the laughs, "
    "I wouldn't trade this for anything. Here's to many more months (and years) with you, I love you babe❤️."
)

REASONS = [
    "The way you always know how to make me laugh when I'm stressed.",
    "How effortless everything feels when we're just hanging out.",
    "Your terrible jokes that I secretly love anyway.",
    "How genuinely kind and real you are."
]

# --- HTML GENERATOR ---
reasons_html = "\n".join(
    f'<li><span class="heart">♥</span> {reason}</li>' for reason in REASONS
)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Happy 4 Months, {PARTNER_NAME}</title>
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
      max-width: 560px;
      width: 100%;
      padding: 40px 32px;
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
      margin-bottom: 18px;
    }}
    h1 {{
      font-size: 2.3rem;
      margin-bottom: 12px;
      line-height: 1.2;
    }}
    .subtitle {{
      font-size: 0.95rem;
      opacity: 0.85;
      margin-bottom: 24px;
    }}
    .message {{
      font-size: 1.08rem;
      line-height: 1.7;
      margin-bottom: 28px;
    }}
    h2 {{
      font-size: 1.2rem;
      margin-bottom: 14px;
      letter-spacing: 0.5px;
    }}
    ul {{
      list-style: none;
      text-align: left;
      margin-bottom: 30px;
    }}
    li {{
      background: rgba(255, 255, 255, 0.12);
      padding: 12px 16px;
      border-radius: 12px;
      margin-bottom: 10px;
      font-size: 0.98rem;
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .heart {{ color: #ffcad4; font-size: 1.1rem; }}
    button {{
      background: #fff;
      color: #6a1b9a;
      border: none;
      padding: 14px 28px;
      border-radius: 999px;
      font-size: 1rem;
      font-weight: 700;
      cursor: pointer;
      transition: transform 0.2s, box-shadow 0.2s;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
    }}
    button:hover {{
      transform: translateY(-2px) scale(1.03);
      box-shadow: 0 12px 24px rgba(0, 0, 0, 0.25);
    }}
    .footer {{
      margin-top: 26px;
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
    <h1>Happy 4 Months, {PARTNER_NAME} ❤️</h1>
    <p class="subtitle">4 months, countless memories, still my favorite person.</p>
    <p class="message">{MESSAGE}</p>

    <h2>4 Things I Love About You</h2>
    <ul>
      {reasons_html}
    </ul>

    <button onclick="sendHearts()">Tap for a hug</button>
    <div class="footer">Always yours, <strong>{YOUR_NAME}</strong></div>
  </div>

  <script>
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

print("Site built successfully in dist/index.html!")