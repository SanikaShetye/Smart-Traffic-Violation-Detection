# 🚦 Smart Traffic Violation Detection

An AI-based **Smart Traffic Violation Detection** system designed to detect traffic-related violations from visual input and maintain violation records using automated detection and OCR technologies.

The project combines **Python, YOLOv8, OCR, JavaScript, HTML, CSS, and SQLite** to build an automated traffic-monitoring application.

---

## 📌 Project Overview

Traffic monitoring traditionally requires continuous human observation, which can be time-consuming and difficult to scale.

This project aims to automate parts of the traffic-monitoring process by using computer vision and OCR-based processing to identify traffic violations and extract relevant information.

The system contains separate modules for:

* Traffic violation detection
* Object detection using YOLOv8
* OCR processing
* Database operations
* Web/application functionality
* Frontend interface
* Violation record storage

---

## ✨ Key Features

* 🚗 **Traffic Violation Detection**

  * Detects traffic-related violations using computer vision techniques.

* 🤖 **YOLOv8 Object Detection**

  * Uses the YOLOv8 model for object detection.

* 🔍 **OCR Processing**

  * Uses OCR functionality for extracting text from captured traffic information.

* 🗄️ **Violation Database**

  * Stores violation-related records using SQLite.

* 🌐 **Web Interface**

  * Includes HTML and CSS for the user interface.

* ⚙️ **Python Backend**

  * Core detection and processing functionality is implemented in Python.

* 📊 **Automated Processing**

  * Combines detection, OCR, and database functionality into a single application.

---

## 🛠️ Technologies Used

| Technology | Purpose                            |
| ---------- | ---------------------------------- |
| Python     | Core application and AI processing |
| YOLOv8     | Object detection                   |
| OCR        | Text extraction                    |
| JavaScript | Frontend/application functionality |
| HTML       | Web page structure                 |
| CSS        | Web page styling                   |
| SQLite     | Violation data storage             |

---

## 📂 Project Structure

```text
Smart-Traffic-Violation-Detection/
│
├── app.py
├── app.js
├── db.py
├── detection.py
├── ocr.py
├── index.html
├── style.css
├── requirements.txt
├── violations.db
├── yolov8n.pt
│
├── .gitignore.txt
└── .gitattributes
```

### File Description

| File               | Description                                  |
| ------------------ | -------------------------------------------- |
| `app.py`           | Python application component                 |
| `app.js`           | JavaScript application functionality         |
| `db.py`            | Database-related functionality               |
| `detection.py`     | Traffic/object detection functionality       |
| `ocr.py`           | OCR-related processing                       |
| `index.html`       | Web interface                                |
| `style.css`        | Web interface styling                        |
| `requirements.txt` | Python dependencies                          |
| `violations.db`    | SQLite database containing violation records |
| `yolov8n.pt`       | YOLOv8 model file                            |

---

## 🔄 System Workflow

```text
        Traffic Image / Video
                 │
                 ▼
        ┌─────────────────┐
        │  Object         │
        │  Detection      │
        │  YOLOv8         │
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────┐
        │ Violation       │
        │ Detection       │
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────┐
        │ OCR Processing  │
        │ Text Extraction │
        └────────┬────────┘
                 │
                 ▼
        ┌─────────────────┐
        │ SQLite Database │
        │ violations.db   │
        └────────┬────────┘
                 │
                 ▼
        Violation Records
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/SanikaShetye/Smart-Traffic-Violation-Detection.git
```

### 2. Navigate to the Project

```bash
cd Smart-Traffic-Violation-Detection
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app.py
```

> The exact execution flow may depend on the implementation and configuration inside the application files.

---

## 🧠 AI Components

### YOLOv8

The project includes the `yolov8n.pt` model file, which is used as part of the computer-vision detection pipeline.

### OCR

The `ocr.py` module provides OCR-related functionality for extracting textual information from visual input.

Together, object detection and OCR can support an automated traffic-monitoring workflow.

---

## 🗄️ Database

The project uses **SQLite** for storing violation-related information.

The database file included in the repository is:

```text
violations.db
```

Database-related functionality is handled through:

```text
db.py
```

---

## 🎯 Objectives

The main objectives of this project are:

1. Automate traffic-violation detection.
2. Reduce dependence on continuous manual monitoring.
3. Apply computer vision for traffic analysis.
4. Use OCR for extracting relevant textual information.
5. Store detected violation information in a structured database.
6. Provide a web/application interface for interacting with the system.

---

## 💡 Future Enhancements

Potential improvements include:

* Real-time traffic-camera integration
* Improved violation classification
* Automatic number-plate recognition enhancements
* Email/SMS notification system
* Admin dashboard
* Cloud database integration
* Real-time violation analytics
* Improved model accuracy through custom training
* Deployment as a cloud-based application
* Integration with additional traffic rules and violation types

---

## 👩‍💻 Author

**Sanika Shetye**

GitHub:
https://github.com/SanikaShetye

---

## 📄 License

This project is available for educational and development purposes.
