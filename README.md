
# Agentic AI Cloud System

## Project Overview
A cloud-hosted Agentic AI web application deployed on AWS EC2.

## Technologies
- AWS EC2
- Ubuntu Linux 24.04
- Python
- Flask
- Google Gemini API
- MySQL
- Nginx
- Gunicorn
- Git and GitHub

## Agent Capabilities
1. Calculator tool for mathematical operations.
2. Information lookup tool for retrieving knowledge.
3. Conversation history stored in MySQL.

## Architecture
User → Nginx → Gunicorn → Flask → Gemini AI Agent → Python Tools

MySQL stores conversation history.

## Installation
1. Clone this repository.
2. Create a Python virtual environment.
3. Install dependencies using requirements.txt.
4. Configure environment variables in .env.
5. Configure MySQL.
6. Start the application using Gunicorn.

## Security
API keys and database passwords are stored in environment variables and excluded from version control.

