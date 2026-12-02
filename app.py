import os
from flask import Flask, request, redirect, url_for, render_template_string
from markupsafe import Markup, escape

app = Flask(__name__)
app.secret_key = os.environ.get("DEALGUARD_SECRET_KEY", "dealguard-demo-key")

BASE = """
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{ title }} | DealGuard</title>
<style>
:root{--ink:#17243b;--muted:#68758c;--purple:#6658c8;--pink:#f7e9f1;--yellow:#fff4ce;--line:#e8eaf2;--bg:#f7f7fb}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,Arial,sans-serif}
header{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:5}
.nav{max-width:1160px;margin:auto;padding:17px 24px;display:flex;align-items:center;justify-content:space-between;gap:20px}
.brand{font-size:25px;font-weight:850;color:var(--purple);text-decoration:none;letter-spacing:-1px}
nav{display:flex;gap:8px;flex-wrap:wrap}nav a{color:#526078;text-decoration:none;padding:9px 13px;border-radius:9px;font-weight:650;font-size:14px}
nav a.active,nav a:hover{background:#f0edff;color:var(--purple)}
main{max-width:1160px;margin:42px auto;padding:0 24px 55px}
.hero{background:linear-gradient(120deg,#fff 0%,#fff9fc 56%,#fff9e9 100%);border:1px solid var(--line);border-radius:25px;padding:48px;box-shadow:0 16px 50px #26304a0b}
.eyebrow{display:inline-block;background:var(--pink);color:#865078;border-radius:30px;padding:6px 13px;font-size:12px;font-weight:800;letter-spacing:.7px;text-transform:uppercase}
h1{font-size:clamp(34px,5vw,54px);line-height:1.12;letter-spacing:-1.8px;margin:17px 0 14px}
h1 span{color:var(--purple)}h2{font-size:26px;margin:0 0 12px}h3{margin:0 0 8px;color:var(--purple)}
p{margin:8px 0}.muted{color:var(--muted)}.lead{font-size:18px;max-width:720px;color:var(--muted)}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}
.btn{display:inline-block;border:0;background:var(--purple);color:#fff;text-decoration:none;padding:13px 20px;border-radius:11px;font-weight:750;cursor:pointer;font-size:15px}
.btn.secondary{background:#fff;color:var(--purple);border:1px solid #dcd7fb}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:17px;margin-top:23px}
.card,.panel{background:#fff;border:1px solid var(--line);border-radius:19px;padding:24px;box-shadow:0 10px 35px #26304a08}
.card p{color:var(--muted)}.icon{width:42px;height:42px;border-radius:13px;background:#f0edff;display:grid;place-items:center;font-size:21px;margin-bottom:15px}
.section{margin-top:30px}.split{display:grid;grid-template-columns:1.1fr .9fr;gap:20px;margin-top:22px}
label{display:block;font-weight:700;margin:14px 0 6px;font-size:14px}
input,select,textarea{width:100%;padding:13px 14px;border:1px solid #dce1ed;border-radius:10px;font:inherit;background:#fff;color:var(--ink)}
textarea{min-height:115px;resize:vertical}.formgrid{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}
.full{grid-column:1/-1}.notice{background:var(--yellow);padding:13px 16px;border-radius:11px;color:#725b1b;margin:14px 0}
.result{background:#f5f3ff;border:1px solid #e2ddff;padding:20px;border-radius:15px;margin-top:20px}
.score{font-size:48px;font-weight:850;color:var(--purple);line-height:1.1}
.pill{display:inline-block;padding:5px 11px;border-radius:30px;background:#e8f7f2;color:#087967;font-weight:800;font-size:13px}
.warning{background:#fff5e7;padding:11px 13px;border-radius:9px;margin:8px 0;color:#78551c}
footer{border-top:1px solid var(--line);background:#fff;text-align:center;padding:24px;color:var(--muted);font-size:13px}
@media(max-width:760px){.nav{align-items:flex-start;flex-direction:column}.grid,.split{grid-template-columns:1fr}.hero{padding:29px 23px}.formgrid{grid-template-columns:1fr}main{margin-top:25px}}
</style></head><body>
<header><div class="nav"><a class="brand" href="/">DealGuard<span style="color:#f0bd54">.</span></a>
<nav>
<a class="{{ 'active' if active=='home' else '' }}" href="/">Home</a>
<a class="{{ 'active' if active=='verify' else '' }}" href="/deal-verification">Deal Verification</a>
<a class="{{ 'active' if active=='review' else '' }}" href="/review">Review</a>
<a class="{{ 'active' if active=='dark' else '' }}" href="/dark-pattern-detection">Dark Pattern Detection</a>
</nav></div></header>
<main>{{ content }}</main><footer>DealGuard · Intelligent E-Commerce Deal Verification and Dark Pattern Detection System<br>Academic prototype — always verify offer details with the retailer.</footer>
</body></html>
"""

def page(title, active, content):
    return render_template_string(BASE, title=title, active=active, content=Markup(content))

@app.get("/")
def home():
    content = """
<section class="hero"><span class="eyebrow">Shop smarter · Stay protected</span>
<h1>Don't just chase a discount.<br><span>Verify the deal.</span></h1>
<p class="lead">DealGuard is an intelligent e-commerce deal checking prototype designed to help shoppers examine advertised discounts, spot suspicious pricing signals and recognise manipulative shopping patterns.</p>
<div class="actions"><a class="btn" href="/deal-verification">Verify a Deal →</a><a class="btn secondary" href="/dark-pattern-detection">Check Dark Patterns</a></div></section>
<section class="grid">
<article class="card"><div class="icon">🛡️</div><h3>Deal Verification</h3><p>Compare original and sale prices, validate advertised discounts and estimate the total payable amount.</p><a href="/deal-verification">Verify your deal →</a></article>
<article class="card"><div class="icon">⭐</div><h3>Customer Review</h3><p>Share your shopping experience and help build awareness about transparent online offers.</p><a href="/review">Write a review →</a></article>
<article class="card"><div class="icon">🔎</div><h3>Dark Pattern Detection</h3><p>Check for urgency messages, scarcity claims, hidden charges and other potentially manipulative design signals.</p><a href="/dark-pattern-detection">Detect patterns →</a></article>
</section>
<section class="section panel"><h2>How DealGuard works</h2><div class="grid"><div><h3>01 · Enter details</h3><p class="muted">Provide the offer information visible on the shopping page.</p></div><div><h3>02 · Analyse signals</h3><p class="muted">The prototype checks calculations and user-reported warning signs.</p></div><div><h3>03 · Review findings</h3><p class="muted">Read the score and reasons before making your own purchase decision.</p></div></div></section>
"""
    return page("Home", "home", content)

@app.route("/deal-verification", methods=["GET", "POST"])
def deal_verification():
    result_html = ""
    if request.method == "POST":
        try:
            original=float(request.form.get("original",""))
            sale=float(request.form.get("sale",""))
            advertised=float(request.form.get("discount",""))
            delivery=float(request.form.get("delivery","0") or 0)
            if original <= 0 or sale < 0 or sale > original or delivery < 0 or not 0 <= advertised <= 100:
                raise ValueError
            actual=(original-sale)/original*100
            flags=[]
            penalty=0
            if abs(actual-advertised)>2:
                flags.append("The advertised discount differs from the calculated discount.")
                penalty+=35
            if request.form.get("timer")=="yes":
                flags.append("A countdown timer is present. Confirm that its deadline is genuine.")
                penalty+=10
            if request.form.get("stock")=="yes":
                flags.append("A low-stock warning is present. Verify the stock claim.")
                penalty+=10
            if request.form.get("hidden")=="yes":
                flags.append("Additional charges may appear during checkout.")
                penalty+=15
            if delivery>0: flags.append(f"Delivery charge of ₹{delivery:.2f} is included in the total.")
            if not flags: flags.append("No major warning signals were reported in the information entered.")
            score=max(0,100-penalty)
            label="Legit Deal" if score>=80 else ("Average Deal" if score>=50 else "Suspicious Deal")
            result_html=f'<div class="result"><div class="score">{score}/100</div><span class="pill">{label}</span><h3 style="margin-top:17px">Analysis findings</h3><p>Calculated discount: <b>{actual:.2f}%</b> · Advertised discount: <b>{advertised:.2f}%</b></p><p>Total payable (including delivery): <b>₹{sale+delivery:.2f}</b></p>'+''.join(f'<div class="warning">• {escape(x)}</div>' for x in flags)+'</div>'
        except (ValueError, TypeError):
            result_html='<div class="notice">Please enter valid prices and a discount between 0 and 100. Sale price cannot exceed original price.</div>'
    content = """
<section class="panel"><span class="eyebrow">Page 02 · Deal analysis</span><h1>Deal <span>Verification</span></h1><p class="lead">Check whether the advertised discount matches the actual price reduction and review possible warning signals.</p>
<form method="post"><div class="formgrid">
<div><label>Original price (₹)</label><input name="original" type="number" min="0.01" step="0.01" required placeholder="e.g. 5000"></div>
<div><label>Sale price (₹)</label><input name="sale" type="number" min="0" step="0.01" required placeholder="e.g. 3499"></div>
<div><label>Advertised discount (%)</label><input name="discount" type="number" min="0" max="100" step="0.01" required placeholder="e.g. 30"></div>
<div><label>Delivery charge (₹)</label><input name="delivery" type="number" min="0" step="0.01" value="0"></div>
<div><label>Countdown timer shown?</label><select name="timer"><option value="no">No</option><option value="yes">Yes</option></select></div>
<div><label>Low-stock warning shown?</label><select name="stock"><option value="no">No</option><option value="yes">Yes</option></select></div>
<div class="full"><label>Hidden checkout charges noticed?</label><select name="hidden"><option value="no">No</option><option value="yes">Yes</option></select></div>
</div><button class="btn" type="submit">Verify This Deal →</button></form>
RESULT_PLACEHOLDER
<div class="notice">Prototype note: the score is based on entered information and transparent rules. It does not independently verify retailer price history.</div></section>
"""
    content=content.replace("RESULT_PLACEHOLDER", result_html)
    return page("Deal Verification","verify",content)

@app.route("/review", methods=["GET","POST"])
def review():
    confirmation=""
    if request.method=="POST":
        name=escape(request.form.get("name","Guest").strip() or "Guest")
        rating=escape(request.form.get("rating",""))
        message=escape(request.form.get("message","").strip())
        if message:
            confirmation=f'<div class="result"><span class="pill">Review submitted</span><h3>Thank you, {name}!</h3><p>Your {rating}-star feedback has been received in this demo session.</p><p>{message}</p></div>'
        else:
            confirmation='<div class="notice">Please write a short review before submitting.</div>'
    content = """
<section class="panel"><span class="eyebrow">Page 03 · Customer feedback</span><h1>Share your <span>Review</span></h1><p class="lead">Tell us about your experience with online deals, pricing transparency and shopping website practices.</p>
<form method="post"><label>Your name (optional)</label><input name="name" placeholder="Enter your name">
<label>Overall rating</label><select name="rating" required><option value="">Choose a rating</option><option value="5">★★★★★ — Excellent</option><option value="4">★★★★ — Good</option><option value="3">★★★ — Average</option><option value="2">★★ — Poor</option><option value="1">★ — Very poor</option></select>
<label>Your review</label><textarea name="message" required placeholder="Describe your shopping experience..."></textarea>
<button class="btn" type="submit">Submit Review →</button></form>
CONFIRM_PLACEHOLDER
<div class="notice">Demo limitation: reviews are displayed as a submission confirmation and are not saved to a permanent database.</div></section>
"""
    return page("Review","review",content.replace("CONFIRM_PLACEHOLDER",confirmation))

@app.route("/dark-pattern-detection", methods=["GET","POST"])
def dark_pattern_detection():
    report=""
    if request.method=="POST":
        checks=[
            ("timer","Countdown timer that creates pressure to buy"),
            ("scarcity","Low-stock or limited-quantity message"),
            ("social","Claims such as “many people are viewing this”"),
            ("hidden","Extra fees revealed late in checkout"),
            ("forced","Unwanted items added or difficult cancellation"),
            ("nagging","Repeated pop-ups or pressure prompts")
        ]
        selected=[label for key,label in checks if request.form.get(key)=="yes"]
        count=len(selected)
        level="No reported signals" if count==0 else ("Some warning signs" if count<=2 else "Multiple warning signs")
        report=f'<div class="result"><div class="score">{count}/6</div><span class="pill">{escape(level)}</span><h3 style="margin-top:17px">Detected signals</h3>'
        report += ''.join(f'<div class="warning">⚠ {escape(x)}</div>' for x in selected) if selected else '<p>No signals were selected. Continue to check the full checkout process.</p>'
        report += '<p class="muted">This checklist identifies user-reported design signals; it does not prove intent or automatically inspect a live website.</p></div>'
    content = """
<section class="panel"><span class="eyebrow">Page 04 · Interface transparency</span><h1>Dark Pattern <span>Detection</span></h1><p class="lead">Dark patterns are interface designs that may pressure, mislead or confuse people into making choices they did not intend.</p>
<form method="post"><p class="muted">Select the behaviours you noticed on the shopping website.</p>
<div class="formgrid">
<div><label>Countdown pressure</label><select name="timer"><option value="no">Not noticed</option><option value="yes">Present</option></select></div>
<div><label>Scarcity / low-stock message</label><select name="scarcity"><option value="no">Not noticed</option><option value="yes">Present</option></select></div>
<div><label>Social-pressure message</label><select name="social"><option value="no">Not noticed</option><option value="yes">Present</option></select></div>
<div><label>Hidden extra fees</label><select name="hidden"><option value="no">Not noticed</option><option value="yes">Present</option></select></div>
<div><label>Forced action or difficult cancellation</label><select name="forced"><option value="no">Not noticed</option><option value="yes">Present</option></select></div>
<div><label>Repeated pop-ups / nagging</label><select name="nagging"><option value="no">Not noticed</option><option value="yes">Present</option></select></div>
</div><button class="btn" type="submit">Detect Dark Patterns →</button></form>
REPORT_PLACEHOLDER
<div class="notice">Tip: read the final price, check subscription terms and avoid making rushed decisions based only on urgency messages.</div></section>
"""
    return page("Dark Pattern Detection","dark",content.replace("REPORT_PLACEHOLDER",report))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT",5000)))
