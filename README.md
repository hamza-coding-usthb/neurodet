# NeuroDet: Alzheimer & Parkinson Detection System

## Overview

NeuroDet is a sophisticated desktop application designed to aid in the detection of Alzheimer's and Parkinson's diseases using medical imaging data. The application provides a user-friendly interface for managing patient data, radiologist information, running AI-powered diagnostics, visualizing medical images, and generating reports.

## Team

This project was a collaborative effort by:

*   Hamza Taourirt
*   SAADA Samir 

## Key Features

*   **User Authentication:** Secure login system with role-based access control (admin and radiologist) [login.jpg].
*   **Radiologist Management:** Admins can add, edit, and manage radiologist information, including name, email, address, specialty, phone number, and department [doctorSpace.jpg].
*   **Patient Management:** Efficiently manage patient data, including personal information, medical history, and pathology details [PatientManagement.jpg].
*   **AI-Powered Diagnostics:** Utilizes pre-trained machine learning models to predict Alzheimer's and Parkinson's diseases from medical images [PredictionSpace.jpg].
*   **Medical Image Visualization:** Integrated viewer for MRI and nuclear images, allowing detailed examination of relevant scans [MRI\_Visualizer\_Spect.jpg].
*   **Reporting:** Generates comprehensive medical reports based on AI analysis, including patient information, diagnosis, and probabilities.
*   **Data Export:** Allows exporting patient and radiologist data to Excel and PDF formats.
*   **Dashboard:** Provides a visual overview of key statistics related to the application's data [StatisticsOfdatabase.jpg].
*   **Patient History:** Access to the history of patient diagnostic data and medical reports [patientHistory.jpg].
*   **Terminology Help:** Glossary to help users understand medical terms.

## User Interface

The application features a modern and intuitive user interface, designed for ease of use and efficient workflow. Key components include:

*   **Login Page:** Secure authentication for different user roles [login.jpg].
*   **Radiologist Management:** Interface for adding, editing, and managing radiologist information [doctorSpace.jpg].
*   **Patient Management:** Tools for managing patient data and medical history [PatientManagement.jpg].
*   **AI Pathology Prediction:** Section for selecting patients, uploading medical images, and running AI diagnostics [PredictionSpace.jpg].
*   **Medical Report:** Display and save generated medical reports.
*   **Image Viewer:** Tool for visualizing and inspecting medical images (MRI, DaT-SPECT) [MRI\_Visualizer\_Spect.jpg].
*   **Dashboard:** Overview of key statistics related to the application's data [StatisticsOfdatabase.jpg].
*   **Patient History:** Review of past diagnostic data and reports [patientHistory.jpg].

## Dependencies

*   PySide6
*   TensorFlow
*   OpenCV
*   scikit-image
*   pandas
*   fpdf2
*   Other dependencies listed in `requirements.txt`

## Setup

1.  **Create a virtual environment:**

    ```bash
    python3 -m venv myenv-mridet
    source myenv-mridet/bin/activate
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application:**

    ```bash
    python main.py
    ```

## Docker

A `dockerfile` is included to containerize the application.

1.  **Build the Docker image:**

    ```bash
    docker build -t neurodet-app .
    ```

2.  **Run the Docker container:**

    ```bash
    docker run -it neurodet-app
    ```

## Models

**Note:** The machine learning models are not included in this repository due to their size. They should be placed in the root directory.

*   `trained_model3000classes_adni_cnnoff098.keras`: Alzheimer's detection model.
*   `cnn3d_model.keras`: Parkinson's detection model.
