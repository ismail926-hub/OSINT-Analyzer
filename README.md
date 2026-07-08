# 🔎 OSINT Analyzer

## 📖 Overview

**OSINT Analyzer** is a web-based Open Source Intelligence (OSINT) application developed with **Python** and **Flask**. It collects publicly available information from multiple search engines, classifies the results, and visualizes the relationships between them through an interactive network graph.

The project provides a modern, responsive interface built with **Bootstrap** and an interactive visualization powered by **Vis Network**, making it easier to explore search results.

---

# ✨ Features

- 🔍 Search for people, organizations, or companies.
- 🌐 Collect publicly available information from multiple search engines.
- 📄 Search across multiple result pages.
- 🏷️ Automatically classify search results.
- 📊 Interactive relationship graph visualization.
- 🎨 Modern and responsive user interface.
- ⚡ REST API built with Flask.
- 🔄 Automatic fallback between search providers.

---

# 🛠 Technologies Used

## Backend

- Python 3
- Flask
- urllib
- Regular Expressions (Regex)
- HTML Parsing

## Frontend

- HTML5
- CSS3
- JavaScript (ES6)
- Bootstrap 5
- Font Awesome
- Vis Network

---

# 📂 Project Structure

```
OSINT-Analyzer/
│
├── app.py
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   ├── js/
│   └── images/
├── README.md
└── requirements.txt
```

---

# 🚀 Installation

## 1. Clone the repository

```bash
git clone https://github.com/ismail926-hub/OSINT-Analyzer.git
```

## 2. Navigate to the project

```bash
cd OSINT-Analyzer
```

## 3. Install dependencies

```bash
pip install flask
```

or

```bash
pip install -r requirements.txt
```

## 4. Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

# 🔍 How It Works

1. Enter a person's name or company name.
2. Select the search depth (number of pages).
3. The Flask backend sends requests to supported search engines.
4. HTML responses are parsed to extract search results.
5. Results are automatically classified by category.
6. The backend returns the processed data as JSON.
7. The frontend displays both result cards and an interactive network graph.

---

# 📊 Result Categories

The application automatically classifies results into categories such as:

- Facebook
- YouTube
- Telegram
- LinkedIn
- GitHub
- Reddit
- TikTok
- Instagram
- X (Twitter)
- Official Websites
- News Websites
- Email References
- Phone Number References
- General Websites

---

# 🌐 Supported Search Engines

The application attempts to retrieve results from:

- DuckDuckGo
- Bing
- Startpage

If one provider fails, the application automatically tries the next available search engine.

---

# 📈 Interactive Graph

The visualization is built using **Vis Network**.

The graph includes:

- A central node representing the search query.
- Category nodes representing different result types.
- Individual result nodes connected to their categories.
- Interactive zooming, dragging, and hover tooltips.

---

# 💡 Use Cases

- Open Source Intelligence (OSINT)
- Cybersecurity Research
- Digital Investigations
- Company Research
- Brand Monitoring
- Academic Research
- Information Discovery

---

# ⚠️ Limitations

- Only publicly available information is collected.
- Search engine HTML structures may change over time.
- Parsing methods may require updates if providers modify their pages.
- This project is intended for educational and research purposes.

---

# 🔮 Future Improvements

- Support for additional search engines.
- Better result classification using AI.
- Email and phone extraction improvements.
- Export results to PDF and CSV.
- User authentication system.
- Database integration.
- Advanced relationship analysis.
- Dark/Light theme support.

---

# 📜 Disclaimer

This project is intended **for educational and research purposes only**.

Users are responsible for ensuring that any use of this software complies with applicable laws, regulations, and ethical guidelines. The application only processes publicly available information and does not bypass authentication or access restricted data.

---

# 👨‍💻 Author

Developed with ❤️ using Python, Flask, Bootstrap, and Vis Network.

