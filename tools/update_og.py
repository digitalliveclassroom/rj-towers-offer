# Points every page's WhatsApp preview (og:image / og:title) at today's "days left" image.
# Runs daily from GitHub Actions just after midnight Pakistan time.
import re, glob, datetime, os
BASE = open(os.path.join(os.path.dirname(__file__), "base_url.txt")).read().strip().rstrip("/")
pkt = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5)
left = (datetime.date(2027, 1, 1) - pkt.date()).days - 1   # same as the page timer's whole days
if left < 0:
    img, title = "og-end", "RJ Towers – New rates from 1 January 2027"
elif left == 0:
    img, title = "og-0", "LAST DAY! RJ Towers New Year Offer ends tonight"
else:
    img, title = f"og-{min(left,14)}", f"Only {left} day{'s' if left>1 else ''} left – RJ Towers New Year Offer"
for f in glob.glob("*.html"):
    s = open(f, encoding="utf-8").read()
    s = re.sub(r'(<meta property="og:image" content=")[^"]*', rf'\g<1>{BASE}/og/{img}.jpg', s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', rf'\g<1>{title}', s)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', rf'\g<1>{BASE}/{"" if f=="index.html" else f}', s)
    open(f, "w", encoding="utf-8", newline="\n").write(s)
print(img, "|", title)
