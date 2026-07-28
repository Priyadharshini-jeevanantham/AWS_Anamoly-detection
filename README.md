# 📄 Automated Invoice Processing & Anomaly Detection using Amazon Textract

![AWS](https://img.shields.io/badge/AWS-Cloud-orange)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Lambda](https://img.shields.io/badge/AWS-Lambda-yellow)
![Textract](https://img.shields.io/badge/Amazon-Textract-green)
![DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-blue)
![Serverless](https://img.shields.io/badge/Architecture-Serverless-success)

## 📌 Project Overview

This project implements a **serverless invoice processing solution** on AWS that automatically extracts structured information from supplier invoices using **Amazon Textract**, stores the extracted data in **Amazon DynamoDB**, and identifies anomalies using predefined business rules.

The solution is fully event-driven. When an invoice is uploaded to **Amazon S3**, an **AWS Lambda** function is triggered to process the document, extract invoice details, detect anomalies, and save the results. **Amazon CloudWatch** provides monitoring and logging for operational visibility.

---

## 🎯 Business Problem

Organizations process hundreds or thousands of supplier invoices every month. Manual invoice processing is:

- Time-consuming
- Error-prone
- Expensive
- Difficult to audit

This solution automates invoice extraction and validation, reducing manual effort while improving accuracy and operational efficiency.

---

## 🚀 Key Features

- 📄 Automated invoice ingestion
- ☁️ Fully serverless architecture
- 🤖 OCR using Amazon Textract
- 📑 Extraction of invoice fields and key-value pairs
- 🚨 Rule-based anomaly detection
- 🗄️ DynamoDB storage
- 📊 CloudWatch monitoring and logging
- 🔐 Secure IAM-based access control

---

# 🏗️ Solution Architecture

```
                 Supplier Invoice
                        │
                        ▼
               Amazon S3 Bucket
                        │
          Object Created Event Trigger
                        │
                        ▼
                 AWS Lambda Function
                        │
         ┌──────────────┴──────────────┐
         │                             │
         ▼                             ▼
 Amazon Textract              Anomaly Detection
         │                             │
         └──────────────┬──────────────┘
                        ▼
               Amazon DynamoDB
                        │
                        ▼
             Amazon CloudWatch Logs
```

---

# ⚙️ AWS Services Used

| Service | Purpose |
|----------|----------|
| Amazon S3 | Invoice storage and event trigger |
| AWS Lambda | Serverless processing |
| Amazon Textract | OCR and invoice data extraction |
| Amazon DynamoDB | Store extracted invoice data |
| Amazon CloudWatch | Monitoring, logs, and troubleshooting |
| AWS IAM | Secure access management |

---

# 📂 Project Workflow

1. User uploads an invoice (PDF/Image) to Amazon S3.
2. S3 triggers the AWS Lambda function.
3. Lambda retrieves the uploaded invoice.
4. Amazon Textract extracts:
   - Vendor Name
   - Invoice Number
   - Invoice Date
   - Tax
   - Subtotal
   - Total Amount
   - Line Items
5. Lambda validates extracted values.
6. Rule-based anomaly detection identifies unusual invoices.
7. Processed results are stored in DynamoDB.
8. Execution logs are recorded in CloudWatch.

---

# 🚨 Anomaly Detection Rules

The project flags invoices based on predefined business rules such as:

- Missing invoice amount
- Invoice amount exceeds threshold
- Computed subtotal does not match invoice total
- Missing mandatory fields
- Parsing failures
- Vendor-specific validation rules

Example:

| Condition | Status |
|-----------|---------|
| Amount Missing | 🚨 Anomaly |
| Amount > Threshold | 🚨 Anomaly |
| Total Mismatch | 🚨 Anomaly |
| Valid Invoice | ✅ Normal |

---

# 🛠️ Technology Stack

- Python
- AWS Lambda
- Amazon Textract
- Amazon S3
- Amazon DynamoDB
- Amazon CloudWatch
- AWS IAM
- Boto3

---

# 📁 Repository Structure

```
Automated-Invoice-Processing/
│
├── lambda/
│   └── lambda_function.py
│
├── architecture/
│   └── architecture_diagram.png
│
├── screenshots/
│   ├── homepage.png
│   ├── s3_bucket.png
│   ├── lambda_function.png
│   ├── cloudwatch_logs.png
│   ├── log_details.png
│   ├── dynamodb_view1.png
│   └── dynamodb_view2.png
│
├── sample-data/
│   ├── sample_invoice.pdf
│   └── extracted_output.json
│
├── README.md
├── requirements.txt
└── LICENSE
```

# 💻 Lambda Processing

The Lambda function performs the following operations:

- Reads S3 event notifications
- Downloads uploaded invoice
- Calls Amazon Textract
- Extracts key-value pairs
- Performs anomaly detection
- Stores processed data in DynamoDB
- Writes execution logs to CloudWatch

---

# 🔐 Security Best Practices

- Least-privilege IAM policies
- Server-side encryption for S3
- DynamoDB encryption
- CloudWatch log retention
- Avoid logging sensitive invoice information

---

# 📈 Benefits

- Eliminates manual invoice processing
- Faster document extraction
- Improved accuracy
- Reduced operational costs
- Scalable serverless architecture
- Near real-time processing
- Easy integration with ERP systems

---

# 🚀 Future Enhancements

- Amazon SNS email notifications
- AWS Step Functions workflow orchestration
- Amazon QuickSight dashboards
- Machine Learning-based anomaly detection
- Multi-language invoice support
- API Gateway integration
- Human approval workflow for flagged invoices

---

# 📚 Skills Demonstrated

- AWS Cloud Services
- Serverless Architecture
- Amazon Textract
- AWS Lambda
- Amazon S3
- Amazon DynamoDB
- Amazon CloudWatch
- AWS IAM
- Python
- Boto3
- OCR
- Event-Driven Processing
- Document Intelligence
- Rule-Based Anomaly Detection

---

# 📖 References

- AWS Lambda Documentation
- Amazon Textract Documentation
- Amazon DynamoDB Documentation
- Amazon S3 Documentation
- AWS CloudWatch Documentation

---

# 👩‍💻 Author

**Priyadharshini J**

