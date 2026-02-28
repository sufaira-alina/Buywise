from flask import Flask, render_template, request
import re
from collections import Counter

app = Flask(__name__)

# Simple positive & negative word lists
positive_words = ["good", "great", "excellent", "amazing", "nice", "best", "love", "perfect"]
negative_words = ["bad", "worst", "poor", "terrible", "awful", "hate", "waste", "fake"]

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/analyze', methods=['POST'])
def analyze():
    product_name = request.form['product_name']
    price = float(request.form['price'])
    rating = float(request.form['rating'])
    reviews = request.form['reviews'].lower()

    review_list = reviews.split("\n")

    # Count positive and negative words
    pos_count = sum(word in reviews for word in positive_words)
    neg_count = sum(word in reviews for word in negative_words)

    # Detect repeated reviews
    review_counter = Counter(review_list)
    repeated_reviews = sum(count > 1 for count in review_counter.values())

    # Fake probability logic
    fake_score = 0
    if repeated_reviews > 1:
        fake_score += 2
    if rating > 4.5 and len(review_list) < 3:
        fake_score += 2
    if neg_count > pos_count:
        fake_score += 1

    if fake_score >= 3:
        fake_status = "High"
    elif fake_score == 2:
        fake_status = "Medium"
    else:
        fake_status = "Low"

    # Quality score formula
    quality_score = round((rating * 2) + pos_count - neg_count, 2)

    # Value for money logic
    if price > 5000 and rating < 3:
        value_status = "Overpriced"
    elif price < 1000 and rating > 4:
        value_status = "Worth Buying"
    else:
        value_status = "Average"

    return render_template("result.html",
                           product_name=product_name,
                           quality_score=quality_score,
                           fake_status=fake_status,
                           value_status=value_status)

if __name__ == '__main__':
    app.run(debug=True)