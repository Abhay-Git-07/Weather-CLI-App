# 🌦️ Weather CLI App

A Python command-line application that fetches real-time weather information for any city using the OpenWeather API.

This project focuses on working with APIs, handling JSON responses, managing secret keys securely, and creating a clean CLI experience.

---

## ✨ Features

- 🌍 Search weather by city name
- 🌡️ Display current temperature
- 🤔 Shows feels-like temperature
- ☁️ Weather condition and description
- 💧 Humidity details
- 🌬️ Wind speed information
- 🔁 Search multiple cities in one session
- 🔐 Secure API key storage using environment variables
- ⚠️ Handles API/request errors

---

## 🛠️ Technologies Used

- Python
- OpenWeather API
- Requests library
- python-dotenv

---

## 📚 Concepts Practiced

- Working with third-party APIs
- HTTP GET requests
- Query parameters
- JSON parsing
- Nested JSON handling
- Environment variables (`.env`)
- Exception handling
- Functions
- Project structuring

---

## 📂 Project Structure

```text
Weather-App/
│
├── main.py
├── .env.example
├── .gitignore
└── README.md
```

---

## 🔑 Environment Variables

Create a `.env` file in the project folder.

Add your OpenWeather API key:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

---

## ▶️ How to Run

1. Clone the repository

```bash
git clone https://github.com/Abhay-Git-07/Weather-CLI-App.git
```

2. Install required packages

```bash
pip install requests python-dotenv
```

3. Add your API key in `.env`

4. Run:

```bash
python main.py
```

---

## 📌 Example Output

```text
======================================================================
Weather Condition ☁️

Location : Delhi,IN
Condition : Rain (moderate rain)
Temperature : 29°C
Feels Like : 31°C
Humidity : 70%
Wind Speed : 3.5 m/s
======================================================================
```

---

## 🚀 Future Improvements

- Add weather forecast support
- Save search history
- Add GUI version
- Add unit selection (Celsius/Fahrenheit)
- Improve error messages

---

## 📖 Project Status

✅ Completed - Version 1

---

## 👨‍💻 Author

**Abhay Chauhan**

This project is part of my Python learning journey as I work toward becoming an AI/ML Engineer. 🚀

---

## 🤝 Feedback

I'm still learning, so any suggestions or feedback are always welcome. If you have ideas to improve this project, feel free to open an issue or submit a pull request.

---

⭐ If you found this project helpful, consider giving it a star!
