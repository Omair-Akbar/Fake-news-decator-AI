# Fake News Detection Prototype

## Backend (FastAPI) Setup

1. **Navigate to the Backend Directory**:
```bash
cd backend
```

2. **Create a Virtual Environment (Optional but recommended)**:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

3. **Install Dependencies**:
```bash
pip install -r requirements.txt
```

4. **Run the API Server**:
```bash
python main.py
```
The server will start at `http://0.0.0.0:8000`.

---

## Android App Setup

1. **Open Android Studio**.
2. **Open the `android` folder** as an existing Android Project.
3. Android Studio will automatically sync the Gradle files (using the `app/build.gradle` provided). If prompted, ensure you have the Android SDK (API 34) installed.
4. **Run the App on an Emulator or Device**:
   - If using an Emulator, the API Client points to `http://10.0.2.2:8000` by default which maps to your local machine.
   - If using a physical device, update `BASE_URL` in `ApiClient.kt` to your machine's local IP address (e.g., `http://192.168.1.5:8000/`) and ensure both are on the same Wi-Fi.

### Using the App:
1. Open the App.
2. Click **"1. Enable Accessibility Service"** and enable "Fake News Detector" in your phone's accessibility settings.
3. Click **"2. Grant Overlay Permission"** to allow the app to draw over other apps (system alert window).
4. **Test it out**: Open Google Chrome or any News app and start reading. 

---

## Sample Test Case

### Scenario: Reading a sensational news article.

**1. Copy and paste the following text into a notepad app or browser on your Android device (ensure it's >200 chars to bypass the length filter):**

> Breaking news! You won't believe what scientists just discovered hiding under the ocean. It is absolutely mind-blowing and shocking. Authorities have been trying to keep this a secret for years, but the truth is finally out. This massive scandal will change everything we know about the planet. Share this before it gets taken down!

**2. Expected Behavior:**
- The `FakeNewsAccessibilityService` will trigger `onAccessibilityEvent`.
- It will debounce for 3 seconds and extract the visible text.
- Since the text contains sensational trigger words ("breaking", "you won't believe", "mind-blowing", "shocking", "secret", "scandal"), the backend will score it with a high fake probability.
- A red overlay will appear at the top of the screen reading:
  **⚠️ Fake News Risk: 90% (FAKE)**
  **Reason: Sensational language detected: breaking, you won't believe, mind-blowing...**

### Scenario: Reading a normal news article.

**1. Open a regular news article:**
> The city council announced today that they will be allocating $5 million to the new public park project. Construction is expected to begin next month and will include new playgrounds, walking trails, and a community garden. The mayor stated that this project will greatly benefit the local neighborhood.

**2. Expected Behavior:**
- The background service reads the text.
- The backend evaluates it and finds no sensational language.
- A green overlay will appear at the top:
  **⚠️ Fake News Risk: 25% (REAL)**
  **Reason: No sensational or suspicious patterns detected.**
