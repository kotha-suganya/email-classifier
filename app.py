import streamlit as st
import pandas as pd
from model import predict_email, get_keywords, detect_priority


st.title("📧 Smart Email Classifier")

# ---- OPTION SELECTOR ----
option = st.radio("Choose Mode", ["Single Email", "Multiple Emails"])

# ==============================
# 📌 SINGLE EMAIL
# ==============================
if option == "Single Email":
    st.header("Single Email Classification")

    email = st.text_area("Enter Email")

    if st.button("Classify Email"):
        if email.strip() == "":
            st.warning("Please enter an email")
        else:
            pred, conf, _ = predict_email(email)
            keywords = get_keywords(email)
            priority = detect_priority(email)

            st.success("Result")
            st.write("Category:", pred)
            st.write("Confidence:", round(conf*100, 2), "%")
            st.write("Reason:", keywords)
            st.write("Priority:", priority)

# ==============================
# 📌 MULTIPLE EMAILS
# ==============================
elif option == "Multiple Emails":
    st.header("Multiple Email Classification")

    st.write("Enter multiple emails (one per line):")

    emails_input = st.text_area("Enter Emails")

    if st.button("Classify Emails"):
        if emails_input.strip() == "":
            st.warning("Please enter emails")
        else:
            emails = emails_input.split("\n")

            results = []

            for email in emails:
                pred, conf, _ = predict_email(email)
                results.append({
                    "Email": email,
                    "Category": pred,
                    "Confidence (%)": round(conf*100, 2)
                })

            df = pd.DataFrame(results)

            st.success("Results")
            st.dataframe(df)