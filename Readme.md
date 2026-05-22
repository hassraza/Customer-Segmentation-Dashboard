\# Customer Segmentation Dashboard



!\[Python Version](https://img.shields.io/badge/Python-3.9%2B-blue)

!\[License](https://img.shields.io/badge/License-MIT-green)



\## Project Description

This project implements a customer segmentation solution using K-Means clustering on e-commerce purchase data. The segmentation is based on Recency, Frequency, and Monetary (RFM) analysis. The results are visualized through a web dashboard that can run locally with Streamlit and on Vercel through the FastAPI entrypoint in `app.py`.



\## Features

\-   \*\*RFM Analysis\*\*: Utilizes Recency, Frequency, and Monetary values to understand customer behavior.

\-   \*\*K-Means Clustering\*\*: Groups customers into distinct segments based on their RFM scores.

\-   \*\*Interactive Dashboard\*\*: A web dashboard provides a user-friendly interface to visualize:

&#x20;   -   Key Performance Indicators (KPIs) for overall customer base.

&#x20;   -   Distribution of customers across different segments (pie chart).

&#x20;   -   Comparison of RFM features across segments (bar charts).

\-   \*\*Deployment Ready\*\*: Designed for easy setup and deployment.



\## Technologies Used

\-   \*\*Python\*\*: Programming language.

\-   \*\*pandas\*\*: Data manipulation and analysis.

\-   \*\*scikit-learn\*\*: For K-Means clustering and feature scaling (`StandardScaler`).

\-   \*\*Streamlit\*\*: For local Streamlit usage.

\-   \*\*FastAPI\*\*: For the Vercel-compatible deployment entrypoint.

\-   \*\*Plotly\*\*: For interactive data visualizations within the dashboard.

\-   \*\*joblib\*\*: For saving and loading the trained K-Means model.

\-   \*\*matplotlib\*\* and \*\*seaborn\*\*: For initial data exploration and visualization (optional, if used).



\## Setup Instructions

Follow these steps to get the project up and running on your local machine.



\### 1. Clone the Repository

```bash

git clone https://github.com/yourusername/customer-segmentation-dashboard.git

cd customer-segmentation-dashboard

```



\### 2. Create and Activate Virtual Environment

Run the `setup.sh` script to automate this process:

```bash

bash setup.sh

```

\*(Alternatively, you can manually create and activate a virtual environment and install dependencies:)\*



```bash

\# Manual setup for Linux/macOS

python3 -m venv venv

source venv/bin/activate

pip install --upgrade pip

pip install -r requirements.txt



\# Manual setup for Windows

python -m venv venv

.\\venv\\Scripts\\activate

pip install --upgrade pip

pip install -r requirements.txt

```



### 3. Run Locally (Streamlit)

After activating your virtual environment and installing dependencies, you can run the original Streamlit dashboard locally (recommended for interactive development):

```bash
streamlit run app.py
```

This opens the Streamlit UI in your browser and provides the full interactive controls used during development.

### 4. Run Locally (FastAPI)

The repository now includes a Vercel-friendly FastAPI entrypoint. To run it locally with Uvicorn:

```bash
# install dev deps if you haven't already
pip install -r requirements.txt

# run the app on http://127.0.0.1:8000
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

Open `http://127.0.0.1:8000` to view the FastAPI-rendered dashboard.

### 5. Deploy on Vercel

Vercel will look for a top-level `app` variable in `app.py`. The `app` FastAPI instance is exported and ready for Vercel's Python runtime. To deploy:

1. Push your code to GitHub.
2. Connect the repository to Vercel and ensure the project uses the Python runtime.
3. Vercel will install packages from `requirements.txt` and start the function using the FastAPI `app` entrypoint.

Notes:
- If you prefer the original Streamlit experience in the cloud, consider Streamlit Community Cloud or Hugging Face Spaces instead — Streamlit apps require a different runtime than simple ASGI apps.
- If your deployment target requires a different server (Gunicorn, Daphne), add it to `requirements.txt` and update your deployment configuration.



\## Dataset

The dataset used for this project is the \*\*E-commerce User Behavior and Transaction Dataset\*\* from Kaggle. It contains information about customer transactions and behavior, which is used to derive RFM metrics.



Source: \[Kaggle: E-commerce User Behavior and Transaction Dataset](https://www.kaggle.com/datasets/ziya07/e-commerce-user-behavior-and-transaction-dataset)



\## Dashboard Structure

\-   \*\*KPIs\*\*: Displays key metrics such as total customers, average monetary value, etc.

\-   \*\*Segment Distribution\*\*: A pie chart showing the proportion of customers in each segment.

\-   \*\*Feature Comparison\*\*: Bar charts comparing the average Recency, Frequency, and Monetary values for each customer segment.



\*(Add screenshots of your dashboard here to showcase its features.)\*



\## License

This project is licensed under the MIT License - see the \[LICENSE](LICENSE) file for details.



\## Author

\-   \*\*\[Muhammad Hassan Raza]\*\*

&#x20;   -   \[GitHub Profile](https://github.com/hassraza)

&#x20;   -   \[LinkedIn Profile](https://www.linkedin.com/in/mhasanraza)



