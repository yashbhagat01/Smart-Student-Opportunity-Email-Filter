# Smart Student Opportunity Email Filter 📧

A Python-based application that automatically checks Gmail emails and identifies useful opportunities for students, including internships, jobs, hackathons, scholarships, workshops and competitions.

## 🚀 Features

- **Gmail Authentication:** Securely connects to Gmail using the Gmail API.
- **Email Fetching:** Automatically fetches recent emails from the inbox.
- **Email Extraction:** Extracts sender name, email address, subject, date and email body.
- **Email Cleaning:** Removes HTML tags and unnecessary formatting from email content.
- **Smart Filtering:** Identifies useful student opportunities using predefined keywords.
- **Spam Detection:** Identifies emails marked as spam.
- **Terminal Output:** Displays useful opportunity details in the terminal.

## 🛠️ Technologies Used

- Python
- Gmail API
- Google Authentication API
- Regular Expressions
- HTML Parser

## 📂 Project Structure

```text
Smart-Student-Opportunity-Email-Filter/
│
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── credentials.json  (not uploaded)
└── token.pickle      (not uploaded)
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/yashbhagat01/Smart-Student-Opportunity-Email-Filter.git
```

### 2. Open the project folder

```bash
cd Smart-Student-Opportunity-Email-Filter
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gmail API

- Create a Google Cloud project.
- Enable the Gmail API.
- Configure OAuth consent and create OAuth client credentials.
- Download the credentials file and save it as `credentials.json` in the project folder.

### 5. Run the application

```bash
python main.py
```

Authenticate with your Google account when prompted.

## 🔍 How It Works

1. Connects to the user's Gmail account.
2. Fetches the latest five emails.
3. Extracts email details and content.
4. Cleans the extracted email text.
5. Searches for predefined opportunity-related keywords.
6. Displays useful student opportunities in the terminal.

## 🔐 Security

Authentication files and sensitive credentials are excluded from GitHub using `.gitignore`.

Never upload your `credentials.json` or `token.pickle` files.

## 📌 Future Improvements

- WhatsApp notifications for useful opportunities.
- Automatic email monitoring.
- Advanced opportunity classification.
- Duplicate email detection.

## 👨‍💻 Author

**Yash Bhagat**

GitHub: https://github.com/yashbhagat01
