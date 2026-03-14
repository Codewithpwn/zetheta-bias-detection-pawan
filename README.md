# CONFIDENTIAL – Property of Zetheta Algorithms Private Limited

This repository contains proprietary project work developed as part of the **Zetheta Behavioral Bias Detection Arena training program**.

Unauthorized access, copying, distribution, or publication of this code is strictly prohibited.

---

# Behavioral Bias Detection Arena

## Overview

The **Behavioral Bias Detection Arena** is a gamified financial decision-making simulator designed to help users recognize and overcome cognitive biases in trading and investment decisions.

The platform simulates simplified market conditions and analyzes player decisions to detect behavioral biases such as:

* Anchoring Bias
* Herding Behavior
* Confirmation Bias

Through gameplay and analytics feedback, users can improve their decision-making discipline and learn how behavioral psychology impacts financial markets.

---

# Project Objectives

The goal of this project is to create a **Minimum Viable Product (MVP)** that demonstrates:

* Behavioral bias detection
* Interactive market simulation
* Player decision analysis
* Gamified scoring system
* Visual analytics dashboard

This MVP aligns with the Zetheta **15-day rapid development framework**.

---

# Key Features

### Market Simulation

The system generates simulated market scenarios including:

* Asset price
* Market news
* Market sentiment
* Majority trader behavior

Players must make investment decisions based on this information.

---

### Behavioral Bias Detection

The system analyzes player decisions to detect common cognitive biases.

#### Anchoring Bias

Occurs when players rely too heavily on a reference price when estimating value.

#### Herding Bias

Occurs when players follow the majority decision instead of independent analysis.

#### Confirmation Bias

Occurs when players selectively interpret information to confirm existing beliefs.

---

### Gamified Scoring System

Players receive a score based on how rational their decisions are.

Features include:

* Bias penalty scoring
* Player XP accumulation
* Level progression mechanics

---

### Analytics Dashboard

The Streamlit dashboard provides:

* Market scenario display
* Player decision interface
* Bias detection feedback
* Visual analytics charts
* Player decision history

---

# Project Architecture

The project follows a modular architecture:

```
zetheta-bias-detection-pawan
│
├── frontend
│   └── dashboard.py
│
├── backend
│   ├── __init__.py
│   ├── bias_detector.py
│   ├── game_engine.py
│   ├── player_system.py
│   ├── scoring_engine.py
│   └── analytics_engine.py
│
├── data
│   └── player_history.csv
│
├── run_project.py
├── requirements.txt
└── README.md
```

---

# Technology Stack

| Component            | Technology           |
| -------------------- | -------------------- |
| Programming Language | Python               |
| UI Framework         | Streamlit            |
| Data Processing      | Pandas               |
| Visualization        | Matplotlib           |
| Simulation Engine    | Python Random Module |

---

# System Modules

## Game Engine

Simulates market conditions and generates trading scenarios.

**File**

```
backend/game_engine.py
```

---

## Bias Detection Engine

Detects behavioral biases from player decisions.

**File**

```
backend/bias_detector.py
```

---

## Player System

Manages player data including XP and level progression.

**File**

```
backend/player_system.py
```

---

## Scoring Engine

Calculates rational decision score and bias penalties.

**File**

```
backend/scoring_engine.py
```

---

## Analytics Engine

Generates visual analytics showing bias detection statistics.

**File**

```
backend/analytics_engine.py
```

---

## Dashboard

Streamlit interface that allows users to interact with the simulation.

**File**

```
frontend/dashboard.py
```

---

# Installation Guide

## 1. Clone the Repository

```
git clone <private repository link>
cd zetheta-bias-detection-pawan
```

---

## 2. Install Dependencies

```
pip install -r requirements.txt
```

---

## 3. Run the Application

```
streamlit run frontend/dashboard.py
```

---

## 4. Open in Browser

```
http://localhost:8501
```

---

# Example Workflow

1. Market scenario is generated.
2. Player estimates asset value.
3. Player chooses **Buy or Sell**.
4. Bias detection algorithm evaluates decision.
5. Score and feedback are displayed.
6. Analytics chart visualizes bias results.

---

# Security & Confidentiality

This project follows strict confidentiality rules set by **Zetheta Algorithms Private Limited**.

Mandatory conditions:

* Repository must remain **PRIVATE**
* Code must **not be published publicly**
* No code sharing on forums or social media
* All intellectual property belongs to **Zetheta Algorithms**

Failure to comply may result in project termination.

---

# Future Improvements

Potential enhancements for the full production system:

* Multiplayer trading competitions
* AI-driven adaptive difficulty
* Reinforcement learning bias detection
* Real-time financial market data integration
* Leaderboards and tournaments
* Advanced player analytics

---

# Educational Value

This project demonstrates how behavioral finance concepts can be applied to build interactive educational tools.

Users learn to:

* Recognize emotional trading decisions
* Identify cognitive biases
* Improve rational investment strategies
* Understand market psychology

---

# License

Proprietary software owned by:

**Zetheta Algorithms Private Limited**

All rights reserved.

This code is not open-source and may not be reused, distributed, or commercialized without written permission.

---

# Author

Developed as part of the **Zetheta Behavioral Bias Detection Arena training program**.

Student Developer
Pawan Bhokare

---

# Final Note

This project represents a **working MVP prototype** built within the rapid 15-day development cycle defined by Zetheta.

The goal is to demonstrate:

* concept feasibility
* bias detection logic
* gamified financial education
* interactive learning systems
