---
title: Research
permalink: /research/
description: Research themes, industry R&D and future directions of Muhammad Zeeshan, PhD, SMIEEE.
---

My research applies artificial intelligence to network security. The aim is intrusion detection and prevention that is adaptive, efficient and deployable inside the network, and that closes the gap between results on research benchmarks and behaviour in operational networks.
{: .lead}

## Research Themes

Each theme lists the related publications and the theses of students I supervise. Full student details are on the [Supervision](/supervision/) page, and full references on the [Publications](/publications/) page.
{: .note}

### 1. Intrusion and botnet detection for IoT and Industrial IoT

IoT and industrial networks carry high-volume, heterogeneous traffic, and detection has to run on constrained devices and inside the network path. This theme covers protocol- and feature-driven deep learning for intrusion detection, autoencoder-based and reinforcement learning-based detectors, and real-time SDN-based intrusion detection and prevention. It is my most established line of work: its two lead papers have been cited 284 and 214 times.

- **Publications:** IEEE Access ’22 (protocol-based DoS and DDoS detection on UNSW-NB15 and BoT-IoT, 284 citations); EURASIP JWCN ’21 (IoT intrusion detection from application and transport layer features, 214 citations); J. Franklin Inst. ’25 (parameter-based in-network IDS for IoT); CMC ’22 and HONET ’21 (R-IDPS, a real-time SDN-based IDPS for IoT); IJACSA ’21 (survey of SDN-based IDPS using manufacturer usage description); HONET-ICT ’19 (IoT intrusion detection with neural networks, 130 citations); ICoDT2 ’26 (hybrid LSTM-autoencoder for IIoT intrusion detection)
- **Student theses:** reinforcement learning-based intrusion detection for MQTT IoT networks with a hybrid DQN-LSTM (2026); hybrid LSTM-autoencoder intrusion detection for Industrial IoT (2025); twin LSTM autoencoders for IoT botnet detection (2025); IoT intrusion detection with a novel dataset (2024); malicious traffic detection in IoT networks (2020, 2023, 2024); parameter-based threat detection in network datasets (2022); Ph.D. on intelligent network security across networking datasets (in progress)

### 2. Phishing, URL and web security

Web-based attacks evade blacklists and signature filters, and adversaries now generate phishing URLs synthetically. This theme moves from feature engineering and ensembles to deep reinforcement learning and transformer models, and extends to web traffic control, browser forensics and SQL injection.

- **Publications:** ICACS ’26 (identifying website applications through zero-content URL classification); ICoDT2 ’26 (rule-driven network traffic filtering via proxy interception); JISA ’24 (forensic analysis of the web browser lifecycle)
- **Student theses:** a dual-tier attention fusion transformer for real and synthetic phishing URLs (2026); phishing detection with feature engineering and ensemble learning (2026); optimized deep reinforcement learning for phishing detection (2025); intelligent URL classification (2025); AI-based SQL injection detection (in progress)
- **Undergraduate projects:** an AI-driven web platform and browser extension for real-time phishing detection (in progress); URL classification using AI (2025); real-time phishing website detection (2023)

Journal versions of the transformer and reinforcement learning work are in preparation.

### 3. DoS, DDoS, man-in-the-middle and anomaly detection

Distinguishing related attack types, detecting spoofing with lightweight models, and building traffic datasets for training and evaluation. Related IoT work on DoS and DDoS detection is listed under theme 1.

- **Publications:** ICACS ’26 (machine learning framework for MITM ARP spoofing detection); FIT ’24 (Trans-GAN for multi-type anomaly detection in network traffic)
- **Student theses:** feature-optimized lightweight hybrid autoencoder for ARP-based man-in-the-middle detection (2025); feature-driven segregation of DoS and DDoS attacks (in progress)
- **Undergraduate projects:** a DDoS network traffic dataset for deep learning-based prediction and prevention (2026); anomaly detection (2022) and flow control (2023) using packet header information

### 4. Encrypted traffic, device and protocol identification

Most traffic is now encrypted, so security has to work from what remains observable: flow statistics, protocol behaviour and side channels. This theme covers encrypted traffic classification, covert channels such as DNS tunneling, and identification of IoT devices and protocols.

- **Publications:** AIIT ’25 (encrypted traffic classification with bidirectional LSTM and CNN); IEEE Access ’21 (survey of device identification and manufacturer usage description in IoT security, 77 citations); HONET-ICT ’19 (SNMP/MIB-based IoT control API)
- **Student theses:** encrypted traffic classification for network intelligence and security; detection of DNS tunneling attacks; IoT device classification and protocol identification from flow-level and protocol-level features (all in progress)

### 5. Malware, data protection and AI-driven security operations

Moving from detection towards investigation and response: robust malware detection, protection of sensitive data, cloud security, and AI agents that help analysts investigate incidents.

- **Publications:** HONET ’25 (adversarially hardened static Android malware detection); Multimed. Tools Appl. ’24 (hiding electronic patient records and watermarks in medical images); AIIT ’25 (secure synthetic image generation with self-attention GAN and blockchain)
- **Student theses:** multi-stage malware detection from MITRE ATT&CK technique sequences (in progress); latency-aware agentic AI for evidence-grounded investigation over enterprise logs (in progress); AI-powered cloud security (2026); holistic security for emerging network technologies (2026)
- **Undergraduate project:** dark web analytics (2022)

### 6. Wearable sensing and applied machine learning (collaborative work)

Interdisciplinary work with colleagues on human motion analysis from body-worn inertial sensors, for health monitoring and affective computing.

- **Publications:** Algorithms ’25 (Parkinson’s movement disorder detection and symptom identification); IEEE Sensors J. ’24 (detecting pre-impact fall causes); Appl. Sci. ’23 (affective states from human gait); IEEE Sensors J. ’20 (emotions from walking, using a chest-mounted smartphone)
- **Student theses:** Ph.D. on human motion analysis using body-mounted inertial sensors (in progress, co-supervisor); human gait analysis for smart health care (2023, co-supervisor); AI-based credit scoring (in progress)

## Industry Research and Development

From 2021 to 2025 I was R&D consultant and Principal Investigator with Valyrian Systems Inc., USA, on a network security system that was deployed and remains in service. My work covered the system design, protocol identification from raw traffic, and AI-based attack identification. I also trained the engineers who joined the project.

This work keeps my academic research grounded in the practical constraints of operational networks.

## Directions for the Next Three Years

- Move from narrow, dataset-specific models towards generalised, multi-task security intelligence that works across heterogeneous networks.
- Validate detection models on real traffic captures and synthetic adversarial scenarios, beyond public benchmarks.
- Publish cloud-specific and 5G benchmark datasets with a consistent attack taxonomy.
- Use agentic AI to support security investigation and response, grounded in evidence from enterprise logs.
- Model attacks as sequences of MITRE ATT&CK techniques for earlier, multi-stage detection.
- Secure and explainable AI-enabled IoMT frameworks for decision support in smart healthcare, under the MoHERI-funded project (2026 – 2028).
- Make detection robust to generated phishing content and adversarial inputs.

## Research Group

I have supervised 16 MS theses to completion, and currently supervise 8 MS and 2 Ph.D. students at NUST SEECS and Sohar University. See [Supervision](/supervision/) for every student, thesis and project.

## Earlier Research

- **Wireless mesh networks:** analytical models of packet loss probability, medium access behaviour, interference and capacity in multi-hop wireless networks (EURASIP JWCN ’16, ICNP ’13).
- **Cognitive radio networks:** spectrum handoff, routing and spectrum decision, channel assignment and on-demand routing (ICC ’12, VTC Fall ’13, NGMAST ’16, ICET ’10).
- **LTE:** scheduling and resource allocation for service-class support (WCNC ’12, FIT ’11, EURASIP JWCN ’13).
- **Wireless LANs, relays and sensor networks:** access point selection and load balancing in WiFi (HONET-ICT ’18), relay selection in WiMAX (IJACSA ’19), and clustering and routing for wireless sensor networks (EURASIP JWCN ’21).
- **Other contributions:** PCB escape routing algorithms (PeerJ Comput. Sci. ’21, IJACSA ’17, HONET-ICT ’17) and stereo camera depth calibration (IJACSA ’18).
