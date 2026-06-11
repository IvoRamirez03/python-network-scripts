# Python Network Automation Scripts

This repository serves as a centralized portfolio demonstrating the application of Python to automate routine network engineering tasks, accelerate configuration deployment, and streamline data collection across multi-vendor infrastructure.

The primary objective of this project is to transition traditional manual CLI operations into structured, reproducible infrastructure-as-code workflows.

## Features & Implementation Scope

The scripts contained in this repository leverage industry-standard automation libraries to address various network operations:

* **Automated Configuration Management:** Utilization of libraries such as Netmiko and Paramiko to establish secure SSH connections, execute mass configuration changes, and deploy template-based architectures across routers and switches.
* **State Verification & Parsing:** Implementation of TextFSM or Genie to parse unstructured CLI output into structured JSON data for programmatic validation of routing tables, interface states, and LLDP/CDP neighbors.
* **Automated Backup Ingestion:** Scheduled extraction of running configurations, utilizing cryptographic hashing (SHA-256) to verify configuration integrity over time.
* **Network Telemetry & Monitoring:** Execution of concurrent ICMP/TCP keepalive checks and SNMP polling modules to assess device availability and generate structured health logs.

## Prerequisites & Dependencies

To execute these scripts, the runtime environment requires Python 3.8+ and specific network-centric dependencies. It is recommended to isolate these within a virtual environment.

Key external libraries utilized:
* `netmiko` (SSH management and multi-vendor abstraction)
* `paramiko` (Low-level SSHv2 protocol implementation)
* `textfsm` (CLI syntax parsing engine)
* `scapy` (Packet manipulation and network discovery)

## Installation & Setup

1. Clone the repository to your local management host.
