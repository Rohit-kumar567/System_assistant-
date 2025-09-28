# IRIS – Intelligent Personal Assistant

IRIS (**Intelligent Responsive Interactive System**) is a Python-based desktop voice assistant with a **PyQt5 graphical interface**.
It can perform tasks like opening applications, searching the web, sending WhatsApp messages, playing music, telling jokes, fetching news, and more — all controlled by voice commands.

---

## 🚀 Features

* 🎙️ **Voice Interaction** – Uses `speech_recognition` & `pyttsx3` for speech-to-text and text-to-speech.
* 🖥️ **GUI Interface** – Built with **PyQt5** (custom UI in `IrisUI.py`).
* 🌐 **Internet Tasks**

  * Wikipedia search
  * Google search
  * Open websites (Facebook, WhatsApp, Twitter, GIET ERP, etc.)
  * Fetch IP address & current location
  * Read news headlines
* 📂 **System Utilities**

  * Open/close apps (Notepad, VLC, Dev-C++, CMD)
  * Take screenshots
  * Hide/unhide files & folders
  * System control (shutdown, restart, sleep)
  * Switch between windows
* 📧 **Communication**

  * Send emails (via SMTP)
  * Send WhatsApp messages (via `pywhatkit`)
* 🎵 **Entertainment**

  * Play music from local directory
  * Play YouTube videos
  * Tell jokes
* 📖 **Productivity**

  * Set alarms
  * Perform simple voice-driven calculations
  * Read PDF files aloud

---

## 🛠️ Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/iris.git
   cd iris
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

   **Dependencies include:**

   * `pyttsx3`
   * `speechrecognition`
   * `opencv-python`
   * `wikipedia`
   * `pywhatkit`
   * `smtplib` (built-in)
   * `pyautogui`
   * `requests`
   * `geocoder`
   * `PyPDF2`
   * `pyjokes`
   * `PyQt5`

3. (Optional) Update **email credentials**, **WhatsApp number**, and **file paths** inside `IRIS.py` for personalization.

---

## ▶️ Usage

Run the assistant with:

```bash
python IRIS.py
```

* Click **Run** in the GUI to start IRIS.
* Speak your command (e.g., *"open notepad"*, *"tell me a joke"*, *"where am I"*, *"play song on YouTube"*).
* To exit, say *"no thanks"* or press **Exit** in the GUI.

---

## 📂 Project Structure

```
├── IRIS.py           # Main voice assistant logic
├── IrisUI.py         # PyQt5 UI layout (generated from .ui file)
├── PyWhatKit_DB.txt  # WhatsApp message log
└── README.md         # Project documentation
```

## ⚠️ Notes

* Some features (e.g., email, WhatsApp, news API) require **API keys / credentials / setup**.
* Paths to **music, GIFs, and UI resources** are currently hardcoded (`C:\Users\lovel\Downloads\...`). Update them to your system.
* Works best on **Windows** (due to system path & voice engine configuration).


