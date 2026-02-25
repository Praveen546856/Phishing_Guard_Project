from flask import Flask, render_template, request
import re

app = Flask(__name__)

spam_words = [
    "free", "win", "winner", "click", "offer",
    "urgent", "money", "prize", "lottery"
]

phishing_words = [
    "login", "verify", "update", "bank", "account"
]

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    reason = None
    detected_url = None

    if request.method == "POST":
        email_text = request.form["email"].lower()

        # URL extract using regex
        urls = re.findall(r'(https?://\S+)', email_text)
        if urls:
            detected_url = urls[0]

        # Spam check
        for word in spam_words:
            if word in email_text:
                result = "SPAM EMAIL"
                reason = f"Spam keyword detected: {word}"
                break

        # Phishing check
        if result is None:
            if detected_url:
                result = "PHISHING EMAIL"
                reason = "Suspicious URL detected"
            else:
                for word in phishing_words:
                    if word in email_text:
                        result = "PHISHING EMAIL"
                        reason = f"Phishing keyword detected: {word}"
                        break

        # Safe
        if result is None:
            result = "SAFE EMAIL"
            reason = "No spam or phishing patterns found"

    return render_template(
        "index.html",
        result=result,
        reason=reason,
        detected_url=detected_url
    )

if __name__ == "__main__":
    app.run(debug=True)
