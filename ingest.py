from pathlib import Path

EMAIL_FOLDER = "emails"


def load_emails():

    emails = []

    for file in Path(
        EMAIL_FOLDER
    ).glob("*"):

        content = file.read_text(
            encoding="utf-8"
        )

        emails.append(content)

    return emails