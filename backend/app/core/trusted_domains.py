# Strictly restricted government, defense & academic domain suffixes
TRUSTED_SUFFIXES = (
    ".gov.in", ".nic.in", ".ac.in", ".edu.in", ".res.in",
    ".gov", ".edu", ".mil"
)

# Verified Global & Indian Trusted Brands
TRUSTED_DOMAINS = {
    # --- Global Big Tech, Cloud & Developer Platforms ---
    "google.com", "google.co.in", "youtube.com", "youtu.be", "gmail.com",
    "microsoft.com", "live.com", "outlook.com", "office.com", "azure.com",
    "apple.com", "icloud.com", "github.com", "gitlab.com", "bitbucket.org",
    "stackoverflow.com", "openai.com", "chatgpt.com", "anthropic.com",
    "meta.com", "facebook.com", "fb.me", "instagram.com", "whatsapp.com", "wa.me",
    "x.com", "twitter.com", "linkedin.com", "reddit.com", "discord.com",
    "telegram.org", "t.me", "snapchat.com", "pinterest.com", "quora.com",
    "netflix.com", "spotify.com", "adobe.com", "canva.com", "figma.com",
    "notion.so", "slack.com", "zoom.us", "dropbox.com", "cloudflare.com",
    "aws.amazon.com", "digitalocean.com", "vercel.com", "netlify.com", "heroku.com",

    # --- Indian Banks, Finance, UPI & Investments ---
    "sbi.co.in", "onlinesbi.sbi", "yonosbi.com",
    "hdfcbank.com", "hdfc.com",
    "icicibank.com",
    "axisbank.com",
    "kotak.com", "kotakbank.com",
    "pnbindia.in", "netpnb.com",
    "bankofbaroda.in",
    "canarabank.com",
    "unionbankofindia.co.in",
    "indusind.com",
    "yesbank.in",
    "idfcfirstbank.com",
    "federalbank.co.in",
    "rbi.org.in", "npci.org.in", "bhimupi.org.in",
    "paytm.com", "phonepe.com", "gpay.app", "cred.club",
    "razorpay.com", "cashfree.com", "payu.in", "billdesk.com",
    "zerodha.com", "kite.zerodha.com", "groww.in", "upstox.com", "angelone.in",
    "bajajfinserv.in", "licindia.in", "policybazaar.com",

    # --- Global Banks & Payment Gateways ---
    "paypal.com", "stripe.com", "wise.com", "revolut.com",
    "visa.com", "mastercard.com", "americanexpress.com",
    "chase.com", "bankofamerica.com", "citibank.com", "wellsfargo.com",
    "hsbc.com", "hsbc.co.in", "barclays.co.uk", "sc.com",

    # --- Indian & Global Telecom / ISPs ---
    "jio.com", "myjio.com", "jiomart.com", "jiocinema.com",
    "airtel.in", "airtel.com",
    "vi.in", "myvi.in",
    "bsnl.co.in",
    "att.com", "verizon.com", "t-mobile.com", "vodafone.com",

    # --- E-Commerce, Food, Grocery & Travel ---
    "amazon.in", "amazon.com", "amzn.in", "amzn.to", "primevideo.com",
    "flipkart.com", "fkrt.it", "myntra.com", "ajio.com", "nykaa.com",
    "meesho.com", "snapdeal.com", "tatacliq.com", "croma.com", "reliancedigital.in",
    "zomato.com", "swiggy.com", "blinkit.com", "zeptonow.com", "bigbasket.com",
    "uber.com", "olacabs.com", "rapido.bike",
    "irctc.co.in", "makemytrip.com", "goibibo.com", "cleartrip.com", "easemytrip.com",
    "yatra.com", "redbus.in", "abhibus.com", "ixigo.com",
    "goindigo.in", "airindia.com", "akasaair.com",
    "booking.com", "airbnb.com", "airbnb.co.in", "agoda.com", "expedia.com",
    "bookmyshow.com", "district.in",

    # --- EdTech, Jobs & Indian Digital Services ---
    "coursera.org", "udemy.com", "edx.org", "nptel.ac.in",
    "geeksforgeeks.org", "leetcode.com", "hackerrank.com", "codeforces.com",
    "naukri.com", "internshala.com", "indeed.com", "glassdoor.com",
    "digilocker.gov.in", "uidai.gov.in", "incometax.gov.in", "parivahan.gov.in",
    "epfindia.gov.in", "umang.gov.in", "passportindia.gov.in","nykaa.co", "fkrt.it", "myntr.it", "ajio.me", "msho.in", "zoma.to", "swiggy.in", "paytm.me"
}


def is_trusted_domain(hostname: str) -> bool:
    if not hostname:
        return False
    hostname = hostname.lower().strip(".")
    if hostname.endswith(TRUSTED_SUFFIXES):
        return True
    return any(hostname == d or hostname.endswith("." + d) for d in TRUSTED_DOMAINS)