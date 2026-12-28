# ORBITGUARD
### Autonomous Multi-Agent Cyber Defense for Satellite Telemetry Networks

ORBITGUARD is a software-based satellite cyber defense system designed to detect abnormal satellite telemetry behaviour, investigate potential threats using multiple intelligent agents, assess risks, and recommend appropriate defensive responses.

The system uses NASA SMAP telemetry data and an LSTM Autoencoder-based anomaly detection approach, followed by a multi-agent investigation and decision-making pipeline.

## Project Architecture

The system consists of the following major components:

1. **Dataset Analysis and Preprocessing** – Loads and prepares satellite telemetry data.
2. **Anomaly Detection** – Uses an LSTM Autoencoder to identify abnormal telemetry patterns.
3. **Multi-Agent Investigation and Decision-Making** – Collects evidence, investigates suspicious behaviour, assesses risk, and plans responses.
4. **Safety Validation and Recovery Verification** – Validates proposed responses and verifies recovery in simulation.

## Multi-Agent Investigation

The investigation component includes four agents:

- Evidence Collection Agent
- Threat Investigation Agent
- Risk Assessment Agent
- Response Planning Agent

Proposed responses require safety validation and human approval before execution.

## Dataset

Primary dataset: NASA SMAP telemetry from the Telemanom benchmark.

The dataset contains satellite telemetry measurements and benchmark anomaly annotations.

Benchmark anomalies are not automatically confirmed cyberattacks.

## Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Pytest
- Plotly
- Git and GitHub
- GitHub Actions

## Running the Project

Clone the repository:

```bash
git clone https://github.com/Sankeerthanadileep/Satellite_Cyber_Defense.git
cd Satellite_Cyber_Defense
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

Run automated tests:

```bash
pytest -v
```

## Development and Deployment

The project uses a shared GitHub repository for collaboration.

GitHub Actions will be used for Continuous Integration, including automated testing. Continuous Deployment will publish approved changes to the hosted Streamlit application.

## Project Status

The project is under development. Individual components are being integrated into a unified satellite cyber defense application.

ORBITGUARD – Live Deployment