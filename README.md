# Wiremit Transfers Service

A full-stack money transfer application built with **FastAPI, React, and Docker**. The application provides customer authentication, beneficiary management, money transfer processing, and transaction tracking.

## Features

- Customer registration and JWT-based authentication.
- Secure login and protected routes.
- Beneficiary management.
- Customer-specific beneficiary access.
- Money transfer processing.
- Automated transfer fee calculation.
- Transaction history and status tracking.
- RESTful API with interactive Swagger documentation.
- Docker containerisation for simplified deployment.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python / FastAPI | Backend REST API |
| React | Frontend |
| Vite | Frontend development |
| SQLAlchemy | Database ORM |
| JWT | Authentication |
| Docker | Containerisation |
| Docker Compose | Service orchestration |

## Project Structure

```text
wiremit_transfers_service/
├── app/
│   ├── routers/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── fees.py
│
├── frontend/
│   └── src/
│       ├── components/
│       ├── pages/
│       └── App.jsx
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Running the Application

### Using Docker (Recommended)

Clone the repository:

```bash
git clone https://github.com/Robin6502/wiremit-transfers-service-.git

cd wiremit-transfers-service
```

Configure the required environment variables in your `.env` file.

Build and start the application:

```bash
docker compose up --build -d
```

Check running containers:

```bash
docker compose ps
```

Stop the application:

```bash
docker compose down
```

### Running Without Docker

Backend:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

## API Documentation

FastAPI provides interactive API documentation:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Future Improvements

- Automated testing.
- Transaction notifications.
- Payment gateway integration.
- Audit logging.
- CI/CD pipeline.

## Author

**Robin Munatsirei Tigere**

Software Engineering Graduate | Backend & Full-Stack Development

Developed with morden tech stack because of their fastness , reliability and easy- follow up for the next developer.

Time spent: About  within a total of  6 hours, guideline. Power/electricity outages and Docker build timeouts cost me time, but all tasks are covered.

AS a  software developer , lam very comfortable working with python ,FastApi for backend , have experience working with this framework  from my internship time and my own personal projects.It is  easy for testing and debugging.Swagger and redocs make it easier to test API endpoints , validation and authentication, making it qualify to be in  my skillset. For database , SQLite , is fast , easy and  lightweight making it a  choice.For the frontend , lam previledged to learn something new and advanced all the time , vite and react make good user Interface but this was only for a demo so nothing much special.For docker , have used it in various personal projects, so containerising this transfer service was not something new , despite internet desruptions and power outages, managed to build the system in allocated time. Lastly , the CI workflow in git actions was showing a green flagging indicating a success.Thank you for your time as Wiremit Team , for making us young developers exercise , learn and build our skills for proffessional growth.l look forward hearing from you

GitHub: [Robin6502](https://github.com/Robin6502)

---

*This project is developed for software engineering and demonstration purposes. It is not an officially deployed financial service.*
