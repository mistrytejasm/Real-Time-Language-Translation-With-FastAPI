# 🌍 AI Translation Service

A **modern, real-time translation web application** powered by **FastAPI** and **Groq AI**, featuring a **beautiful glassmorphism UI** and seamless user experience.

![Status](https://img.shields.io/badge/Status-Live-brightgreen)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Groq](https://img.shields.io/badge/AI-Groq-purple)

---

## 🚀 Live Demo

🔗 **[View the Live Application](https://real-time-language-translation-with.onrender.com/)**

---

## ✨ Features

- **🤖 AI-Powered Translations** – Accurate, fast translations using Groq AI  
- **🎨 Modern UI/UX** – Sleek split-screen interface with glassmorphism effects  
- **⚡ Real-Time Processing** – Background translation tasks with live progress  
- **🔍 Search by Task ID** – Quickly retrieve previous translations  
- **📱 Fully Responsive** – Works on desktop, tablet, and mobile  
- **🌐 Multi-Language Support** – Translate into multiple languages simultaneously  
- **💾 In-Memory Storage** – Fast, lightweight translation history  
- **🎯 RESTful API** – Clean, well-documented endpoints for easy integration

---

## 🛠️ Technology Stack

### **Backend**
- [FastAPI](https://fastapi.tiangolo.com/) – Modern Python web framework  
- [Groq API](https://groq.com/) – Advanced AI translation models  
- [Uvicorn](https://www.uvicorn.org/) – ASGI server for production  
- [Pydantic](https://docs.pydantic.dev/) – Data validation and serialization  
- Python 3.8+

### **Frontend**
- HTML5, CSS3, and JavaScript (ES6+)  
- [Bootstrap 5](https://getbootstrap.com/) – Responsive UI framework  
- [Font Awesome](https://fontawesome.com/) – Icons  
- [Google Fonts – Inter](https://fonts.google.com/specimen/Inter)

### **Deployment**
- [Render](https://render.com/) – Cloud hosting platform  
- [GitHub](https://github.com/) – Version control and CI/CD

---

## 🏃‍♂️ Quick Start

### **Prerequisites**
- Python 3.8+  
- Groq API Key ([Get one here](https://console.groq.com))  
- Git installed

### **Local Development**

1. **Clone the repository**
   ```bash
   git clone https://github.com/mistrytejasm/Real-Time-Language-Translation-With-FastAPI.git
   cd Real-Time-Language-Translation-With-FastAPI
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Activate
   source .venv/bin/activate  # Mac/Linux
   .venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Create a `.env` file in the project root:
     ```ini
     GROQ_API_KEY="your_groq_api_key_here"
     ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Open your browser**
   ```
   http://localhost:8000
   ```

---

## 📁 Project Structure

```
ai-translation-service/
├── app/
│   ├── __init__.py
│   ├── main.py        # FastAPI application
│   ├── schemas.py     # Pydantic models
│   ├── storage.py     # In-memory task storage
│   ├── utils.py       # Groq API integration
│   └── templates/
│       └── index.html # Frontend UI
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variables template
├── render.yaml        # Render deployment configuration
└── README.md          # Project documentation
```

---

## 🎯 API Endpoints

| Method | Endpoint                  | Description                          |
|--------|---------------------------|--------------------------------------|
| `GET`  | `/`                       | Serve the main web interface         |
| `POST` | `/translate`              | Create a new translation task        |
| `GET`  | `/translate/{task_id}`    | Get translation status and results   |
| `GET`  | `/health`                 | Health check endpoint                |
| `GET`  | `/debug/tasks`            | Debug: View all translation tasks    |

---

## 📝 Changelog

### **v1.0.0 (2025-01-XX)**
- Initial release  
- 🎨 Modern glassmorphism UI  
- 🤖 Groq AI integration for translations  
- ⚡ Real-time translation with task tracking  
- 🔍 Search by task ID  
- 📱 Fully responsive design  
- 🚀 Production deployment on Render

---

## 📄 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Tejash Mistry**  
- 🔗 [LinkedIn](https://www.linkedin.com/in/tejash-mistry-7789b9184/)  
- 📧 Email: **mistrytejasm@gmail.com**

---

## 🙏 Acknowledgments

- [Groq](https://groq.com) – Powerful AI translation models  
- [FastAPI](https://fastapi.tiangolo.com) – Modern Python web framework  
- [Render](https://render.com) – Simple cloud deployment  
- Open Source Community – Inspiration and resources

---

## ⭐ Support

If you like this project, **please give it a ⭐ on GitHub** to support development!  
