# Project Architecture

## Data Flow

IoT Sensor Data → Microsoft Fabric Eventstream → Eventhouse → KQL Database → Real-Time Dashboard

## Components

### 1. IoT Data Source
Provides incoming sensor data such as temperature and humidity readings.

### 2. Microsoft Fabric Eventstream
Captures and ingests streaming IoT data in real time.

### 3. Eventhouse
Stores incoming streaming data for analysis.

### 4. KQL Database
Uses KQL queries to analyse sensor readings and identify abnormal patterns.

### 5. Real-Time Dashboard
Displays sensor metrics and monitoring trends through visualizations.

## Workflow
1. Capture incoming IoT sensor data.
2. Ingest data through Eventstream.
3. Store streaming data in Eventhouse.
4. Analyse data using KQL.
5. Visualize results in the dashboard.
