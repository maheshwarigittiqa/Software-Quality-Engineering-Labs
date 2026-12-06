# SOFTWARE QUALITY ENGINEERING (SQE)
## Laboratory Work – GitHub Repository

### Student Information

| Detail | Information |
|---|---|
| Student Name | Gittiqa Kumari |
| Student ID | CSC-23F-022 |
| Subject Name | Software Quality Engineering (SQE) |
| Lab Instructor | Hassan Raza |
| University | Sindh Madressatul Islam University |
| Programming Language | Python 3 |
| Automation Tool | Selenium WebDriver |
| Browser | Google Chrome |

---

## About This Repository

This repository contains the practical lab work completed during the Software Quality Engineering (SQE) course. It includes Python programs, Selenium WebDriver exercises, source code, execution screenshots, and output results.

All lab tasks are organized into separate folders for easy understanding, management, and evaluation.

## Lab Details

### Lab 01 – Launch Browser & Navigate URLs

**Objective:** To understand Selenium WebDriver and learn how to launch and control Google Chrome using Python.

**Topics Covered:**
- Introduction to Selenium WebDriver.
- Launching Chrome using Python.
- Opening websites using `driver.get()`.
- Reading page titles using `driver.title`.
- Getting current URLs using `driver.current_url`.
- Browser navigation using `back()` and `forward()`.
- Refreshing pages using `refresh()`.
- Closing browser sessions using `quit()`.

**Practical Exercises:**

| Task | Exercise | Description |
|---|---|---|
| Task-01 | Exercise 03 | Three Website Navigation |
| Task-02 | Exercise 04 | Browser History |
| Task-03 | Exercise 05 | Refresh Verification |
| Task-04 | Exercise 06 | Complete Navigation Test |

### Lab 02 – Locating Web Elements

**Objective:** To understand and practise different Selenium locator strategies for identifying web elements.

**Topics Covered:**
- ID locator.
- Name locator.
- Class Name locator.
- Tag Name locator.
- Link Text locator.
- Partial Link Text locator.
- CSS Selector.
- XPath expressions.
- Using `find_element()` and `find_elements()`.

**Practical Exercises:**

| Task | Exercise | Description |
|---|---|---|
| Task-01 | Exercise 03 | Count Links on Wikipedia |
| Task-02 | Exercise 04 | Locate a Username Field |
| Task-03 | Exercise 05 | Find Text Inputs with CSS Selector |
| Task-04 | Exercise 06 | Locate a Table Cell with XPath |

### Lab 03 – Interacting with Form Elements

**Objective:** To practise interacting with web forms using Selenium WebDriver.

**Topics Covered:**
- Entering text using `send_keys()`.
- Clearing fields using `clear()`.
- Clicking elements using `click()`.
- Checking checkbox and radio button states using `is_selected()`.
- Selecting dropdown options using the Select class.
- Verifying form interactions.

**Practical Exercises:**

| Task | Exercise | Description |
|---|---|---|
| Task-01 | Exercise 03 | Registration Form Basics |
| Task-02 | Exercise 04 | Checkbox State Verification |
| Task-03 | Exercise 05 | Radio Button Selection |
| Task-04 | Exercise 06 | Dropdown Selection |

---

## Repository Structure

```text
Software-Quality-Engineering-Labs/
│
├── README.md
│
├── Lab-01/
│   ├── Tasks/
│   │   ├── Task-01/
│   │   ├── Task-02/
│   │   ├── Task-03/
│   │   └── Task-04/
│   │
│   └── Output/
│       ├── screenshots/
│       └── results/
│
├── Lab-02/
│   ├── Tasks/
│   │   ├── Task-01/
│   │   ├── Task-02/
│   │   ├── Task-03/
│   │   └── Task-04/
│   │
│   └── Output/
│       ├── screenshots/
│       └── results/
│
└── Lab-03/
    ├── Tasks/
    │   ├── Task-01/
    │   ├── Task-02/
    │   ├── Task-03/
    │   └── Task-04/
    │
    └── Output/
        ├── screenshots/
        └── results/
```

## Tools and Technologies

- Python 3
- Selenium WebDriver
- Google Chrome
- Visual Studio Code
- Git and GitHub

## Conclusion

Through these practical labs, I am learning the fundamentals of web browser automation using Python and Selenium WebDriver. These exercises help me understand browser navigation, element identification, and interaction with web form elements.

## LAB 04 – Handling Alerts & Pop-ups
---

### 1. Objective

The objective of this lab is to learn how to handle JavaScript alert boxes, confirmation dialogs, and prompt dialogs using Selenium WebDriver in Python.

### 2. Tools & Technologies

- Python
- Selenium WebDriver
- Google Chrome
- Visual Studio Code
- DemoQA Alerts Website

### 3. Introduction

JavaScript alerts are popup dialog boxes that appear on a webpage. Selenium provides an Alert interface to interact with these dialogs.

There are three main types of JavaScript dialogs:

1. **Simple Alert:** Displays a message with an OK button.
2. **Confirm Dialog:** Displays a message with OK and Cancel buttons.
3. **Prompt Dialog:** Displays a message with a text input field.

### 4. Lab Exercises

#### Exercise 01 – Simple Alert

**Objective:** To handle a simple JavaScript alert, read its message, and accept it.

**Steps Performed:**

1. Opened the DemoQA Alerts webpage.
2. Clicked the Simple Alert button.
3. Waited for the alert to appear.
4. Switched to the alert using `driver.switch_to.alert`.
5. Retrieved the alert message using `alert.text`.
6. Accepted the alert using `alert.accept()`.

**Expected Output:**
```text
Alert Text: You clicked a button
Alert accepted successfully.
```

#### Exercise 02 – Confirm Dialog

**Objective:** To handle a confirmation dialog and capture the result displayed on the webpage.

**Steps Performed:**

1. Opened the DemoQA Alerts webpage.
2. Clicked the Confirm Dialog button.
3. Waited for the confirmation dialog.
4. Retrieved the confirmation message.
5. Dismissed the dialog using `confirm.dismiss()`.
6. Captured the result text displayed on the webpage.

**Expected Output:**
```text
Confirm Text: Do you confirm action?
Confirm Result: You selected Cancel
```

#### Exercise 03 – Prompt Dialog

**Objective:** To enter a name into a prompt dialog and verify the response displayed on the webpage.

**Steps Performed:**

1. Opened the DemoQA Alerts webpage.
2. Clicked the Prompt Dialog button.
3. Waited for the prompt dialog.
4. Retrieved the prompt message.
5. Entered the student name using `prompt.send_keys()`.
6. Accepted the prompt using `prompt.accept()`.
7. Verified the response displayed on the webpage.

**Expected Output:**
```text
Prompt Text: Please enter your name
Prompt Response: You entered Gittiqa Kumari
```

### 5. Important Selenium Methods

| Method | Description |
|---|---|
| `driver.switch_to.alert` | Switches to the JavaScript alert |
| `alert.text` | Reads the alert message |
| `alert.accept()` | Clicks the OK button |
| `alert.dismiss()` | Clicks the Cancel button |
| `alert.send_keys()` | Enters text into a prompt |
| `EC.alert_is_present()` | Waits until an alert appears |

### 6. Project Structure

```text
Lab_04/
│
├── exercise1.py
├── exercise2.py
├── exercise3.py
└── README.md
```

### 7. Run each exercise separately:

**Exercise 01:**
```bash
python exercise1.py
```

**Exercise 02:**
```bash
python exercise2.py
```

**Exercise 03:**
```bash
python exercise3.py
```

### 8. Conclusion

In this lab, I learned how to handle JavaScript alerts, confirmation dialogs, and prompt dialogs using Selenium WebDriver in Python.

I also learned how to read alert messages, accept and dismiss dialogs, enter text into prompt boxes, and verify the results displayed on a webpage.

This practical helped me understand how Selenium interacts with JavaScript popup dialogs during software testing.

---
## LAB 05 – Waiting Mechanisms (Basic)
---

### 1. Objective

The objective of this lab is to understand and implement Implicit Wait and Explicit Wait in Selenium WebDriver to handle dynamic web elements.

### 2. Tools & Technologies

- Python
- Selenium WebDriver
- Google Chrome
- Visual Studio Code
- WebDriverWait
- DemoQA Website

### 3. Introduction

Modern websites contain dynamic elements that may take some time to load or become available.

Selenium provides waiting mechanisms to handle these situations.

There are different types of waits:

1. **Implicit Wait:** Provides a global waiting time when locating elements.
2. **Explicit Wait:** Waits until a specific condition becomes true.
3. **Fluent Wait:** Provides advanced waiting with configurable polling intervals.

### 4. Lab Exercises

#### Exercise 01 – Implicit Wait

**Objective:** To apply a 10-second implicit wait and locate a dynamically available button.

**Steps Performed:**

1. Opened the DemoQA Dynamic Properties webpage.
2. Applied a 10-second implicit wait.
3. Located the button using its ID.
4. Retrieved and printed the button text.

**Expected Output:**

```text
Button Text: Will enable 5 seconds
```

#### Exercise 02 – Explicit Wait

**Objective:** To use WebDriverWait and Expected Conditions to interact with dynamic elements.

**Steps Performed:**

1. Opened the DemoQA Dynamic Properties webpage.
2. Created an explicit wait of 15 seconds.
3. Waited until the button became clickable.
4. Clicked the button.
5. Waited until the color change element became visible.
6. Printed the element text.

**Expected Output:**

```text
Button clicked after it became clickable.
Color change element visible: This text has random color
```

### 5. Common Expected Conditions

| Expected Condition | Purpose |
|---|---|
| element_to_be_clickable | Waits until an element is visible and enabled. |
| visibility_of_element_located | Waits until an element is visible. |
| presence_of_element_located | Waits until an element exists in the DOM. |
| text_to_be_present_in_element | Waits until specific text appears. |
| alert_is_present | Waits until a JavaScript alert appears. |

### 6. Difference Between Implicit and Explicit Wait

| Implicit Wait | Explicit Wait |
|---|---|
| Applies globally. | Applies to a specific condition. |
| Uses implicitly_wait(). | Uses WebDriverWait(). |
| Mainly waits for element location. | Waits for conditions like visibility and clickability. |
| Simple to implement. | More precise and flexible. |

### 7. Project Structure

```text
Lab_05/
│
├── exercise1.py
├── exercise2.py
├── README.md
│
└── output/
    ├── exercise1_output.png
    └── exercise2_output.png
```
**Exercise 01:**

```bash
python exercise1.py
```

**Exercise 02:**

```bash
python exercise2.py
```

### 9. Conclusion

In this lab, I learned how to use implicit and explicit waits in Selenium WebDriver.

I also learned how to locate dynamic elements, wait until buttons become clickable, and check element visibility using Expected Conditions.

This practical helped me understand how waiting mechanisms improve the reliability of automated web testing.

---


## LAB 06 – Taking Screenshots

---

### 1. Objective

The objective of this lab is to learn how to capture browser screenshots and individual element screenshots using Selenium WebDriver. It also covers capturing screenshots automatically when a test fails.

### 2. Tools & Technologies

- Python
- Selenium WebDriver
- Google Chrome
- Visual Studio Code
- Python unittest
- DateTime Module

### 3. Introduction

Screenshots are useful in software testing because they provide visual evidence of test results and help identify errors during automation.

Selenium provides different methods to capture screenshots.

### 4. Lab Exercises

#### Exercise 01 – Browser Screenshot

**Objective:** To capture screenshots of different websites using Selenium WebDriver.

**Websites Used:**
1. Wikipedia
2. Google
3. Python Official Website

**Steps Performed:**

1. Opened three different websites using Selenium.
2. Maximized the browser window.
3. Waited for the webpages to load.
4. Captured browser screenshots using `save_screenshot()`.
5. Retrieved screenshot data using Base64 and PNG methods.

**Output Files:**
- wikipedia_screenshot.png
- google_screenshot.png
- python_screenshot.png

#### Exercise 02 – Element Screenshot

**Objective:** To capture only the header section of a webpage.

**Steps Performed:**

1. Opened the Python official website.
2. Maximized the browser window.
3. Located the header element.
4. Waited until the header became visible.
5. Captured the header using `element.screenshot()`.

**Output File:**
- header_screenshot.png

#### Exercise 03 – Screenshot on Test Failure

**Objective:** To automatically capture a timestamped screenshot whenever a unittest fails.

**Steps Performed:**

1. Created a unittest test case.
2. Opened Google using Selenium.
3. Checked the webpage title using an assertion.
4. Checked whether the test failed.
5. Generated a timestamped filename.
6. Saved the browser screenshot when a failure occurred.

**Output File:**
- failure_timestamp.png

### 5. Important Selenium Screenshot Methods

| Method | Description |
|---|---|
| `driver.save_screenshot()` | Saves the browser screenshot. |
| `driver.get_screenshot_as_base64()` | Returns screenshot data as Base64. |
| `driver.get_screenshot_as_png()` | Returns screenshot data as PNG bytes. |
| `element.screenshot()` | Captures a specific element. |

### 6. Project Structure

```text
Lab_06/
│
├── exercise1.py
├── exercise2.py
├── exercise3.py
├── README.md
│
└── output/
    ├── wikipedia_screenshot.png
    ├── google_screenshot.png
    ├── python_screenshot.png
    ├── header_screenshot.png
    └── failure_timestamp.png
```

### 7. How to Run the Program

**Exercise 01:**
```bash
python exercise1.py
```

**Exercise 02:**
```bash
python exercise2.py
```

**Exercise 03:**
```bash
python exercise3.py
```

### 8. Conclusion

In this lab, I learned how to capture browser screenshots and individual webpage elements using Selenium WebDriver.

I also learned how to retrieve screenshot data in Base64 and PNG formats and automatically save screenshots when a test fails using Python unittest.

This practical helped me understand the importance of screenshots in software testing, debugging, and test evidence.

---


**Submitted By:** Gittiqa Kumari  
**Student ID:** CSC-23F-022  
**Course:** Software Quality Engineering (SQE)  
**Lab Instructor:** Hassan Raza  
**University:** Sindh Madressatul Islam University
