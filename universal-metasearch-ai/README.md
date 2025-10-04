# Universal OSINT MetaSearch AI Suite

The Universal OSINT MetaSearch AI Suite is a full-stack, self-hosted platform for open-source intelligence (OSINT) gathering and analysis. It combines a powerful meta-search engine with local AI capabilities to automate complex investigations, summarize findings, and manage your intelligence workflow—all without relying on external APIs.

![Screenshot](https://i.imgur.com/example.png) <!-- Placeholder for a future screenshot -->

## 🌟 Key Features

-   **Meta-Search Engine**: Simultaneously query over 30 search engines across various categories (web, social, phone, etc.).
-   **Local AI Integration**: Utilizes a local GPT4All model for offline text summarization and analysis.
-   **Engine Management**: A user-friendly interface to add, edit, and manage your search engines.
-   **Data Collection**: Automatically saves all search results to a local SQLite database for future reference.
-   **Scheduler**: Schedule recurring searches to monitor targets and automate data collection over time.
-   **AI Workflow Engine**: A basic workflow engine to chain tasks together, such as searching, summarizing, and generating reports.
-   **Full-Stack & Self-Hosted**: A modern React frontend and a robust FastAPI backend, all running locally on your machine.
-   **Dockerized**: Comes with a `docker-compose.yml` for easy, one-command setup and deployment.

## 🏗️ Architecture

The application is built with a modern, full-stack architecture:

-   **Frontend**: React (with Vite) for a fast and responsive user interface.
-   **Backend**: FastAPI (Python) for a high-performance, asynchronous API.
-   **Database**: SQLite for simple, file-based data storage.
-   **AI Model**: GPT4All for local, offline language processing.
-   **Containerization**: Docker and Docker Compose for consistent and reproducible deployments.

## 🚀 Getting Started

### Prerequisites

-   [Docker](https://www.docker.com/get-started)
-   [Docker Compose](https://docs.docker.com/compose/install/)

### Installation & Launch

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/universal-metasearch-ai.git
    cd universal-metasearch-ai
    ```

2.  **Launch the application:**

    ```bash
    docker-compose up --build
    ```

    This command will build the Docker images for both the frontend and backend services and start the application. The initial build may take a few minutes, especially when downloading the AI model for the first time.

3.  **Access the application:**
    -   **Frontend**: Open your browser and navigate to `http://localhost:5173`.
    -   **Backend API**: The API is accessible at `http://localhost:8000`. You can view the interactive API documentation at `http://localhost:8000/docs`.

## 📖 How to Use

-   **Search**: Use the main search panel to enter a query, select a category, and start a meta-search.
-   **Engine Manager**: Scroll down to the Engine Manager section to view, add, or edit search engines.
-   **Scheduler**: Use the API to schedule recurring search jobs.
-   **Workflows**: Trigger a basic workflow through the API to run a search, generate a summary, and save a report.

## 🛠️ Future Development

This project is designed to be extensible. Future plans include:

-   A full-featured UI for the scheduler and workflow engine.
-   Advanced data correlation and entity extraction.
-   Support for more search engines and data sources.
-   Enhanced reporting and data visualization.

---

*This project was developed by Jules, an AI software engineer.*