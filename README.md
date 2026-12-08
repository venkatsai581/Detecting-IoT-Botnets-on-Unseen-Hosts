# Detecting IoT Botnets on Unseen Hosts

## Project Overview

The **Detecting IoT Botnets on Unseen Hosts** project focuses on preventing and detecting malicious botnet activities in Internet of Things (IoT) networks using a Two-Fold Machine Learning Approach.

IoT devices are increasingly vulnerable to cyberattacks, particularly botnet attacks that involve compromising multiple connected devices and using them to perform malicious activities such as Distributed Denial of Service (DDoS) attacks.

This project proposes a deep learning-based approach using the **ResNet-18 model** to identify scanning activities at an early stage and detect DDoS attacks. It aims to improve botnet detection and address the limitations of models that perform well only on their training datasets.

## Objectives

- Detect malicious botnet activities in IoT networks.
- Identify scanning activities during the early stages of attacks.
- Detect Distributed Denial of Service (DDoS) attacks.
- Analyse network traffic and identify suspicious behaviour.
- Improve detection across different datasets and previously unseen hosts.
- Enhance IoT network security using deep learning techniques.

## Tools & Technologies

| Category | Technology |
|---|---|
| Programming Language | Python |
| Deep Learning Model | ResNet-18 |
| Machine Learning Approach | Deep Learning |
| Frontend | Python, HTML, CSS, JavaScript |
| Backend | Django ORM |
| Database | MySQL |
| Database Server | WAMP Server |
| Operating System | Windows |

## Project Structure

```text
Detecting-IoT-Botnets-on-Unseen-Hosts/
│
├── Database/
│   └── Dataset and database-related files
│
├── a_two_fold_machine_learning_approach/
│   └── Main machine learning implementation
│
├── .idea/
│   └── IDE configuration
│
├── Datastructure.txt
│
└── README.md
```

## Project Specifications

- **Project Name:** Two-Fold Machine Learning Approach to Prevent and Detect IoT Botnet Attacks
- **Domain:** Internet of Things (IoT) and Cybersecurity
- **Programming Language:** Python
- **Algorithm:** ResNet-18
- **Approach:** Two-Fold Machine Learning Approach
- **Attack Types:** Scanning Attacks and DDoS Attacks
- **Traffic Analysis:** Inbound and Outbound Network Traffic

### Key Features

**1. Scanning Attack Detection**

Identifies scanning activities during the premature stage of botnet attacks to prevent attackers from proceeding to further attack stages.

**2. DDoS Attack Detection**

Uses a separate ResNet-18 deep learning model to identify Distributed Denial of Service (DDoS) attacks and detect IoT botnet activities.

**3. Dataset Generation**

Generates a generic dataset containing:
- 33 types of scanning attacks.
- 60 types of DDoS attacks.

**4. Dataset Integration**

Integrates scanning and DDoS attack samples from three publicly available datasets to improve attack coverage and model training.

**5. Inbound and Outbound Traffic Detection**

Supports the prevention and detection of botnet attacks involving both inbound and outbound traffic in IoT network environments.

**6. Detection on Different Datasets**

Evaluates the proposed approach against models trained on three different datasets to demonstrate its effectiveness beyond a single training dataset.

## Network Traffic Features

The project uses network traffic information to analyse communication patterns and identify suspicious activities.

| Feature | Description |
|---|---|
| Sender_IP | Source device IP address |
| Sender_Port | Source port |
| Target_Ip | Destination IP address |
| Target_Port | Destination port |
| Transport_Protocol | Network transport protocol |
| Duration | Connection duration |
| AvgDuration | Average connection duration |
| PBS | Packet-related statistical feature |
| AvgPBS | Average PBS |
| TBS | Traffic byte statistics |
| PBR | Packet-related statistical feature |
| AvgPBR | Average PBR |
| TBR | Traffic byte statistics |
| Missed_Bytes | Missed bytes |
| Packets_Sent | Number of packets sent |
| Packets_Received | Number of packets received |
| SRPR | Network traffic ratio feature |
| Prediction | Predicted classification |

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/venkatsai581/Detecting-IoT-Botnets-on-Unseen-Hosts.git
```

### 2. Open the Project Directory

```bash
cd Detecting-IoT-Botnets-on-Unseen-Hosts
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

If the repository contains a `requirements.txt` file, install the dependencies using:

```bash
pip install -r requirements.txt
```

Otherwise, install the packages required by the project source code.

### 6. Run the Project

Open the `a_two_fold_machine_learning_approach` directory and identify the main Python script or notebook.

Run the appropriate Python file:

```bash
python filename.py
```

Replace `filename.py` with the actual project entry-point filename.

*Note: The exact execution command and dependencies should be confirmed from the project source files.*

## Research Performance

The research document reports the following performance for the proposed Two-Fold Machine Learning Approach:

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 98.89% |
| Precision | 99.01% |
| Recall | 98.74% |
| F1-Score | 98.87% |

*Note: These are the results reported in the research document and are not independently verified results of every repository implementation.*

## Expected Outcome

The project aims to develop an intelligent IoT botnet detection system capable of:

- Identifying scanning attacks at an early stage.
- Detecting DDoS attacks using deep learning.
- Analysing network traffic to identify malicious behaviour.
- Improving botnet detection across different datasets.
- Helping prevent further stages of IoT botnet attacks.

## Applications

- IoT Network Security
- Botnet Detection
- Cyber Threat Detection
- DDoS Attack Detection
- Network Traffic Analysis
- Deep Learning-Based Cybersecurity

## Future Enhancements

- Integrate real-time IoT network traffic monitoring.
- Improve detection performance on previously unseen hosts.
- Develop a web-based network monitoring dashboard.
- Add visualisations for network traffic analysis.
- Evaluate additional deep learning models.

## Repository

**GitHub:** https://github.com/venkatsai581/Detecting-IoT-Botnets-on-Unseen-Hosts

---

**Note:** This project is intended for educational and research purposes in cybersecurity and defensive network analysis.
