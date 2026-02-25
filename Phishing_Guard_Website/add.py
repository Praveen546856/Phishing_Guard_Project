from flask import Flask, render_template, request
import re

app = Flask(__name__)

# spam keywords
spam_words = [
    "free", "win", "winner", "click", "offer",
    "urgent", "money", "prize", "lottery"
]

# phishing keywords / patterns
phishing_words = [
    "http://", "https://", "bit.ly", "tinyurl",
    "login", "verify", "update", "bank", "account"
]

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    reason = None

    if request.method == "POST":
        email_text = request.form["email"].lower()

        # check spam
        for word in spam_words:
            if word in email_text:
                result = "SPAM EMAIL"
                reason = f"Spam keyword detected: {word}"
                break

        # check phishing URL
        if result is None:
            for pword in phishing_words:
                if pword in email_text:
                    result = "PHISHING EMAIL"
                    reason = f"Suspicious link or keyword: {pword}"
                    break

        if result is None:
            result = "SAFE EMAIL"
            reason = "No spam or phishing patterns found"

    return render_template("index.html", result=result, reason=reason)

if __name__ == "__main__":
    app.run(debug=True)
