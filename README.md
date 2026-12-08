# Detecting IoT Botnets on Unseen Hosts

## Project Overview

The **Detecting IoT Botnets on Unseen Hosts** project focuses on identifying malicious botnet activities in Internet of Things (IoT) networks using Machine Learning techniques.

IoT devices are increasingly vulnerable to cyberattacks, particularly botnet attacks that can compromise multiple connected devices and use them to perform malicious activities such as Distributed Denial of Service (DDoS) attacks.

This project explores a two-fold machine learning approach to detect and prevent IoT botnet attacks, with an emphasis on identifying malicious network behaviour on previously unseen hosts.

## Objectives

- Detect malicious botnet activities in IoT networks.
- Analyse network traffic and identify suspicious behaviour.
- Apply machine learning techniques for botnet detection.
- Identify potential attacks involving previously unseen hosts.
- Improve IoT network security through intelligent detection.

## Technology Stack

- **Programming Language:** Python
- **Domain:** Cybersecurity and Internet of Things (IoT)
- **Approach:** Machine Learning
- **Data Processing:** Network traffic analysis
- **Development Environment:** Python IDE / Jupyter Notebook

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

## Network Traffic Features

The project documentation identifies the following network traffic features:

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

### 2. Open the Project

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

Install the dependencies specified by the project, if a requirements file is available:

```bash
pip install -r requirements.txt
```

If no requirements file exists, install the libraries required by the Python source files.

### 6. Run the Project

Open the `a_two_fold_machine_learning_approach` folder and follow the entry-point instructions in its Python scripts or notebooks.

Run the relevant Python script using:

```bash
python filename.py
```

Replace `filename.py` with the actual entry-point filename.

## Expected Outcome

The project aims to analyse IoT network traffic and distinguish malicious botnet activity from normal network behaviour.

The detection process is intended to help identify suspicious hosts and improve network security.

## Applications

- IoT Network Security
- Botnet Detection
- Cyber Threat Detection
- DDoS Attack Prevention
- Network Traffic Analysis
- Machine Learning-Based Cybersecurity

## Future Enhancements

- Integrate real-time IoT network traffic monitoring.
- Improve detection accuracy for unseen hosts.
- Develop a web-based monitoring dashboard.
- Add visualisations for network traffic analysis.
- Explore additional machine learning models.

## Repository

GitHub: https://github.com/venkatsai581/Detecting-IoT-Botnets-on-Unseen-Hosts

---

**Note:** This project is intended for educational and research purposes in cybersecurity and defensive network analysis.
