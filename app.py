import os
from flask import Flask, request, render_template_string

app = Flask(__name__)
app.secret_key = os.environ.get("DEALGUARD_SECRET_KEY", "dealguard-demo-key")

PAGE = """
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DealGuard | Deal Verification</title><style>
*{box-sizing:border-box}body{margin:0;background:#f6f7fc;color:#17243b;font:16px Arial,sans-serif}
nav{padding:22px 8%;background:white;border-bottom:1px solid #e8eaf3;display:flex;justify-content:space-between}
nav b{font-size:24px;color:#6558c8}.wrap{max-width:1000px;margin:55px auto;padding:20px}
.hero,.panel,.feature{background:white;border:1px solid #e8eaf3;border-radius:22px;padding:28px;box-shadow:0 15px 45px #27305212}
h1{font-size:42px;margin:10px 0;color:#17243b}h1 span{color:#6558c8}.muted{color:#66758d;line-height:1.7}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:20px}.features{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px}
label{display:block;font-weight:bold;margin:14px 0 7px}input,select{width:100%;padding:13px;border:1px solid #dce1ee;border-radius:10px;font-size:16px}
button{margin-top:18px;background:#6558c8;color:white;border:0;border-radius:10px;padding:14px 22px;font-weight:bold;cursor:pointer}
.score{font-size:52px;color:#6558c8;font-weight:bold}.tag{display:inline-block;padding:8px 14px;background:#e7f7f3;color:#087c70;border-radius:20px;font-weight:bold}
.warn{background:#fff7e9;padding:12px;border-radius:10px;margin:8px 0}.feature h3{color:#6558c8}
@media(max-width:700px){.grid,.features{grid-template-columns:1fr}h1{font-size:32px}}
</style></head><body><nav><b>DealGuard</b><span>Intelligent E-Commerce Deal Verification</span></nav><main class="wrap">
<section class="hero"><p class="tag">SMART SHOPPING CHECK</p><h1>Verify deals before <span>you buy.</span></h1>
<p class="muted">DealGuard checks discount calculations, unusual pricing and common dark-pattern signals such as countdown timers, low-stock warnings and hidden charges.</p>
<form method="post" action="/analyse" class="grid">
<div><label>Original price (₹)</label><input name="original" type="number" min="1" step=".01" required placeholder="e.g. 5000"></div>
<div><label>Discounted price (₹)</label><input name="sale" type="number" min="0" step=".01" required placeholder="e.g. 3499"></div>
<div><label>Advertised discount (%)</label><input name="discount" type="number" min="0" max="100" step=".01" required placeholder="e.g. 30"></div>
<div><label>Delivery charge (₹)</label><input name="delivery" type="number" min="0" step=".01" value="0"></div>
<div><label>Countdown timer shown?</label><select name="timer"><option>No</option><option>Yes</option></select></div>
<div><label>Low-stock warning shown?</label><select name="stock"><option>No</option><option>Yes</option></select></div>
<div><label>Hidden checkout charges?</label><select name="hidden"><option>No</option><option>Yes</option></select></div>
<div><label>Product category</label><select name="category"><option>Electronics</option><option>Fashion</option><option>Beauty & Personal Care</option><option>Home & Kitchen</option><option>Other</option></select></div>
</div><button type="submit">Analyse this deal →</button></form></section>
<div class="features"><article class="feature"><h3>Discount check</h3><p class="muted">Compare the advertised discount with the calculated discount.</p></article><article class="feature"><h3>Dark patterns</h3><p class="muted">Flag urgency and scarcity signals for careful review.</p></article><article class="feature"><h3>Deal score</h3><p class="muted">Get a transparent rule-based score with reasons.</p></article></div>
{% if result %}<section class="panel" style="margin-top:22px"><h2>Deal analysis</h2><div class="score">{{result.score}}/100</div><p class="tag">{{result.label}}</p><p>Calculated discount: <b>{{result.calculated}}%</b> · Advertised: <b>{{result.advertised}}%</b></p><p>Total including delivery: <b>₹{{result.total}}</b></p><h3>Signals and findings</h3>{% for w in result.warnings %}<div class="warn">{{w}}</div>{% endfor %}</section>{% endif %}
<p class="muted" style="margin-top:25px">Academic prototype: results are rule-based and depend on the information entered. This is not a guarantee that a retailer or offer is genuine.</p></main></body></html>
"""

@app.get("/")
def home():
    return render_template_string(PAGE)

@app.post("/analyse")
def analyse():
    try:
        original = float(request.form["original"])
        sale = float(request.form["sale"])
        advertised = float(request.form["discount"])
        delivery = float(request.form.get("delivery", 0))
        if original <= 0 or sale < 0 or delivery < 0 or sale > original:
            raise ValueError()
    except (ValueError, TypeError, KeyError):
        return "Please enter valid prices and discount values. <a href='/'>Go back</a>", 400
    calculated = (original - sale) / original * 100
    penalty, warnings = 0, []
    if abs(advertised - calculated) > 2:
        penalty += 35
        warnings.append("Advertised discount does not match the calculated discount.")
    if request.form.get("timer") == "Yes":
        penalty += 10
        warnings.append("A countdown timer was reported. Verify that the deadline is genuine.")
    if request.form.get("stock") == "Yes":
        penalty += 10
        warnings.append("A low-stock warning was reported. Verify the stock claim.")
    if request.form.get("hidden") == "Yes":
        penalty += 15
        warnings.append("Additional charges were reportedly revealed at checkout.")
    if delivery > 0:
        warnings.append("Delivery charges are included in the total payable amount.")
    score = max(0, 100 - penalty)
    label = "Legit Deal" if score >= 80 else ("Average Deal" if score >= 50 else "Suspicious Deal")
    if not warnings:
        warnings.append("No major issues were detected from the information entered.")
    result = {"score":score,"label":label,"calculated":round(calculated,2),"advertised":round(advertised,2),"total":round(sale+delivery,2),"warnings":warnings}
    return render_template_string(PAGE, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
