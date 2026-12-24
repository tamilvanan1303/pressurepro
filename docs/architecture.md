# Architecture
```mermaid
flowchart TD
  UI[React] --> API[FastAPI + auth]
  API --> SIM[Simulation engine] --> SCORE[Scoring] --> ADAPT[Adaptive pressure engine]
  SCORE --> ML[ML prediction] --> ADAPT
  ADAPT --> COACH[AI coach]
  API --> DB[(PostgreSQL)]
  CAM[Camera, optional] -. metrics only .-> SCORE
  MIC[Microphone, optional] -. metrics only .-> SCORE
```
## Rules for later phases
- Task performance drives progression. Camera and mic are supplementary and never raise pressure.
- The server computes scores; the coach LLM only explains stored results.
- The user's intensity limit caps the engine. ML advises; safety rules decide.
- Raw audio and video are not stored.
