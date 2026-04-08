import pandas as pd
import random

# Categories with keywords
data = {
    "work": [
        "meeting", "deadline", "project", "client", "report",
        "presentation", "schedule", "task", "review", "discussion"
    ],
    "personal": [
        "dinner", "call", "miss you", "weekend", "movie",
        "family", "friends", "hangout", "chat", "party"
    ],
    "promotions": [
        "discount", "offer", "sale", "buy now", "limited time",
        "deal", "free shipping", "clearance", "coupon", "save"
    ],
    "spam": [
        "win", "lottery", "prize", "click here", "free money",
        "urgent", "reward", "bonus", "cash", "claim"
    ],
    "social": [
        "linkedin", "instagram", "facebook", "twitter",
        "follower", "message", "notification", "like", "comment", "tagged"
    ]
}

emails = []

# Generate 1000 emails
for label, keywords in data.items():
    for _ in range(200):   # 200 per category = 1000 total
        sentence = " ".join(random.sample(keywords, 3))
        emails.append((sentence, label))

# Save dataset
df = pd.DataFrame(emails, columns=["text", "label"])
df.to_csv("emails.csv", index=False)

print("Dataset generated with", len(df), "rows")