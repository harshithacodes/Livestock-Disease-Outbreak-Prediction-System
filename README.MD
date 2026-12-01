# Livestock Disease Outbreak Prediction System Using Machine Learning

## Project Overview

The **Livestock Disease Outbreak Prediction System** is a machine learning-based project designed to support the early identification and reporting of potential cattle diseases. The system aims to help livestock owners monitor animal health, record disease symptoms, and access prediction and reporting features through a digital platform.

The project combines machine learning, a FastAPI backend, a Flutter frontend, and a database-oriented design to support livestock health monitoring.

## Project Details

- **Project ID:** 12
- **Project Title:** Livestock Disease Outbreak Prediction System Using Machine Learning
- **Institution:** Presidency University
- **School:** School of Computer Science and Engineering
- **Project Course:** Mini Project (CSE7102)
- **Guide:** Dr. Praveena K N

## Team Members

| Sl. No. | Student Name | USN |
|---|---|---|
| 1 | M Harshitha | 20231IST0031 |
| 2 | Maddipatla Lahari | 20231IST0033 |
| 3 | Mahesh M | 20231IST0057 |

## Objectives

1. To develop a digital platform for maintaining livestock information.
2. To record and manage cattle disease symptoms and reports.
3. To use machine learning techniques for cattle disease prediction.
4. To provide a backend API for communication between the application and its services.
5. To support timely livestock health monitoring and disease awareness.

## Technologies Used

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **Backend:** FastAPI
- **Frontend:** Flutter
- **Database:** MySQL / MariaDB (planned integration)
- **API Testing:** Swagger UI
- **Development Environment:** Visual Studio Code

## System Modules

- User Registration and Login
- Livestock Management
- Disease Prediction
- Disease Reporting
- Alert Management

## Project Structure

```text
Livestock-Disease-Outbreak-Prediction-System/
│
├── PPT/
│   └── PRJ12_Final_Presentation.pptx
│
├── Report/
│   └── PRJ12_Project_Report.pdf
│
├── Code/
│   ├── backend/
│   ├── frontend/
│   ├── models/
│   └── README.md
│
├── IEEE_Paper/
│   └── PRJ12_IEEE_Paper.pdf
│
└── README.md
```

## Current Implementation Status

The project is under development.

- FastAPI backend demo endpoints have been implemented.
- Flutter frontend communication with the demo backend has been tested.
- Livestock registration and listing features are available in the demo.
- Disease reporting and alert demo features are available.
- Real machine learning model integration and persistent MySQL database integration are pending.
- SMS gateway integration is planned.

**Note:** The current demo prediction response is a sample response and should not be considered a verified real-time machine learning prediction.

## Running the Backend Demo

1. Install Python 3.
2. Install the required dependencies.
3. Open the project folder in Visual Studio Code.
4. Start the backend demo server.
5. Open Swagger UI to test the API endpoints.

Example:

```bash
python -m pip install fastapi uvicorn
python -m uvicorn backend.demo_main:app --reload --port 8002
```

Swagger UI:

```text
http://127.0.0.1:8002/docs
```

Run the command from the project root directory and ensure the backend module path matches your project files.

## Expected Outcomes

- Easier digital management of livestock details.
- Organized disease symptom and report records.
- A platform for machine learning-based disease prediction.
- Improved access to livestock health information.
- Support for early disease awareness and monitoring.

## Sustainable Development Goals

- **SDG 2 – Zero Hunger:** Supports livestock health and agricultural sustainability.
- **SDG 3 – Good Health and Well-being:** Supports disease monitoring and awareness.

## Project Deliverables

- Project Presentation (PPT)
- Project Report
- Source Code
- Relevant IEEE Research Paper

## Future Enhancements

- Complete integration of the trained machine learning model.
- MySQL database connectivity and persistent storage.
- SMS-based disease alerts.
- Improved prediction evaluation and testing.
- Additional livestock health monitoring features.

## License

This project is developed for academic purposes as part of the Mini Project (CSE7102) at Presidency University.
