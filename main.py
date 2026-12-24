import os
import pickle
import base64
import re

from email.utils import parseaddr
from html.parser import HTMLParser
from html import unescape

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request


SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
MAX_EMAILS = 5

USEFUL_KEYWORDS = [
    "internship",
    "intern",
    "hiring",
    "job opening",
    "hackathon",
    "competition",
    "scholarship",
    "fellowship",
    "stipend",
    "placement",
    "career opportunity",
    "workshop",
    "bootcamp",
    "certification",
    "student program",
    "training program"
]


# STEP 1: Gmail Authentication

def gmail_authentication():

    creds = None

    if os.path.exists("token.pickle"):
        with open("token.pickle", "rb") as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.pickle", "wb") as token:
            pickle.dump(creds, token)

    service = build("gmail", "v1", credentials=creds)

    print("Gmail authentication successful!")

    return service


# STEP 2: HTML Email Parser

class EmailHTMLParser(HTMLParser):

    def __init__(self):
        super().__init__()
        self.text = []
        self.skip_tags = 0

    def handle_starttag(self, tag, attrs):

        if tag in ["style", "script", "head"]:
            self.skip_tags += 1

        elif tag in ["br", "p", "div", "tr", "li"]:
            if self.skip_tags == 0:
                self.text.append("\n")

    def handle_endtag(self, tag):

        if tag in ["style", "script", "head"] and self.skip_tags:
            self.skip_tags -= 1

        elif tag in ["p", "div", "tr", "li"]:
            if self.skip_tags == 0:
                self.text.append("\n")

    def handle_data(self, data):

        if self.skip_tags == 0:
            self.text.append(data)


# STEP 3: Clean Email Text

def clean_email_text(content):

    content = unescape(content)

    content = re.sub(r"<!--.*?-->", " ", content, flags=re.DOTALL)

    content = re.sub(
        r"At Unstop, we're committed.*",
        " ",
        content,
        flags=re.IGNORECASE | re.DOTALL
    )

    content = re.sub(r"[\u200b-\u200f\u2060\ufeff\u00ad]", "", content)

    if re.search(r"<[a-zA-Z][^>]*>", content):
        parser = EmailHTMLParser()
        parser.feed(content)
        content = "".join(parser.text)

    content = re.sub(r"[ \t]+", " ", content)
    content = re.sub(r"\n\s*\n+", "\n\n", content)

    return content.strip()


# STEP 4: Classify Emails

def classify_email(subject, body, labels):

    if "SPAM" in labels:
        return "spam"

    email_content = (subject + " " + body).lower()

    for keyword in USEFUL_KEYWORDS:
        if keyword in email_content:
            return "useful"

    return "irrelevant"


# STEP 5: Extract Email Body

def extract_email_body(payload):

    plain_text = []
    html_text = []

    def process_parts(part):

        if "parts" in part:
            for sub_part in part["parts"]:
                process_parts(sub_part)

        else:
            mime_type = part.get("mimeType", "")
            data = part.get("body", {}).get("data")

            if not data:
                return

            decoded_data = base64.urlsafe_b64decode(data)
            content = decoded_data.decode("utf-8", errors="replace")

            if mime_type == "text/plain":
                plain_text.append(content)

            elif mime_type == "text/html":
                html_text.append(content)

    process_parts(payload)

    if plain_text:
        return clean_email_text("\n".join(plain_text))

    if html_text:
        return clean_email_text("\n".join(html_text))

    return "No email body found."


# STEP 6: Fetch and Filter Emails

def fetch_emails(service):

    results = service.users().messages().list(
        userId="me",
        maxResults=MAX_EMAILS
    ).execute()

    messages = results.get("messages", [])

    if not messages:
        print("No emails found.")
        return

    print(f"\nFound {len(messages)} emails!\n")

    for message in messages:

        email_data = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()

        headers = email_data["payload"].get("headers", [])

        header_dict = {
            header["name"].lower(): header["value"]
            for header in headers
        }

        sender_name, sender_email = parseaddr(
            header_dict.get("from", "")
        )

        subject = header_dict.get("subject", "No Subject")
        date = header_dict.get("date", "Unknown Date")

        body = extract_email_body(email_data["payload"])
        labels = email_data.get("labelIds", [])

        category = classify_email(subject, body, labels)

        print("Subject:", subject)
        print("Sender:", sender_email)
        print("Email Category:", category)
        print("-" * 60)

        if category != "useful":
            continue

        print("=" * 60)
        print("USEFUL STUDENT OPPORTUNITY")
        print("=" * 60)

        print("Sender Name:", sender_name or "Unknown")
        print("Sender Email:", sender_email)
        print("Heading / Subject:", subject)
        print("Date:", date)

        print("\nEMAIL BODY:\n")
        print(body)
        print("\n")


# STEP 7: Run Application

if __name__ == "__main__":

    gmail_service = gmail_authentication()
    fetch_emails(gmail_service)