# 🛡️ Void Vault
**Professional-grade Secure Password Manager** Built with Python, FastAPI, and Fernet Encryption.

## 🚀 Overview
This is a minimalist, high-security password management system. It uses **Symmetric Encryption** to store credentials and **SHA-256 Hashing** for master password verification.

## 🛠️ Tech Stack
- **Backend:** FastAPI (Python 3.14+)
- **Security:** Cryptography (Fernet)
- **Environment:** Dotenv (.env security)
- **UI:** Stealth Dark Mode (John Wick inspired)

## 🔒 Security Features
- **Key-based Encryption:** Data is unreadable without the unique `SECRET_KEY`.
- **In-memory Processing:** Session data is handled securely within the app.
- **Environment Isolation:** Sensitive keys are never hardcoded (stored in `.env`).

## 📋 How to run
1. Install dependencies: `pip install -r requirements.txt`
2. Create a `.env` file with your `SECRET_KEY`.
3. Run: `python main.py`
