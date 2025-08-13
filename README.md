# Secure Photo API

This project is a secure photo API built with FastAPI. It provides authentication and photo management features.

## Prerequisites

- Python 3.11 or higher
- [pip](https://pip.pypa.io/en/stable/)

## Setup Instructions

1. **Clone the repository**

   If you haven't already, clone this repository to your local machine:

   ```powershell
   git clone <repository-url>
   cd secure-photo-api
   ```

2. **Create a virtual environment (optional but recommended)**

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate
   ```

3. **Install dependencies**

   ```powershell
   pip install fastapi uvicorn pydantic sqlalchemy passlib[bcrypt]
   ```

   If you have a `requirements.txt` file, you can use:

   ```powershell
   pip install -r requirements.txt
   ```

4. **Initialize the database**

   Run the following command to create the SQLite database and tables:

   ```powershell
   python create_db.py
   ```

5. **Run the application**

   Start the FastAPI server using Uvicorn:

   ```powershell
   uvicorn main:app --reload
   ```

   The API will be available at [http://127.0.0.1:8000](http://127.0.0.1:8000)

6. **API Documentation**

   Visit [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the interactive Swagger UI.

## Project Structure

- `main.py` - Entry point for the FastAPI application
- `create_db.py` - Script to initialize the database
- `database.py` - Database connection and session management
- `sql_models.py` - SQLAlchemy models
- `pydantic_models.py` - Pydantic schemas
- `security.py` - Security and authentication logic
- `routers/` - API route definitions
- `media/` - Directory for storing uploaded photos

## Notes

- Make sure to activate your virtual environment before running any Python commands.
- The default database is SQLite (`database.db`).
- For production, consider using a more robust database and environment variable management.

---

## Testing Notes

The following steps were taken to test the API and demonstrate how authentication and file handling work together:

### 1. User Registration
- Used the `/auth/register` endpoint to create a new user by sending a POST request with a username and password.
- Verified that the user was added to the database and received a success response.

### 2. User Login
- Sent a POST request to `/auth/login` with the registered username and password.
- Received a JWT access token upon successful authentication.
- Used this token for all subsequent authenticated requests by including it in the `Authorization: Bearer <token>` header.

### 3. Photo Upload
- Used the `/photos/upload` endpoint to upload a photo file.
- Included the JWT access token in the request header to ensure only authenticated users could upload.
- Verified that the photo was saved in the `media/` directory and a database record was created.

### 4. Photo Retrieval
- Accessed the `/photos/{photo_id}` endpoint to retrieve a specific photo.
- Ensured the request included the valid JWT token.
- Confirmed that the correct photo file was returned if the user was authenticated.

### Summary
- Authentication is required for all photo upload and retrieval actions, ensuring that only registered and logged-in users can manage photos.
- File handling is managed by saving uploaded files to the `media/` directory and associating them with user records in the database.
- All endpoints were tested using the Swagger UI at `/docs` and with tools like `curl` or Postman to verify correct behavior.


