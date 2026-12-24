# CodeAlpha URL Shortener

A simple and user-friendly URL Shortener web application developed using **Python, Flask, SQLite, HTML, and CSS**.

This project converts long URLs into shorter links that redirect users to their original destinations.

## Features

- Shorten long URLs into unique short links.
- Redirect users to the original URL.
- Validate URLs before shortening.
- Store URLs permanently using an SQLite database.
- Display URL shortening history.
- Copy shortened URLs with one click.
- Simple and attractive user interface.

## Technologies Used

- **Python** – Backend programming
- **Flask** – Web framework
- **SQLite** – Database management
- **HTML** – Webpage structure
- **CSS** – Website styling
- **JavaScript** – Copy URL functionality
- **VS Code** – Development environment

## Project Structure

```text
CodeAlpha_URL_Shortener/
│
├── templates/
│   └── index.html
│
├── venv/
├── app.py
├── urls.db
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### 2. Open the Project Folder

```bash
cd CodeAlpha_URL_Shortener
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Flask

```bash
pip install flask
```

## How to Run the Project

Run the following command:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How It Works

1. Enter a long URL in the input field.
2. Click the **Shorten URL** button.
3. The application generates a unique short code.
4. The original URL and short code are saved in SQLite.
5. Click the generated link to visit the original website.
6. Use the Copy URL button to copy the shortened link.
7. View previously shortened links in URL History.

## Learning Outcomes

Through this project, I learned:

- Building web applications using Flask.
- Handling HTTP requests and responses.
- Connecting Python applications with SQLite.
- Performing database operations.
- Creating dynamic HTML pages using Flask templates.
- Implementing URL validation and redirection.
- Using JavaScript for clipboard functionality.

## Internship Project

**Internship Organization:** CodeAlpha  
**Project:** Simple URL Shortener  
**Domain:** Python Development / Backend Development

---

Developed as part of the CodeAlpha Internship Program.