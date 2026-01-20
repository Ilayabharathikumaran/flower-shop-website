# 🌸 Flower Shop Web Application using Flask

## 📌 Project Description
This project is a **Flower Shop Web Application** developed using **Python Flask**.  
It displays a collection of flowers on the home page, allows users to **purchase flowers**, and stores **customer order details** into a CSV file for record keeping.

The application demonstrates **Flask routing, form handling, template rendering, and data storage using Pandas**.

---

## 🎯 Project Objectives
- To build a dynamic web application using Flask  
- To display flower products with images and descriptions  
- To collect customer purchase details through a form  
- To store user data in a CSV file using Pandas  
- To understand Flask request handling and routing  

---

## 🛠️ Technologies Used
- **Programming Language:** Python  
- **Web Framework:** Flask  
- **Frontend:** HTML, CSS, Bootstrap  
- **Backend:** Flask, Pandas  
- **Data Storage:** CSV file  
- **Template Engine:** Jinja2  

---

## ✨ Key Features
- Home page displaying flower products  
- Product data passed dynamically from Flask to HTML  
- Buy page with order form  
- Form submission handling using Flask  
- Customer details stored in `submit.csv`  
- Simple chart page routing  
- Responsive and user-friendly design  

---

## 📂 Project Structure
flower-shop-flask/
│
├── static/
│ ├── images/
│ │ ├── devil_1.jpg
│ │ ├── devil_2.jpg
│ │ └── ...
│
├── templates/
│ ├── index.html
│ ├── buy.html
│ ├── chart.html
│
├── submit.csv
├── app.py
├── requirements.txt
├── README.md


---

## ⚙️ Application Workflow
1. User visits the **home page ( / )**  
2. Flower products are displayed dynamically using Flask  
3. User clicks **Buy** and fills the order form  
4. Form data is sent to `/submit` route  
5. Customer details are saved into `submit.csv`  
6. Confirmation message is displayed  

---

## 🔁 Flask Routes
| Route | Description |
|------|------------|
| `/` | Displays flower products |
| `/buy` | Shows purchase form |
| `/submit` | Saves form data to CSV |
| `/chart` | Displays chart page |

---

## ▶️ How to Run the Project

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/flower-shop-flask.git
cd flower-shop-flask
