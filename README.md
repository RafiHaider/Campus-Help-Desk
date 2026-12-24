# Electronics \& Robotics Help Desk

## AI-Powered Technical Assistant



### 1. Project Overview



The Electronics \& Robotics Help Desk is an AI-powered technical assistant developed using Python and Streamlit.



The application helps users understand electronics, robotics, and computer vision concepts. It uses Retrieval-Augmented Generation (RAG) to retrieve information from technical PDF documents and AI Agent tools to perform calculations.

## 🚀 Live Application

**Try Campus Help Desk here:**

[Open Campus Help Desk](https://campus-app-desk-dkf8s5yafcbmscgnmxkrmc.streamlit.app/)

The application is deployed on Streamlit Community Cloud.

## Application Screenshots

### 1. Home Page

<img width="959" alt="Campus Help Desk Home Page" src="https://github.com/user-attachments/assets/ea9677c2-346b-43e5-a836-ca982020f45a" />

### 2. AI-Generated Answer

<img width="959" alt="Campus Help Desk AI Answer" src="https://github.com/user-attachments/assets/64ff5cd4-6bc1-41a9-a0c3-f218b4de6961" />

### 3. Retrieved Document Sources

<img width="959" alt="Campus Help Desk Retrieved Sources" src="https://github.com/user-attachments/assets/35f4ee45-7956-49dc-834e-10b8c4148618" />



### 2. Main Features



- Technical question answering.

- PDF document retrieval.

- Source references for retrieved information.

- Ohm's Law calculations.

- Current and power calculations.

- HC-SR04 ultrasonic distance calculations.

- Save Calculation Note functionality.

- Interactive Streamlit user interface.



### 3. Technologies Used



- Python

- Streamlit

- Retrieval-Augmented Generation (RAG)

- AI Agents

- MCP Tools

- PDF Processing

- Sentence Transformers

- BM25 Search

- Hybrid Search



### 4. Project Documents



The application uses technical documents related to:



- HC-SR04 Ultrasonic Sensor

- ESP32-S3 Microcontroller

- OpenCV Computer Vision

- TB6612FNG Motor Driver



### 5. Group Members and Responsibilities



| Group Member | Responsibilities |

|---|---|

| Rafi Haider | MVP development, Streamlit integration, application functionality, and internal testing. |

| Muhammed Bilal | Evaluation, performance analysis, testing results, and improvement identification. |

| Khuaima Ahmad | Project documentation, README preparation, and presentation. |



### 6. Individual Understanding Questions and Answers



Each group member should understand their assigned responsibilities and the overall project.



#### A. Rafi Haider – Development and MVP



**Q1. What is Streamlit, and why is it used in this project?**



Answer: Streamlit is a Python framework used to create interactive web applications. It is used to provide a simple interface for users to interact with our AI assistant.



**Q2. What is Retrieval-Augmented Generation (RAG)?**



Answer: RAG is a technique that retrieves relevant information from external documents and provides that information to an AI model to generate a more relevant answer.



**Q3. How does the application retrieve information from PDF documents?**



Answer: The application extracts text from PDF files, divides it into smaller chunks, converts the text into embeddings, and searches for relevant information when a user asks a question.



**Q4. What is the purpose of the `search\_documents` tool?**



Answer: It searches the stored technical document chunks and returns relevant information to help answer the user's question.



**Q5. How does the Ohm's Law calculator work?**



Answer: It uses Ohm's Law, V = I × R, to calculate voltage, current, or resistance. It can also calculate electrical power using P = V × I.



**Q6. What is the purpose of the HC-SR04 distance calculation tool?**



Answer: It calculates the distance measured by the HC-SR04 ultrasonic sensor using the echo time. The approximate formula is Distance (cm) = Echo Time (µs) / 58.



**Q7. How does the Streamlit application communicate with AI Agent tools?**



Answer: The application sends user requests to the AI agent. The agent can select an appropriate tool, execute it, receive the result, and return a response to the user.



#### B. Muhammed Bilal – Evaluation and Performance



**Q1. What is software testing?**



Answer: Software testing is the process of checking an application to identify errors and verify that its features work as expected.



**Q2. What is the difference between functional testing and performance testing?**



Answer: Functional testing checks whether application features work correctly. Performance testing evaluates factors such as response time, speed, and resource usage.



**Q3. How were the 15 internal test cases performed?**



Answer: The developer tested the application using different technical questions, calculations, PDF retrieval requests, and AI agent tools. The results were recorded to identify successful operations and problems.



**Q4. What does retrieval accuracy mean?**



Answer: Retrieval accuracy describes how effectively a system finds relevant information from its stored documents in response to a user's question.



**Q5. What is the System Usability Scale (SUS)?**



Answer: SUS is a standard questionnaire containing 10 statements used to measure how easy a system is to use. Its responses are converted into a usability score from 0 to 100.



**Q6. What problems were identified during testing?**



Answer: Some technical answers contained inaccuracies, one OpenCV thresholding question was not answered successfully, sources were missing in one combined test, and some mathematical expressions had formatting problems.



**Q7. How can the accuracy of RAG responses be improved?**



Answer: Accuracy can be improved by using better document chunking, relevant embeddings, effective retrieval methods, reliable source references, and checking generated answers against retrieved information.



#### C. Khuaima Ahmad – Documentation and Presentation



**Q1. What is the main objective of this project?**



Answer: The main objective is to develop an AI-powered assistant that helps users understand electronics, robotics, and computer vision topics using technical documents and calculation tools.



**Q2. What are the major components of the application?**



Answer: The main components are the Streamlit interface, RAG document retrieval system, technical PDF documents, AI agent, and calculation tools.



**Q3. Which technologies were used in the project?**



Answer: Python, Streamlit, RAG, sentence-transformer embeddings, BM25 search, hybrid search, and MCP-based AI agent tools.



**Q4. What is the role of technical PDF documents?**



Answer: Technical PDFs provide reference information about sensors, microcontrollers, motor drivers, and computer vision. The RAG system retrieves relevant content from these documents.



**Q5. What are the main features of the application?**



Answer: The application supports technical question answering, PDF retrieval, source references, electrical calculations, ultrasonic distance calculations, and saving calculation notes.



**Q6. What improvements are required before deployment?**



Answer: Retrieval accuracy, answer reliability, source display, mathematical formatting, and response consistency need further improvement. Formal user evaluation should also be completed.



**Q7. What are the limitations of the current system?**



Answer: The system may sometimes retrieve incomplete information, generate inaccurate technical answers, miss relevant sources, or display mathematical expressions incorrectly.



### 7. How to Run the Application



1. Open the project directory.

2. Activate the Python virtual environment.

3. Run the following command:



```bash

streamlit run app.py

```



4. Open the local URL displayed in the terminal, usually:



```text

http://localhost:8501

```



### 8. Testing and Evaluation



A total of 15 internal test cases were performed by the project developer.



Testing covered:


- Technical document retrieval.

- Electronics calculations.

- Ultrasonic distance calculations.

- AI Agent tool execution.

- Calculation note saving.

- Response quality and source availability.



**Internal Testing and Formal User Evaluation are two separate activities.**



The 15 test cases represent internal developer testing. They are not counted as five independent user sessions.



The formal evaluation involving five independent users, their consent, and the System Usability Scale (SUS) questionnaire is pending.



No formal SUS score, five-user success rate, or participant satisfaction result is claimed at this stage. These results will be added after actual user sessions and questionnaire responses are collected.



### 9. Identified Issues and Improvements



| Issue | Proposed Improvement | Priority |

|---|---|---|

| Technical answer inaccuracies | Improve answer grounding and verify retrieved information. | High |

| OpenCV thresholding answer not found | Improve document retrieval and question matching. | High |

| Sources missing in a combined test | Ensure relevant document sources are displayed consistently. | High |

| Mathematical formatting problems | Improve equation rendering. | Medium |

| Repeated response content | Improve response handling and conversation context. | Medium |



### 10. Future Work



- Improve document retrieval accuracy.

- Improve answer reliability and technical grounding.

- Display relevant sources consistently.

- Improve mathematical formatting.

- Reduce repeated responses.

- Complete five independent user sessions.

- Collect consent and SUS questionnaire responses.

- Analyze evaluation results.

- Deploy the application after final testing.



### 11. Conclusion



The Electronics \& Robotics Help Desk combines document-based question answering and AI Agent tools in a Streamlit application.



Internal testing demonstrated that the application can retrieve technical information, perform electrical calculations, calculate ultrasonic sensor distances, and save calculation notes.



Some limitations were also identified, particularly in retrieval accuracy, source availability, and mathematical formatting.



Further improvements and formal user evaluation are required before final deployment.



---



**Project:** Electronics \& Robotics Help Desk – AI-Powered Technical Assistant  

**Team Members:** Rafi Haider, Muhammed Bilal, Khuaima Ahmad  

**Project Phase:** Week 12  

**Internal Test Cases:** 15  

**Formal User Evaluation:** Pending



---

## Week 13: MLOps

- **Reproducible:** Pinned runtime (`requirements.txt`) and dev/CI (`requirements-dev.txt`) dependencies; `.env.example` committed, `.env` and `*.db` ignored; `pytest.ini` configured; clean-environment `.venv` install and import verified (`ok`).
- **Tracking:** `scripts/run_eval.py` logs real runs to MLflow SQLite backend (`sqlite:///mlflow.db`, experiment `product-evals`, run named by Git commit `cdf1366`). Two live runs compared: baseline `TOP_K=4` (`accuracy=1.0`, `refusal_accuracy=1.0`, `latency_p95_s=53.164s`) vs `TOP_K=6` (`accuracy=1.0`, `refusal_accuracy=1.0`, `latency_p95_s=57.053s`). Baseline frozen in `evals/baseline.json`.
- **Container:** `Dockerfile` (`python:3.12-slim`, non-root `appuser`, layer-cached `requirements.txt`, `HEALTHCHECK` calling `healthcheck.py`, bound to `0.0.0.0:8501`). Local Docker daemon not installed; CI `image` job builds `helpdesk:ci` on GitHub runners.
- **CI:** `.github/workflows/ci.yml` runs `pytest -q` (6 fast keyless tests passing), `scripts/run_eval.py --out evals/metrics.json --no-mlflow`, `scripts/check_regression.py evals/metrics.json evals/baseline.json`, and `docker build -t helpdesk:ci .`. Red/green GitHub Actions run links pending branch PR test (with `LLM_API_KEY` repository secret set).
- **Monitoring:** Structured JSON logs to `stdout` (`monitoring/logs.py`) with no question text or PII, invoked inside `product.answer()` and `app.py`; drift report (`monitoring/drift.py`, `scripts/run_drift.py`) verified: `stable` (`PSI 0.010`), `watch` (`PSI 0.142`), and `ALERT` (`PSI 0.691`).
- **Architecture:** Diagram below; ADRs in `docs/adr/` ([ADR 001](docs/adr/001-llm-provider-and-fallback.md), [ADR 002](docs/adr/002-evaluation-gate-and-cadence.md)).

### System Architecture & Failure Handling

```mermaid
flowchart LR
    U[User Browser] -->|HTTP :8501| ST[Streamlit app.py]
    ST -->|Local Python call| PR[product.py Agent]
    PR -->|HTTPS POST /chat/completions\nTimeout: 30s | Retry: SDK default\nFallback: error message + log| LLM[Groq API openai/gpt-oss-20b]
    PR -->|stdio subprocess\nFallback: error message + log| MCP[product_server.py MCP]
    MCP -->|Local file read| PDF[(documents/*.pdf)]
    MCP -->|Local CPU encode\nFallback: refuse if sim < 0.40| EMB[MiniLM-L12-v2]
    PR -->|JSON stdout| LOGS[monitoring/logs.py]
    ST -->|Masked feedback| FB[(feedback.jsonl)]
    HC[healthcheck.py] -->|GET :8501/_stcore/health\nTimeout: 5s | Retries: 3| ST
```

### Part 1–5 Lab Notes

- **Part 1 (API change & secrets):** `mlflow` 3.x removed default support for the legacy `./mlruns` file store (replaced by `sqlite:///mlflow.db`). Runtime dependencies live in `requirements.txt`; dev/CI tools (`pytest`, `mlflow`, `scipy`) live in `requirements-dev.txt`. Configuration (`PROVIDER`, `MODEL`) lives in `.env` locally (template in `.env.example`), and `LLM_API_KEY` lives in local `.env` (gitignored), Streamlit secrets, or GitHub Actions repository secret `LLM_API_KEY`.
- **Part 2 (MLflow tracking):**
  - Run commands:
    - `python scripts/run_eval.py --out evals/metrics.json`
    - `cp evals/metrics.json evals/baseline.json`
    - `mlflow ui --backend-store-uri sqlite:///mlflow.db`
  - **Baseline (`TOP_K=4`, commit `cdf1366`):** `n=7`, `accuracy=1.0`, `answerable_accuracy=1.0`, `refusal_accuracy=1.0`, `latency_p95_s=53.164s`.
  - **Experiment 2 (`TOP_K=6`, commit `cdf1366`):** `n=7`, `accuracy=1.0`, `answerable_accuracy=1.0`, `refusal_accuracy=1.0`, `latency_p95_s=57.053s`.
  - **Comparison:** Both achieved 7/7 (`1.0`), so `TOP_K=4` is preferred because it is slightly faster (`53.164s` vs `57.053s` p95). The difference in accuracy is `0.0`, which is well inside the wide Week 9 binomial interval for `n=7` (we should expand `evals/questions.csv` to separate finer quality differences).
  - **Quality gate:** Verified `python scripts/check_regression.py evals/metrics.json evals/baseline.json` passes (`accuracy: 1.0`, `refusal_accuracy: 1.0`), and fails with exit code `1` when accuracy/refusal drops.
- **Part 3 (Container layer caching):** Copying `requirements.txt` and running `pip install` before `COPY . .` caches the heavy dependency layer (`torch`, `sentence-transformers`, `streamlit`). Editing `app.py` only invalidates the final `COPY . .` layer (fast rebuild). Moving `COPY . .` above `pip install` invalidates the `pip install` layer on every code edit (slow full reinstall). Because Docker is not installed on this laptop, `.github/workflows/ci.yml` includes the `image` job to verify `docker build -t helpdesk:ci .` on GitHub's runners.
- **Part 4 (CI tolerances & links):**
  - Tolerances in `scripts/check_regression.py`: `accuracy` drop ≤ `0.05`, `refusal_accuracy` drop == `0.0` (must never invent ungrounded answers), `latency_p95_s` ≤ `1.5 × baseline + 0.5s`.
  - Red run (intentional refusal regression on a branch PR): `[add GitHub Actions link after push]`
  - Green run (reverted): `[add GitHub Actions link after push]`
  - Full evaluation runs on every push and PR across 7 questions to keep weekly Groq token cost low.
- **Part 5 (Drift report):** Verified with `python scripts/run_drift.py`:

```text
                    feature   psi  ks_stat   ks_p  level
question_length (no change) 0.010    0.049 0.0884 stable
  question_length (shifted) 0.691    0.345 0.0000  ALERT
           latency_s (+25%) 0.142    0.159 0.0000  watch
median length: 29 -> 43
```

  Real evaluation runs comparison (`TOP_K=4` baseline vs `TOP_K=6`, `n=7` each):

```text
     feature   psi  ks_stat   ks_p  level
question_len 0.000    0.000 1.0000 stable
   latency_s 6.093    0.429 0.5752  ALERT
```

  Because `n=7` is smaller than the 10 PSI quantile bins, PSI over-reacts to small timing shifts while the KS test (`ks_p=0.5752`) shows the latency difference is not statistically significant. On real live usage with larger samples, if `question_length` hits `ALERT`, inspect anonymized patterns, expand `evals/questions.csv` with representative queries, and re-check chunking/retrieval. If `latency_s` hits `watch`, investigate provider latency or MCP subprocess startup overhead.

### Team LinkedIn Post Draft

```text
Week 13: Electronics & Robotics Help Desk got serious about reliability.

- Every push runs our tests and evaluation
- A quality gate blocks changes that make answers worse
  (we broke it on purpose to prove it caught it)
- Runs anywhere in one container, with a health check
- Drift monitoring on real usage
#MLOps #Docker #GitHubActions #BuildInPublic
```

### Check Your Understanding (Week 13)

*Reference answers for team members (Rafi Haider, Muhammed Bilal, Khuaima Ahmad) to review and confirm individually:*

1. **Why is `requirements.txt` copied before the rest of the code in the Dockerfile?**
   Docker caches layers in order. Putting `COPY requirements.txt .` and `RUN pip install ...` before `COPY . .` lets Docker reuse the dependency layer when only application code changes, making rebuilds much faster.
2. **An SLO of 99.9% over 30 days allows how many minutes of failure?**
   `30 × 24 × 60 = 43,200` minutes; `(1 − 0.999) × 43,200 = 43.2` minutes of allowed downtime.
3. **Three components in a chain have 99.9%, 99%, and 99.9% availability. What is the whole product's availability?**
   `0.999 × 0.99 × 0.999 = 0.988021` (about `98.80%`).
4. **Reference shares `[0.5, 0.5]`, current `[0.3, 0.7]`. Compute the PSI.**
   `(0.3 − 0.5) × ln(0.3 / 0.5) + (0.7 − 0.5) × ln(0.7 / 0.5) ≈ 0.1695` (`watch`).
5. **A canary expects 16 errors and sees 20. Should you roll back?**
   No — for a Poisson count with mean 16, standard deviation is `sqrt(16) = 4`. Observing 20 is only `+1σ` above expected, which is within normal random variation. Keep monitoring before rolling back.
6. **Why must the API key never be copied into the Docker image?**
   Anyone with access to the image can inspect its layers and extract the key, deleting it in a later layer does not remove it from image history, and rotating a baked-in key forces rebuilding and redeploying the image. Inject secrets at runtime instead.
