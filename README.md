# QueueStorm Warmup Solution

## Overview

QueueStorm is a FastAPI-based ticket triage service developed for the **bKash presents SUST CSE Carnival 2026 - Codex Community Hackathon (Mock Preliminary Round)**.

The system analyzes incoming customer support tickets and automatically determines:

* Case Type
* Severity
* Responsible Department
* Agent Summary
* Human Review Requirement
* Confidence Score

The goal is to help support teams quickly route customer complaints and prioritize urgent cases such as phishing attempts.

---

## Features

* Health Check Endpoint
* Ticket Classification
* Severity Assessment
* Department Routing
* Human Review Detection
* Safe Agent Summary Generation
* REST API using FastAPI

---

## Tech Stack

* Python 3
* FastAPI
* Uvicorn
* Pydantic

---

## Project Structure

```text
.
├── app
│   ├── main.py
│   ├── classifier.py
│   ├── rules.py
│   ├── summarizer.py
│   └── schemas.py
│
├── requirements.txt
├── README.md
```

---

## Design Decisions

This solution uses a rule-based NLP classifier instead of a Large Language Model (LLM).

Reasons:

* Fast response time
* No GPU dependency
* Deterministic outputs
* Easy deployment
* Meets all challenge requirements
* No external API dependency

---

## Classification Logic

The classifier identifies tickets using keyword matching.

Supported categories:

| Case Type                      | Description                                    |
| ------------------------------ | ---------------------------------------------- |
| wrong_transfer                 | Money sent to wrong recipient                  |
| payment_failed                 | Transaction failed but balance may be deducted |
| refund_request                 | Customer requesting refund                     |
| phishing_or_social_engineering | OTP, PIN, password, scam-related issues        |
| other                          | Any uncategorized issue                        |

---

## Severity Rules

| Case Type                      | Severity |
| ------------------------------ | -------- |
| wrong_transfer                 | high     |
| payment_failed                 | high     |
| refund_request                 | low      |
| phishing_or_social_engineering | critical |
| other                          | low      |

---

## Department Mapping

| Case Type                      | Department         |
| ------------------------------ | ------------------ |
| wrong_transfer                 | dispute_resolution |
| payment_failed                 | payments_ops       |
| refund_request                 | customer_support   |
| phishing_or_social_engineering | fraud_risk         |
| other                          | customer_support   |

---

## Human Review Rules

The system automatically sets:

```json
{
  "human_review_required": true
}
```

when:

* Severity is critical
* Case type is phishing_or_social_engineering

This ensures potentially dangerous situations receive immediate attention.

---

## Safety Compliance

The generated agent summary never asks customers for:

* OTP
* PIN
* Password
* Full Card Number

This satisfies the challenge safety requirement.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/fardin-samy/Hello-World
cd Hello-World
```

### Create Virtual Environment

Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running Locally

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Server:

```text
http://localhost:8000
```

Swagger Documentation:

```text
http://localhost:8000/docs
```

---

## API Endpoints

### GET /health

Health Check Endpoint

Response:

```json
{
  "status": "ok"
}
```

---

### POST /sort-ticket

Request:

```json
{
  "ticket_id": "T-001",
  "channel": "app",
  "locale": "en",
  "message": "I sent 5000 taka to a wrong number this morning, please help me get it back"
}
```

Response:

```json
{
  "ticket_id": "T-001",
  "case_type": "wrong_transfer",
  "severity": "high",
  "department": "dispute_resolution",
  "agent_summary": "Customer reports sending money to the wrong recipient.",
  "human_review_required": true,
  "confidence": 0.95
}
```

---

## Sample Test Cases

### Wrong Transfer

Input:

```text
I sent 3000 to a wrong number
```

Expected:

```json
{
  "case_type": "wrong_transfer",
  "severity": "high"
}
```

---

### Payment Failed

Input:

```text
Payment failed but balance deducted
```

Expected:

```json
{
  "case_type": "payment_failed",
  "severity": "high"
}
```

---

### Phishing

Input:

```text
Someone called asking for my OTP
```

Expected:

```json
{
  "case_type": "phishing_or_social_engineering",
  "severity": "critical",
  "human_review_required": true
}
```

---

### Refund Request

Input:

```text
Please refund my last transaction
```

Expected:

```json
{
  "case_type": "refund_request",
  "severity": "low"
}
```

---

### Other

Input:

```text
App crashed when I opened it
```

Expected:

```json
{
  "case_type": "other",
  "severity": "low"
}
```

---

## Deployment Runbook

### Local Deployment

```bash
git clone <repository-url>
cd <repository-name>

python3 -m venv venv

source venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/docs
```

Verify:

1. GET /health returns status ok
2. POST /sort-ticket returns valid classification
3. All sample cases pass

---

## Repository Information

GitHub Repository:

```text
https://github.com/fardin-samy/Hello-World/
```

Live Deployment URL:

```text
NOT_DEPLOYED
```

---

## Author

Developed as a solution for:

**bKash presents SUST CSE Carnival 2026**
**Codex Community Hackathon – Mock Preliminary Round**
