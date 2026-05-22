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



\### 3. Run the Streamlit Dashboard

After activating your virtual environment and installing dependencies, run the Streamlit application:

```bash

streamlit run app.py

```

This will open the dashboard in your default web browser.

### 4. Deploy on Vercel

Vercel should now detect the top-level `app` variable exported from `app.py` and deploy the FastAPI dashboard directly.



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



