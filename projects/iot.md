# Zero Trust Framework for Secure IoT Network

**Team prototype · ESP32, MQTT, Flask and Socket.IO**

The prototype combines RFID-based access, motion sensing, temperature monitoring and local control of a door, fan and light. A Flask service connects the devices to a real-time dashboard through MQTT and Socket.IO.

```mermaid
flowchart TD
    S[RFID, PIR and DHT22] --> D[ESP32]
    D --> A[Servo, relay and indicators]
    D <-->|MQTT| B[HiveMQ Cloud]
    B <--> F[Flask service]
    F <-->|Socket.IO| W[Dashboard]
    F --> L[Hash-linked event log]
```

Local responses include alerts for unauthorized access, automatic relocking and temperature-driven fan control. The project explored AES-CBC command encryption, ML-KEM key generation and SHA-256 key derivation.

## Scope

This is a project overview. The encryption mode alone does not authenticate messages, and a hash chain alone cannot prevent replacement of an entire log. An independent security assessment would need to examine command authentication, replay handling, key lifecycle and the trust anchor for the event log. No credentials, device identifiers or deployment configuration are published here.
