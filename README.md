# User Profile Card Generator (Task 2)

A form-based web application using Python Flask. Users enter their name, short bio and optional image URL. The frontend sends the information to the backend using a POST request. Flask validates the data and returns a formatted profile object, which JavaScript displays as a profile card.

## Features
- Form input for name, bio and optional image URL
- POST request from frontend to Python backend
- Backend validation for required fields and image URL
- Profile card displayed on the same page
- Responsive layout and initials fallback if no image is provided

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies: `pip install -r requirements.txt`
4. Run the app: `python app.py`
5. Visit http://127.0.0.1:5000

## API
- `POST /api/profile` accepts JSON with `name`, `bio`, and optional `image_url`.
- Returns the validated profile data as JSON.
