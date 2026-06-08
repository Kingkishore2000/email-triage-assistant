import streamlit as st

from ingest import load_emails
from classifier import classify_email
from draft_generator import generate_reply
from reviewer import requires_review

from database import (
    init_db,
    save_email,
    get_emails,
    log_decision
)


init_db()

st.title(
    "📧 Intelligent Email Triage Assistant"
)

if st.button(
    "Process Emails"
):

    emails = load_emails()

    existing = get_emails()

    if len(existing) == 0:

        for email in emails:

            result = classify_email(
                email
            )

            urgency = result[
                "urgency"
            ]

            category = result[
                "category"
            ]

            draft = generate_reply(
                email,
                urgency,
                category
            )

            flag = requires_review(
                urgency,
                category
            )

            save_email(
                email,
                urgency,
                category,
                draft,
                int(flag)
            )

        st.success(
            "Emails processed successfully!"
        )

emails = get_emails()

for row in emails:

    (
        email_id,
        email_text,
        urgency,
        category,
        draft_reply,
        review_flag
    ) = row

    st.divider()

    st.subheader(
        f"Email #{email_id}"
    )

    st.write(
        f"Urgency: {urgency}"
    )

    st.write(
        f"Category: {category}"
    )

    st.write(
        f"Review Required: {'Yes' if review_flag else 'No'}"
    )

    st.text_area(
        "Original Email",
        value=email_text,
        disabled=True,
        key=f"email_{email_id}"
    )

    edited_reply = st.text_area(
        "Draft Reply",
        value=draft_reply,
        key=f"reply_{email_id}"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button(
            "Approve",
            key=f"a_{email_id}"
        ):
            log_decision(
                email_id,
                "Approved",
                edited_reply
            )

            st.success(
                "Approved"
            )

    with col2:
        if st.button(
            "Edit",
            key=f"e_{email_id}"
        ):
            log_decision(
                email_id,
                "Edited",
                edited_reply
            )

            st.success(
                "Edited Saved"
            )

    with col3:
        if st.button(
            "Reject",
            key=f"r_{email_id}"
        ):
            log_decision(
                email_id,
                "Rejected",
                edited_reply
            )

            st.warning(
                "Rejected"
            )