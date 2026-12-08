# 🔥 Forest Fire Detection Using Deep Learning

## 📌 Project Overview

Forest Fire Detection is a deep learning-based image classification project developed to identify the presence of fire in forest images.

This project uses a Convolutional Neural Network (CNN) to classify uploaded forest images into two categories: Fire and Non-Fire.

A user-friendly web application is developed using Streamlit, allowing users to upload images and receive instant predictions with confidence scores.

The main aim of this project is to demonstrate how Artificial Intelligence and Deep Learning can be applied to environmental monitoring and forest fire detection.

## 🎯 Project Objectives

- Develop a deep learning model for forest fire image classification.
- Identify fire and non-fire conditions from forest images.
- Analyze images using a CNN model.
- Display prediction results with confidence scores.
- Build an interactive web application using Streamlit.
- Explore AI applications for environmental protection.

## 🛠️ Technologies & Tools Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| TensorFlow & Keras | Deep Learning |
| CNN | Image Classification |
| NumPy | Numerical Operations |
| Pandas | Data Handling |
| Matplotlib | Data Visualization |
| Seaborn | Confusion Matrix Visualization |
| Scikit-learn | Model Evaluation |
| Streamlit | Web Application |
| Jupyter Notebook | Model Development |

## 📂 Project Structure

```text
Forest-Fire-Detection/
│
├── artifacts/
│   ├── best_forest_fire_model.keras
│   ├── forest_fire_detection.keras
│   └── forest_fire_model.keras
│
├── fire_dataset/
│   ├── yes/
│   └── no/
│
├── test_images/
│
├── screenshots/
│
├── forest_fire_detection.ipynb
├── app.py
├── requirements.txt
└── README.md
```

## 📊 Dataset Description

The dataset contains forest images divided into two categories:

- **Fire (Yes):** Images containing forest fire.
- **Non-Fire (No):** Images without forest fire.

### Dataset Distribution

| Category | Number of Images |
|---|---:|
| Fire (Yes) | 755 |
| Non-Fire (No) | 244 |
| Total | 999 |

The images are resized to 224 × 224 pixels and normalized before being provided to the CNN model.

## 🧠 Model Architecture

A Convolutional Neural Network (CNN) is used to perform binary image classification.

The model processes RGB images of size 224 × 224 and generates a probability score using a sigmoid output layer.

### Classification Categories

- **Fire Detected:** The model predicts the presence of fire.
- **No Fire Detected:** The model predicts the absence of fire.

A prediction threshold of 0.5 is used for binary classification.

## 📈 Model Evaluation

The trained model was evaluated using standard classification metrics.

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 97% |
| Precision | 98.01% |
| Recall | 98.01% |
| F1-Score | 98.01% |

The model evaluation also includes a confusion matrix and classification report.

These results are based on the notebook's evaluation dataset.

## 💻 Web Application Features

The project includes an interactive Streamlit web application with the following features:

- Upload forest images in JPG, JPEG, PNG and WEBP formats.
- Display the uploaded image.
- Predict Fire or Non-Fire conditions.
- Display prediction confidence.
- Show Fire Probability and Non-Fire Probability.
- Simple and user-friendly interface.

## 📸 Project Screenshots

Add your actual application and model screenshots below.

### 1. Application Interface

<!-- Add your application screenshot here -->

### 2. Fire Detected Prediction

<!-- Add your fire prediction screenshot here -->

### 3. No Fire Detected Prediction

<!-- Add your non-fire prediction screenshot here -->

### 4. Model Evaluation – Confusion Matrix

<!-- Add your confusion matrix screenshot here -->

### 5. Model Performance

<!-- Add your accuracy and evaluation metrics screenshot here -->

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/GAnurupa/Forest-Fire-Detection.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Forest-Fire-Detection
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
python -m streamlit run app.py
```

### Step 5: Open the Application

Open your browser and visit:

```text
http://localhost:8501
```

Upload a forest image and click the **Detect Forest Fire** button to view the prediction.

## 🔮 Future Enhancements

- Real-time forest fire detection using video streams.
- Integration with drone-based monitoring systems.
- Early warning and notification mechanisms.
- Cloud-based application deployment.
- Training with larger and more diverse datasets.
- Improved detection performance under different environmental conditions.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Deep Learning and CNN architecture.
- Image preprocessing and classification.
- Model training and evaluation.
- Performance analysis using classification metrics.
- Saving and loading trained models.
- Building interactive applications using Streamlit.
- Integrating a trained machine learning model into a web application.

## 👩‍💻 Author

**Gurijala Anurupa**

B.Tech – Artificial Intelligence and Data Science

GitHub: [GAnurupa](https://github.com/GAnurupa)

## 📝 Conclusion

This project demonstrates the practical application of Deep Learning and Artificial Intelligence in forest fire image classification.

By combining CNN-based image classification with a Streamlit web interface, the system provides an interactive way to identify potential fire presence in uploaded forest images.

This project helped me gain hands-on experience in developing, evaluating, and deploying a deep learning-based application.

**Note:** This is an image-based experimental detection system and should not be considered a replacement for professional fire monitoring or emergency alert systems.

---

⭐ If you find this project interesting, feel free to explore the repository!