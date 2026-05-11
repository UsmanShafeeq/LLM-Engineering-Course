from transformers import pipeline

print("\n🤖 Transformers Pipeline Demo Started\n")

# =========================
# 1️⃣ SENTIMENT ANALYSIS
# =========================

sentiment = pipeline("sentiment-analysis")

text = input("Enter sentence for sentiment analysis: ")

result = sentiment(text)

print("\n📊 Sentiment Result:")
print(result)


# =========================
# 2️⃣ TEXT SUMMARIZATION
# =========================

summarizer = pipeline("summarization")

long_text = input("\nEnter long text to summarize: ")

summary = summarizer(long_text, max_length=50, min_length=20, do_sample=False)

print("\n📝 Summary:")
print(summary[0]["summary_text"])


# =========================
# 3️⃣ QUESTION ANSWERING
# =========================

qa = pipeline("question-answering")

context = input("\nEnter context paragraph: ")
question = input("Enter question: ")

answer = qa(question=question, context=context)

print("\n❓ Answer:")
print(answer["answer"])
