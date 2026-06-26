#!/bin/bash
# Quick GitHub push script
# Usage: ./push_to_github.sh https://github.com/YOUR_USERNAME/YOUR_REPO.git

REPO_URL=${1:-"https://github.com/YOUR_USERNAME/powerbi-project.git"}

git init
git add .
git commit -m "Initial Power BI project setup

- Dataset schema (Sales, Products, Customers, Date)
- DAX measures library (KPIs, time intelligence, rankings)
- PowerShell deploy & export scripts
- Python REST API scripts (auth, refresh, list reports)
- Sample data generator (50k sales rows)
- GitHub Actions CI/CD pipeline (validate -> dev -> prod)
- Documentation (setup, deployment, API reference)"

git branch -M main
git remote add origin $REPO_URL
git push -u origin main

echo "Pushed to GitHub!"
