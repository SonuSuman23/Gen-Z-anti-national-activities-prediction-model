# 🔍 Content Analysis Platform

An AI-powered content moderation system that automatically detects and classifies harmful content including hate speech, violent content, misinformation, and radical rhetoric.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [API Documentation](#api-documentation)
- [Screenshots](#screenshots)
- [Future Improvements](#future-improvements)
- [Troubleshooting](#troubleshooting)
- [License](#license)

## 🎯 Overview

Content Analysis Platform is a web-based application that uses Machine Learning to analyze text content and classify it into five categories:

- ✅ **Normal Discussion** - Safe, regular content
- ⚠️ **Hate Speech** - Offensive, discriminatory language
- 🔪 **Violent Content** - Threats or promotion of violence
- 📢 **Harmful Misinformation** - False or misleading information
- 🔥 **Radical Rhetoric** - Extremist or radical language

The system provides real-time analysis with confidence scores, risk assessment, and suggested moderation actions.

## ✨ Features

### Core Features

- **Real-time Text Analysis** - Instant content classification
- **Multi-category Detection** - Identifies 5 different content types
- **Confidence Scoring** - Shows accuracy percentage for each prediction
- **Risk Level Assessment** - Low/Medium/High risk indicators
- **Keyword Extraction** - Highlights important words from the text
- **Suggested Actions** - Provides moderation recommendations

### Technical Features

- **RESTful API** - Easy integration with other applications
- **Interactive Dashboard** - User-friendly web interface
- **Responsive Design** - Works on desktop and mobile devices
- **Visual Analytics** - Charts and progress bars for better understanding
- **Server Status Monitor** - Real-time backend connection status

## 🛠 Technology Stack

### Backend

| Technology       | Purpose                     |
| ---------------- | --------------------------- |
| **Python 3.8+**  | Core programming language   |
| **Flask**        | Web framework for API       |
| **Scikit-learn** | Machine learning library    |
| **NLTK**         | Natural language processing |
| **Pandas**       | Data manipulation           |
| **Joblib**       | Model persistence           |

### Frontend

| Technology       | Purpose                |
| ---------------- | ---------------------- |
| **HTML5**        | Structure              |
| **CSS3**         | Styling and animations |
| **JavaScript**   | Interactivity          |
| **Bootstrap 5**  | Responsive design      |
| **Chart.js**     | Data visualization     |
| **Font Awesome** | Icons                  |

## 💻 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Edge)

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <your-repository-url>
cd content-analysis-platform

```
