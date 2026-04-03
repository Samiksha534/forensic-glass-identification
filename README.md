# 🧪 Forensic Glass Identification System

End-to-End Machine Learning Project — Classifies glass types from chemical composition and provides visual analytics using a Flask-based interactive dashboard.

Built with **Python · Scikit-learn · Flask · Matplotlib · Seaborn**

---

# 📌 Project Purpose

Glass identification plays a critical role in **forensic investigations and industrial analysis**. Manual classification is complex and time-consuming.

This project:

* 🔍 Predicts **glass type (multi-class classification)** using chemical properties
* 🧠 Uses a trained Machine Learning model for accurate classification
* 📊 Provides **visual analytics** (bar graph + heatmap)
* 🎨 Delivers results through a **clean web-based UI**

---

# 🚀 Key Features

* 🧠 Multi-class classification model
* 📊 Composition visualization (bar graph)
* 🔥 Correlation heatmap for feature analysis
* 🎯 Displays **Glass Type Number + Name**
* ⚡ Real-time prediction via Flask app
* 🎨 Modern, responsive UI dashboard

---

# 📁 Project Structure

```bash
Glass_Project/
│
├── app.py                               # Flask application (main entry point)
├── glass_model.pkl                      # Trained ML model
├── glass_classification.ipynb           # Model training notebook
├── glass.csv                            # Dataset used for training & analytics
├── requirements.txt                     # Dependencies
├── README.md
│
├── docs/
│   └── Forensic_Glass_Identification_Presentation.pptx
│
├── templates/
│   └── index.html                       # Frontend UI
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/Samiksha534/forensic-glass-identification.git
cd forensic-glass-identification
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ 3️⃣ Run the Application

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:5000/
```

---

# 📊 Dataset Description

| Feature | Description                  |
| ------- | ---------------------------- |
| RI      | Refractive Index             |
| Na      | Sodium                       |
| Mg      | Magnesium                    |
| Al      | Aluminum                     |
| Si      | Silicon                      |
| K       | Potassium                    |
| Ca      | Calcium                      |
| Ba      | Barium                       |
| Fe      | Iron                         |
| Type    | Glass Type (Target Variable) |

👉 Dataset used: **Glass Identification Dataset**

---

# 🤖 Machine Learning Model

* Type: **Multi-Class Classification**
* Algorithm: **Random Forest Classifier**
* Input: Chemical composition features
* Output: Glass Type (1, 2, 3, 5, 6, 7)

### ✔ Why Random Forest?

* Handles non-linear relationships
* Robust to noise
* High accuracy for classification problems

---

# 📈 Model Workflow

```bash
Data Collection → Data Cleaning → EDA → Model Training → Evaluation → Model Saving → Flask Deployment
```

---

# 📊 Output & Analytics

After input, the system provides:

### 🔹 Prediction

* Glass Type Number
* Glass Type Name

### 🔹 Visualizations

* 📊 Bar Graph (Chemical Composition)
* 🔥 Heatmap (Feature Correlation)

---

# 📸 Application Preview

(Add your UI screenshot here)

---

# 🧪 Example Prediction Flow

1. Enter chemical values
2. Click **Identify Glass**
3. System predicts glass type
4. Displays analytics instantly

---

# 🎯 Viva Talking Points

* ✔ This is a **supervised machine learning classification problem**
* ✔ Multi-class classification with 6 categories
* ✔ Features are chemical properties of glass
* ✔ Model trained using Scikit-learn
* ✔ Deployed using Flask for real-time prediction
* ✔ Visualization improves interpretability

---

# 🚀 Future Improvements

* Improve model accuracy with advanced algorithms
* Add more datasets for better generalization
* Deploy application on cloud
* Enhance UI with animations and interactivity

---

# 👩‍💻 Author

**Samiksha Sawant**

---

# 📌 Note

This project is developed as part of an academic/internship submission and demonstrates an end-to-end machine learning workflow from training to deployment.
