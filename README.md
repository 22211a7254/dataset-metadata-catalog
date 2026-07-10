# 📊 Dataset Metadata Catalog

A web-based application developed to manage and organize dataset metadata efficiently. This project allows users to view, search, add, and edit dataset information through a simple and interactive interface.

## 🚀 Features

- 📊 Dashboard with dataset statistics and charts
- 📋 View all available datasets
- ➕ Add new dataset metadata
- ✏️ Edit existing dataset details
- 🔍 Search datasets using keywords
- 📥 Download dataset records as CSV
- ✅ Input validation and error handling
- 📝 Logging for API, database, and application events

## 🛠️ Tech Stack

### Frontend
- Streamlit
- Pandas
- Requests

### Backend
- Flask
- SQLite
- Python

## 📂 Project Structure

```
dataset-metadata-catalog/
│
├── backend/
├── frontend/
├── database/
├── data/
├── docker/
├── logs/
├── README.md
└── requirements.txt
```


### Run Backend

```bash
cd backend
python app.py
```

Backend runs at:

```
http://127.0.0.1:5000
```

### Run Frontend

Open a new terminal.

```bash
cd frontend
streamlit run app.py
```

Frontend runs at:

```
http://localhost:8501
```

## 📌 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/datasets` | Get all datasets |
| GET | `/datasets/<id>` | Get dataset by ID |
| POST | `/datasets` | Add a new dataset |
| PUT | `/datasets/<id>` | Update dataset |
| GET | `/search?keyword=` | Search datasets |

## 📈 Dataset Information

- Database: SQLite
- Records: 10 Dataset Metadata Records
- Source: Excel Metadata Catalog

## ✨ Highlights

- Modular project structure
- REST API integration
- CRUD operations
- Search functionality
- Interactive dashboard
- Logging implementation
- Error handling and validations

## 👩‍💻 Author

**Laxmi Prasanna Samala**