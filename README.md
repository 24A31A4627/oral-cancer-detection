  Oral Cancer Detection

An Image-Based Oral Cancer Detection Project Using Machine Learning and Deep Learning.
Live Link : https://oral-cancer-detection-a4xs.onrender.com
## About the Project

OraScan is a machine learning-based web application developed as a B.Tech academic project. It explores the use of deep learning techniques to analyze oral cavity images and generate prediction scores related to oral cancer.

The application provides a simple interface where users can create an account, log in, upload oral images, and view the model-generated output.

The project integrates Python, TensorFlow Lite, Streamlit, SQLite, and image-processing libraries.

**Note:** This application is an experimental academic prototype. It is not a clinically validated diagnostic tool and cannot replace professional medical examination.

## Objectives

- Explore image-based oral cancer classification using deep learning.
- Process and analyze uploaded oral cavity images.
- Develop a user-friendly web application using Streamlit.
- Integrate a trained machine learning model into a web application.
- Provide an interface for user registration, login, and image prediction.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| TensorFlow | Deep learning framework |
| TensorFlow Lite | Model inference |
| Streamlit | Web application interface |
| NumPy | Numerical computations and image arrays |
| Pillow (PIL) | Image loading and processing |
| SQLite | User account database |
| Jupyter Notebook | Model development and experimentation |
| Git and GitHub | Version control and source code management |
| Render | Cloud deployment |

## System Architecture

The application consists of three main components:

1. **Presentation Layer:** Streamlit provides the interface for user registration, login, and image upload.
2. **Application Layer:** Python handles authentication, image preprocessing, and prediction requests.
3. **Model and Database Layer:** TensorFlow Lite performs model inference, while SQLite manages user account information.

### Architecture Diagram

```text
             USER
               |
               v
       STREAMLIT WEB APP
               |
        +------+------+
        |             |
        v             v
    SIGNUP/LOGIN   IMAGE UPLOAD
        |             |
        v             v
      SQLITE     IMAGE PREPROCESSING
                      |
                      v
                RESIZE 224x224
                      |
                      v
                 NORMALIZATION
                      |
                      v
              TENSORFLOW LITE MODEL
                      |
                      v
               PREDICTION SCORE
                      |
                      v
                RESULT DISPLAY
```

## Project Workflow

1. User opens the OraScan web application.
2. User creates an account or logs in.
3. Authenticated user navigates to the prediction page.
4. User uploads an oral cavity image.
5. The application loads and preprocesses the image.
6. The image is resized to 224 × 224 pixels.
7. Pixel values are normalized by dividing by 255.
8. The processed image is passed to the TensorFlow Lite model.
9. The model generates a numerical prediction score.
10. The application displays the model output.

The model's output-to-class mapping must be verified against the training configuration before interpreting it as a Cancer or Normal classification.

## Project Files

| File | Description |
|---|---|
| `app.py` | Main Streamlit application |
| `oral_cancer_model.tflite` | Converted TensorFlow Lite model |
| `oral-cancer-classification-model.ipynb` | Model development and experimentation notebook |
| `requirements.txt` | Python dependencies |
| `req.txt` | Previous dependency file |
| `.gitignore` | Files excluded from Git |
| `.python-version` | Python version configuration |
| `users.db` | Local SQLite user database |

## Installation and Setup

### Prerequisites

- Python 3.11
- pip
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/24A31A4627/oral-cancer-detection.git
```

### 2. Navigate to the Project Directory

```bash
cd oral-cancer-detection
```

### 3. Create a Virtual Environment

```bash
python -m venv tf_env
```

### 4. Activate the Environment

For Windows:

```bash
tf_env\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

### 7. Open in Browser

```text
http://localhost:8501
```

## Model Information

The application currently uses a TensorFlow Lite model.

- Model file: `oral_cancer_model.tflite`
- Input shape: `(1, 224, 224, 3)`
- Output shape: `(1, 1)`
- Input image dimensions: `224 × 224`
- Image normalization: Pixel values divided by `255.0`

The original Keras model was converted into TensorFlow Lite format for application inference.

Detailed information about the CNN architecture, dataset, training configuration, and evaluation metrics should be added after verification of the original training notebook.

## Deployment

The application can be deployed using Render.

**Build Command:**

```bash
pip install -r requirements.txt
```

**Start Command:**

```bash
python -m streamlit run app.py --server.address 0.0.0.0 --server.port $PORT
```

Connect the GitHub repository to Render and configure the commands above to deploy the application.

## Future Enhancements

- Improve model performance through additional training and validation.
- Evaluate the model using accuracy, precision, recall, F1-score, and confusion matrix.
- Implement secure password hashing.
- Improve database persistence and user management.
- Enhance the user interface and prediction reports.
- Perform independent clinical validation before considering real-world medical use.

## Limitations

- Model predictions depend on the quality and diversity of training data.
- The model's clinical reliability has not been established.
- The prediction output must not be considered a medical diagnosis.
- The current SQLite implementation requires additional work for secure and persistent cloud deployment.

## Disclaimer

OraScan is developed strictly for educational and research purposes. It is an experimental image-analysis application and is not intended to diagnose, treat, or prevent oral cancer. Always consult a qualified healthcare professional for medical evaluation.

## Author

Developed as a B.Tech academic project.

**Project Name:** OraScan – Oral Cancer Detection

**Domain:** Machine Learning and Deep Learning

**Application Type:** Web-Based Image Analysis Application
