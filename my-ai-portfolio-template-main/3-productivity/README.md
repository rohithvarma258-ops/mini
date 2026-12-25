# AI Productivity Samples

This folder contains three examples of using generative AI for study and project work.

## 1. Project summary – AI-29 Cricket Player Stats Analyst

The AI-29 Cricket Player Stats Analyst is a Streamlit application that helps users explore cricket statistics stored in a CSV file. Users can load the included sample data or upload their own CSV, view a format leaderboard and chart, ask natural-language questions, compare two players and generate a short match-preview note.

The application uses pandas to validate and filter the dataset and calculate displayed statistics. Groq is used to interpret questions and write explanations from selected rows. This separation helps keep numerical calculations grounded in the supplied data.

**Main features**
- CSV upload and validation.
- T20, ODI and Test format leaderboard.
- Charts for runs, wickets, strike rate and economy.
- Natural-language filtering through an AI-generated JSON filter.
- Player comparison and match-preview note.

**Limitations**
- The sample dataset is synthetic, not official real-world player data.
- The batting average field is a runs-per-match proxy because innings and dismissals are not included.
- AI-written explanations must be checked against the displayed CSV rows.

## 2. Professional email sample

**Subject: Submission of Generative AI Portfolio**

Dear Sir/Madam,

I have updated my Generative AI portfolio with five prompt-template examples, an AI coding demonstration, productivity samples and documentation for my AI-29 Cricket Player Stats Analyst mini-project.

I have also reviewed the application configuration and updated the Groq model setting. I will complete the live API test and update the test record after verifying the application.

Kindly review my portfolio and let me know if any further changes are required.

Thank you for your guidance.

Regards,  
Rohith Varma

## 3. Presentation slide outline – AI-29 Cricket Player Stats Analyst

### Slide 1 – Title
- AI-29 Cricket Player Stats Analyst
- Generative AI Mini-Project
- Student name and course

### Slide 2 – Introduction
- Cricket statistics are useful for understanding player performance.
- CSV files can contain many player records.
- The project provides a simple interface to explore the data.

### Slide 3 – Problem statement
- Manually filtering player records can take time.
- Users may find it difficult to compare multiple statistics.
- A simple question-based interface can make data exploration easier.

### Slide 4 – Objectives
- Load and validate cricket statistics from CSV.
- Display format-wise leaderboards and charts.
- Convert natural-language questions into structured filters.
- Compare players and create a data-grounded match note.

### Slide 5 – Proposed solution
- User uploads a CSV or selects the included sample.
- The application validates and prepares the data.
- The user asks a question or selects a comparison.
- Results are filtered with pandas and explained with AI.

### Slide 6 – System architecture
- User
- Streamlit interface
- Python application logic
- Pandas data validation and filtering
- Groq API for question interpretation and text explanation
- Results displayed in the interface

### Slide 7 – Technology stack
- Python
- Streamlit
- Pandas
- Groq API and Groq Python SDK
- Plotly / Streamlit charts
- CSV dataset

### Slide 8 – Main features
- CSV upload and preview
- Format leaderboard and charts
- Natural-language question analysis
- Player comparison
- Match-preview note

### Slide 9 – Testing and limitations
- Test valid and invalid CSV files.
- Test filters against the displayed data.
- Check AI explanations against source rows.
- Sample statistics are synthetic.
- Runs divided by matches is a proxy, not official batting average.

### Slide 10 – Conclusion
- The project combines data processing with generative AI.
- Pandas performs filtering and numerical calculations.
- AI helps interpret questions and explain selected records.
- Human verification remains important.

**Presentation note:** Keep the slides aligned with the actual application. Add screenshots of the running app and only report tests that you have personally completed.
