# VMware Avi Load Balancer – Python Test Automation Framework

## Overview
This project implements a Python-based, YAML-driven automation framework
for interacting with a mock VMware Avi Load Balancer API.

## Features
- Configuration-driven design using YAML
- Modular framework architecture
- Parallel execution using ThreadPoolExecutor
- Mock SSH and RDP automation components
- Full API lifecycle validation

## Test Workflow
1. Pre-Fetcher: Fetch tenants, virtual services, service engines
2. Pre-Validation: Validate target Virtual Service is enabled
3. Task/Trigger: Disable the Virtual Service using PUT
4. Post-Validation: Verify the Virtual Service is disabled

## Target Virtual Service
backend-vs-t1r_1000-1

## How to Run
```bash
pip install -r requirements.txt
python main.py
