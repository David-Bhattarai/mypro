# Flask API Service Starter

This is a minimal Flask API service starter based on [Google Cloud Run Quickstart](https://cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-python-service).

## Getting Started

Server should run automatically when starting a workspace. To run manually, run:
```sh
./devserver.sh
```

## Running Locally with VS Code (localhost)

Here’s how you can run this project on your local machine using Visual Studio Code.

1.  **Clone the repository:**
    ```sh
    git clone <your-repository-url>
    cd <your-repository-name>
    ```

2.  **Open in VS Code:**
    ```sh
    code .
    ```

3.  **Create a virtual environment:**
    ```sh
    python3 -m venv .venv
    ```

4.  **Activate the virtual environment:**
    *   **On macOS and Linux:**
        ```sh
        source .venv/bin/activate
        ```
    *   **On Windows:**
        ```sh
        .venv\Scripts\activate
        ```

5.  **Install dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

6.  **Run the Flask app:**
    ```sh
    flask run
    ```

7.  **Access the application:**
    Open your web browser and go to `http://127.0.0.1:5000`.

---

### VS Code मा लोकलहोस्टमा प्रोजेक्ट कसरी चलाउने

Visual Studio Code प्रयोग गरेर यो प्रोजेक्ट तपाईंको लोकल मेसिनमा चलाउनका लागि तलका निर्देशनहरू पालना गर्नुहोस्।

१. **रिपोजिटरी क्लोन गर्नुहोस्:**
```sh
git clone <your-repository-url>
cd <your-repository-name>
```

२. **VS Code मा खोल्नुहोस्:**
```sh
code .
```

३. **भर्चुअल वातावरण बनाउनुहोस्:**
```sh
python3 -m venv .venv
```

४. **भर्चुअल वातावरण सक्रिय गर्नुहोस्:**
*   **macOS र Linux मा:**
    ```sh
    source .venv/bin/activate
    ```
*   **Windows मा:**
    ```sh
    .venv\Scripts\activate
    ```

५. **डिपेन्डेन्सीहरू इन्स्टल गर्नुहोस्:**
```sh
pip install -r requirements.txt
```

६. **Flask एप चलाउनुहोस्:**
```sh
flask run
```

७. **एप्लिकेसन पहुँच गर्नुहोस्:**
आफ्नो वेब ब्राउजर खोल्नुहोस् र `http://127.0.0.1:5000` मा जानुहोस्।
