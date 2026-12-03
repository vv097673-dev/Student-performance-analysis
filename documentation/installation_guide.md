# Installation Guide for Windows Beginners

## 1. Install Python

Download Python 3.10 or newer from `https://www.python.org/downloads/`. Enable **Add Python to PATH**
during installation. Confirm it:

```powershell
python --version
```

## 2. Install VS Code

Download Visual Studio Code from `https://code.visualstudio.com/`. Open the project folder:
**File > Open Folder > Student_Performance_Analytics**.

## 3. Open a terminal

In VS Code, select **Terminal > New Terminal**.

## 4. Create a virtual environment

```powershell
python -m venv venv
```

## 5. Activate the environment

```powershell
venv\Scripts\activate
```

The terminal prompt should begin with `(venv)`.

## 6. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 7. Generate the dataset

```powershell
python generate_dataset.py
```

## 8. Train the model

```powershell
python models/train_model.py
```

## 9. Run the dashboard

```powershell
streamlit run app.py
```

Open `http://localhost:8501`.

## 10. Stop the application

Press `Ctrl+C` in the terminal. Deactivate the environment with:

```powershell
deactivate
```

## Common errors

- **`python` is not recognized:** Reinstall Python and enable **Add Python to PATH**, or restart VS Code.
- **PowerShell blocks activation:** Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.
- **A package fails to install:** Upgrade pip, confirm the virtual environment is active, and retry.
- **Streamlit does not open:** Type `http://localhost:8501` manually.
- **CSV is rejected:** Check that all required column names match `data/dataset_description.md`.
