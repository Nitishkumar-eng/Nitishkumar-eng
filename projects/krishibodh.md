# Krishibodh · Automated farming system

**Project brief · Arduino Uno, Raspberry Pi, C/C++ and Python**

Krishibodh combines an environmental control loop with image-based plant analysis. The Arduino handles sensor readings and actuator control. The Raspberry Pi processes plant images with OpenCV and PlantCV.

```mermaid
flowchart TD
    E[Growing environment] --> S[Environmental sensors]
    S --> U[Arduino Uno]
    U --> A[Actuators]
    A --> E
    E --> I[Plant images]
    I --> P[Raspberry Pi image analysis]
```

The feedback path lets the controller observe environmental changes after an actuator runs. Image processing is shown separately because an image-derived control signal is not established in this project record.

Useful reproduction data would include sensor calibration, control thresholds, actuator limits and representative input images. No crop-yield improvement or water savings are claimed here.
