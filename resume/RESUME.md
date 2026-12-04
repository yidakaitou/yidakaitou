# Jefred Zhou

**Zhou Yichen**

**AI Systems Engineer | LLM Infrastructure | Agent Reliability & Evaluation**

Urumqi, China - Open to Remote Contract / Full-Time Opportunities
Email: start.fly.to@gmail.com
Alternate Email: start.fly.to@qq.com
GitHub: https://github.com/yidakaitou

## PROFESSIONAL SUMMARY

Independent AI systems developer focused on LLM infrastructure, agent reliability, automated evaluation, and Python-based engineering.

Hands-on experience deploying large-scale Mixture-of-Experts models, building agent execution and validation pipelines, designing deterministic evaluation frameworks, and investigating failure modes in language models.

Experienced in using AI coding agents as engineering execution assistants while retaining responsibility for technical decisions, system architecture, validation criteria, and result analysis.

Interested in AI infrastructure, LLM evaluation, agent engineering, and AI reliability roles.

## TECHNICAL PROJECTS

### 1. LLM Reliability Evaluation & Agent Execution Framework
**Independent Research & Engineering Project**

- Designed controlled experiments to evaluate LLM reasoning, planning, execution, confidence calibration, and memory reliability.
- Built Python-based external execution mechanisms to separate model-generated plans from deterministic program execution.
- Evaluated multi-step algorithmic tasks, including non-commutative operations, reverse operations, and BFS-based planning.
- Demonstrated that external BFS planning achieved 100% accuracy on a 12-task benchmark, compared with 16.7% for direct model planning.
- Evaluated a 24-task three-operation benchmark: model-generated execution achieved 33.3% accuracy, while external Python execution achieved 100%.
- Designed evidence-based memory gates to prevent unsupported information from entering persistent memory.
- Compared self-consistency, self-reported confidence, and evidence-threshold strategies. The evidence-based gate blocked all unknown cases in a six-case test without rejecting known cases.
- Evaluated confidence calibration on 857 samples: high-confidence predictions (0.8+) achieved 87.0% accuracy, compared with 24.1% for lower-confidence predictions.
- Investigated memory contamination, retrieval consistency, incorrect knowledge updates, and generalization failures.

**Environment:** Python, algorithm evaluation, deterministic execution, LLM benchmarking, agent reliability, evidence validation.
### 2. Python Algorithm Evaluation
**Independent Engineering Project - https://github.com/yidakaitou/python-algorithm-evaluation**

- Built a three-stage benchmark (plan -> execute -> verify) that scores planning and execution separately instead of collapsing them into one accuracy number.
- Found that on 24 three-operation tasks, plan accuracy was 0.208 while direct execution stayed at 0.958 - the model omits a step when serializing a plan, yet still computes the answer correctly.
- Documented that the assumed "plans well, executes badly" pattern reversed under a different prompt format, and reported the reversal rather than tuning the prompt until the expected number appeared.
- 16 unit tests covering the oracle and the BFS planner; the whole suite runs offline.

**Environment:** Python, pytest, Ollama / DeepSeek API, BFS search.
### 3. Qwen3 Agent Behavior Adaptation & Long-Run Reliability Testing
**Independent Engineering Project**

- Developed a system-level behavior adaptation framework around Qwen3-4B, integrating agent orchestration, prompt control, and execution validation.
- Iteratively refined the system through 44 development versions and 35 server scripts.
- Conducted a 100-round evaluation with zero system errors and zero empty responses; observed one instance of English-language leakage.
- Measured response latency at approximately 1.33 seconds p50 and 2.12 seconds p95.
- Conducted a 2,675-round, three-hour continuous run without crashes or observed data drift.
- Evaluated sequence processing, confidence calibration, and abstention behavior.
- Separately experimented with Qwen3-1.7B LoRA fine-tuning using 899 real conversational samples, identifying mild overfitting through training and validation loss comparison.

**Environment:** Python, Qwen3, LLM evaluation, agent orchestration, LoRA, reliability testing.
### 4. Autonomous Research Agent
**Independent Engineering Project - https://github.com/yidakaitou/research-agent**

- Built a runnable agent that takes a research goal, gathers web evidence through validated tool calls, and produces a cited report verified against the evidence actually collected.
- Separated decision from execution: the LLM emits one JSON action per step, and the runtime validates the tool name and argument schema before execution, so an unknown tool is a hard failure rather than a retry.
- Implemented atomic checkpointing that writes intent before execution and result after, so a killed run resumes without assuming the in-flight step succeeded.
- Verified crash recovery by killing the process at step 2 and resuming to completion at step 7, with the final report still passing groundedness checks.
- Added a programmatic verification layer that rejects reports citing sources the agent never fetched, separating provenance from plausibility.
- Selected the verification approach empirically: on a six-question test set (four unanswerable, two known), self-consistency intercepted 50%, self-reported confidence 25%, and an external evidence gate 100% with zero false rejections. Stable fabrications score highest on self-consistency, which is why that signal fails.
- Tested abstention separately: the model declined 33% of unanswerable questions unprompted and 100% when instructed, showing the higher number is instruction-following rather than knowledge-boundary detection.
- Documented four real bugs found during construction, including a side-effect aliasing bug where the tool returned success but the run state never received the report.

**Environment:** Python, DeepSeek API, JSON schema validation, atomic checkpointing, HTTP tooling.
### 5. Spiking Neural Network Research & Evaluation
**Independent Research Project**

- Developed and evaluated a 109M-parameter spiking neural network for emotion classification.
- Achieved 80.8% accuracy under balanced sampling, with a macro recall of 66.3%.
- Investigated class imbalance, contextual information, ensemble methods, and knowledge distillation.
- Compared external transformer classification with internal spiking representations.
- Identified limitations in internal emotion representation and attractor-state collapse during recurrent self-driven experiments.

**Environment:** Python, neural networks, spiking neural networks, model evaluation, experimental analysis.
### 6. Large-Scale MoE Deployment & Autonomous Security Analysis Pipeline
**Independent Engineering Project**

- Led the deployment of MiMo-V2.6-Flash-RL, a 309B-parameter MoE model with 15B active parameters, using vLLM and 2-GPU tensor parallelism.
- Configured FP8 inference, a 65,536-token context window, and concurrency of 4.
- Deployed 162 GiB of model weights across 66 shards, implementing SHA-256 integrity verification before model serving.
- Achieved approximately 129 tokens/sec after warm-up; distinguished kernel compilation and cache initialization effects from steady-state inference performance.
- Built an automated security analysis pipeline integrating LLM inference, structured JSON outputs, browser automation, and programmatic validation.
- Designed architecture-level execution safeguards, including action allowlists, bounded GET requests, execution intervals, and step limits.
- Implemented differential security testing for SQL injection, IDOR, path traversal, and SSRF.
- Built a programmatic claim-verification mechanism to distinguish confirmed findings from fabricated or unsupported claims.
- Used an AI Agent as an execution assistant while directing deployment decisions, validation requirements, and technical evaluation.

**Environment:** Python, vLLM 0.34.0, PyTorch 2.14.0, CUDA 13, FP8, MoE, Tensor Parallelism.
### 7. Xunshou - Industrial Equipment Monitor
**Independent Engineering Project - https://github.com/yidakaitou/xunshou**

- Built a Windows shop-floor monitoring system for CNC machines, designed around the constraint that the operator must not be able to stop collection.
- Implemented three data defenses before trusting a reading: out-of-range values become "invalid" rather than silently "normal", state changes require N consecutive readings, and identical alarms have a cooldown window.
- Wrapped the collector as a Windows service using pure ctypes (no pywin32), so it runs under SYSTEM, survives logout, and restarts automatically if killed.
- Added three-tier exit protection: tray minimize, local admin password, and a remote approval code for when the administrator is off-site.
- Integrated an optional LLM assistant over any OpenAI-compatible endpoint, restricted to HTTPS or localhost, which allows a local Ollama instance while blocking an SSRF pivot; the module is silent when unconfigured.
- Fixed a proxy-routing bug in the LLM client: urllib forwarded 127.0.0.1 requests to the system proxy and returned 400, a failure that only appears on machines with a proxy configured.

**Environment:** Python, PySide6, SQLite, Windows service API (ctypes), DPAPI, Ollama, Nuitka.
### 8. AI Video Generation Pipeline
**Independent Engineering Project - https://github.com/yidakaitou/ai-video-pipeline**

- Built an end-to-end generation pipeline orchestrating four model families: Flux (image), Wan 2.2 / LTX-2.5 (video), TRELLIS.2 (3D), and Blender (render).
- Implemented a routing layer that reads a shot-list JSON, dispatches each shot type to the appropriate expert model, submits the workflow, runs QC, and retries with a new seed on failure.
- Benchmarked the video models at fixed output specs: LTX-2.5 produced 1080p in 105 s at ~USD 0.03 per clip, versus 2.8 hours for Wan 2.2 at the same resolution.
- Identified superlinear degradation in Wan at 1080p (2.25x pixels produced 4.3x runtime) caused by a ~720p training-resolution ceiling.
- Built a QC layer over motion magnitude, frozen-frame ratio, and optical-flow blockiness, then found that the reference human-shot footage had a 55% frozen-frame ratio - inverting the naive "lower is better" threshold.
- Corrected a prior cost claim from 95x to the actual 35-40x by normalizing clip length and step count before comparison.
- Documented seven open gaps (clip concatenation, character consistency, uncalibrated QC thresholds) rather than presenting the pipeline as complete.

**Environment:** Python, ComfyUI, Flux, Wan 2.2, LTX-2.5, TRELLIS.2, Blender, ffmpeg, Real-ESRGAN.
## TECHNICAL SKILLS

**Programming & Execution**
- Python
- Algorithm implementation and analysis
- Automated testing and deterministic execution
- Structured data processing and validation

**LLM & Agent Engineering**
- LLM inference and serving
- Mixture-of-Experts deployment
- Agent workflows and tool orchestration
- Prompt and context engineering
- Memory retrieval and evidence validation
- Agent reliability and failure analysis
- Long-term memory: retrieval, consolidation, evidence-gated promotion

**Infrastructure & Evaluation**
- vLLM, PyTorch, CUDA
- FP8 inference and tensor parallelism
- SHA-256 integrity verification
- Benchmark design and quantitative evaluation
- Latency and long-run stability testing
- Security testing and programmatic claim verification

**Evaluation & Measurement**
- Agreement and consistency statistics (macro recall, per-class breakdown)
- Calibration metrics (ECE, Brier, reliability bins) and discrimination analysis
- Repeated-run stability: drift detection, variance across seeds, long-run soak tests
- Reproducibility: deterministic oracles, regenerated results files, offline test suites
- Experiment logging: pinned model and config per run, versioned evaluation assets
- Dataset preparation: format checks, de-identification, schema validation

**Generative Media & Workflow Orchestration**
- ComfyUI workflow design and model routing
- Text-to-image, image-to-video, image-to-3D pipelines
- Flux, Wan 2.2, LTX-2.5, TRELLIS.2, Blender
- ffmpeg post-processing and clip assembly
- Automated QC for generated video (motion, freeze, optical-flow blockiness)

## EDUCATION

**Diploma Program - Aircraft Electromechanical Equipment Maintenance**
Currently pursuing diploma studies
Expected completion: June 2030

## LANGUAGES

- Chinese: Native
- English: Technical documentation reading; written communication with assistance

## GITHUB

- Python Algorithm Evaluation: https://github.com/yidakaitou/python-algorithm-evaluation
- LLM Reliability Evaluation: https://github.com/yidakaitou/llm-reliability-eval
- Spiking Neural Network Research: https://github.com/yidakaitou/spiking-emotion

Additional project materials and experimental records available upon request.
