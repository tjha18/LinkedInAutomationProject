<<<<<<< HEAD
# LinkedIn Automation Project (BDD with Behave & Selenium)

This project automates LinkedIn login functionality using **Python**, **Selenium WebDriver**, and **BDD (Behave)** framework.  
It follows the **Page Object Model (POM)** structure for maintainability and scalability.

---

## 📂 Project Structure

ConfigurationData/ - Stores configuration files (conf.ini) features/ - Contains feature files and step definitions ├── PageObjects/ - Page Object classes ├── steps/ - Step definition files ├── environment.py - Behave environment setup Logs/ - Execution logs Reports/ - Test reports Utilities/ - Helper utility functions requirements.txt - Python dependencies behave.ini - Behave configuration venv/ - Python virtual environment (ignored in Git) .idea/ - IDE-specific settings (ignored in Git)
pip
---

## 🛠️ Installation & Setup


### 1. Clone the repository
```bash
git clone https://https://github.com/tjha18.git
cd LinkedInAutomationProject

2. Create and activate a virtual environment
python -m venv venv
# On Windows
venv\Scripts\activate
# On Mac/Linux
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt


---

▶️ Running the Tests

Run all tests:

behave

Run a specific feature file:

behave features/login.feature

Generate report:

behave --format pretty --outfile Reports/report.txt


---

📄 Configuration

Edit ConfigurationData/conf.ini to update:

LinkedIn URL

Test credentials

Browser settings



---

📦 Dependencies

Python 3.x

Selenium

Behave

Allure (optional for HTML reports)



---

📌 Notes

venv/ and .idea/ are excluded from Git.

Logs and Reports are included for tracking past runs.

The framework is extensible for other LinkedIn features.



---

📜 License

This project is for learning and demonstration purposes.
