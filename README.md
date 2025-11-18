# 🔗 AWS URL Shortener

A serverless URL Shortener built using **AWS Lambda**, **API Gateway**, and **DynamoDB**.

---

## 🚀 Features
- Create Short URLs using POST request  
- Redirect using GET /{shortCode}  
- DynamoDB storage  
- Fully serverless architecture  

---

## 🧩 Architecture
- **Lambda**: createShortUrl + redirectUrl  
- **API Gateway**: exposes POST & GET endpoints  
- **DynamoDB**: stores shortcode + originalURL  

---

## 📌 POST /shorten
**Body:**
```json
{
  "originalURL": "https://example.com"
}

## 🔧 Technologies Used

- AWS Lambda   
- DynamoDB  
- CloudWatch  
- Python  

---

## 👨‍💻 Author

Ahmed Hamed  
serverless -url shortener
