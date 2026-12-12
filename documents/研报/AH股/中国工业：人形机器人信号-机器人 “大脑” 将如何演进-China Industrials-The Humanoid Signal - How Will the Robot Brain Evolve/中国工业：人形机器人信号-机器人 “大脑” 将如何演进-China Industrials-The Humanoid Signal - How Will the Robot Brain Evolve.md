# China Industrials | Asia Pacific

# The Humanoid Signal - How Will the Robot "Brain" Evolve?

The importance of the robot "brain" will rise in 2026 as model capability becomes the key differentiator. Architectures have yet to converge, while data and compute remain bottlenecks. Development is gradual, so deployment will proceed in steps.

# Key Takeaways

- Currently, the visual-language-action (VLA) approach dominates, with active research into new model architectures to advance the robot brain.
However, brain capability expansion is constrained by limited data scale and diversity, and insufficient compute, especially for real-time interactions.
We believe humanoid robotics will become a scale game, where structural advantages may widen the gap between leaders and laggards over time.

In our 2026 outlook, we listed 10 key highlights to monitor. In this series, we will provide further analysis of each.

VLA is currently the mainstream path for humanoid, but the road ahead is not smooth. Most domestic and global players have adopted VLA models and their robots are already capable of performing specific tasks. But we see barriers to broader general-purpose use, including understanding physical properties, handling long-horizon tasks, managing object/environment/task diversity, and reducing latency. That said, we think VLA will remain the main focus for most Chinese companies in the short term, with gradual improvement driven by stronger foundational VL models, the addition of thinking/reasoning modules, or reinforcement learning (RL) to improve outputs. Meanwhile, research institutions and AI labs are focusing more on novel model architectures, such as world models.

Data and compute bottlenecks persist. Multiple parallel paths are emerging to source robot training data, including improving simulation quality to reduce real robot data requirements for pretraining, building data factories to scale real robot datasets, and adopting egocentric video and cross-embediment data to maximize data availability. Compute is also a key hurdle; our checks indicate that even the latest Nvidia chips are insufficient for edge computing. Therefore, model size will likely remain small (~10B) in the near term.

Stepwise progress but fast product iteration: With constraints across model architecture, data, and compute, brain advancement will be gradual rather than driven by exponential breakthroughs. China players are taking a pragmatic approach by deploying robots across a wide range of specific tasks, collecting data to train the brain, and iterating body hardware in parallel to improve robot capabilities. We prefer supply chain component player LeaderDrive (688017.SS).

MORGAN STANLEY ASIA LIMITED+

# Sheng Zhong


# Carlos Chai


# Serena Chen


# Chelsea Wang


# CHINA INDUSTRIALS

Asia Pacific

Industry View

In-Line

# Previous reports:

2026 Outlook - Humanoids: Commercialization (21 Jan 2026)
The Humanoid Signal - Broad Verification (5 Feb 2026)

Morgan Stanley does and seeks to do business with companies covered in Morgan Stanley Research. As a result, investors should be aware that the firm may have a conflict of interest that could affect the objectivity of Morgan Stanley Research. Investors should consider Morgan Stanley Research as only a single factor in making their investment decision.

# For analyst certification and other important disclosures, refer to the Disclosure Section, located at the end of this report.

$+ =$ Analysts employed by non-U.S. affiliates are not registered with FINRA, may not be associated persons of the member and may not be subject to FINRA restrictions on communications with a subject company, public appearances and trading securities held by a research analyst account.

# Details

# Current Status, Constraints, and Potential Paths

The Visual-Language-Action (VLA) model is the mainstream paradigm, adapting large visual-language (VL) foundation models that map (image/video + instruction) to executable actions. Compared with traditional hierarchical robot models (where vision, language, and action are processed independently) or rule-based models, VLAs can interact more effectively with a changing physical world. Most key humanoid players use the VLA path, including Figure, Physical Intelligence (Pi), Galbot, Galaxea, X Square Robot, LimX, etc.

But what limits real-world adoption? Key challenges include understanding physical properties, handling long-horizon tasks, object/environment/task diversity, and latency. Current VLAs face significant perceptual limitations, struggling with changing environments, variable lighting, and complex backgrounds, and often fail on unseen tasks. Unlike large language/video models, robot models lack sufficient robotics data for training (discussed later). Also, Nvidia's Director of AI, Jim Fan, has expressed skepticism about VLAs. He believes VLAs (based on VLMs) prioritize language/knowledge, and are insufficiently physics-focused, limiting robots' ability to properly understand and interact with the real world.

# What is the industry doing to solve this?

- Further improvement of VLA models (focus of most humanoid integrators). Current VLA variants include modular/layered VLAs, end-to-end VLAs, and Visual-Language-Tactile Action (VLTA) models. We think this will continue to be the direction for most domestic players and prominent foreign players in the near term, with gradual improvements in:

1) Spatial reasoning, driven by stronger base foundation models (such as Alibaba's RynnBrain, UBTECH's Thinker), or addition of thinking/reasoning modules (modular architectures similar to LLM agenetic frameworks);
2) Output quality, enhanced through reinforcement learning (RL) with real world reward feedback (such as Physical Intelligence's latest $\pi^{*}0.6$ ).

- Novel model architecture (focus of research institutions and AI labs). Some have questioned whether the LLM scaling law applies to VLA models, suggesting that innovation in robot model architecture is instead needed. Nvidia's team launched DreamZero, a World Action Model (WAM) that learns physical dynamics by predicting future world states and actions. It achieved a 2x improvement in generalization to new tasks and environments compared with state-of-the-art VLAs. In China, Robbyant (a subsidiary of Ant Group) released similar work focusing on video-based world models.

Focus on task-specific models for near-term adoption: We think data and computing constraints will limit the emergence of general-purpose robots in the near term.

Consistent with our long-standing view, we expect humanoid industry development to follow a stepwise path: scenario-by-scenario gains. At the brain level, China integrators are more likely to prioritize object and environment generalization capability rather than task

generalization.

Exhibit 1: Key Technology Paths

<table><tr><td>Model Path</td><td>Description</td><td>Example</td></tr><tr><td>Modular/Layered VLA</td><td>Modular pipeline unifying vision, language &amp; action with separate planner and controller. The robot &quot;thinks&quot; (often in language) to make a plan, then a low-level policy executes it.</td><td>- Figure Helix 02
- Nvidia GR00T N1.6
- LimX COSA
- PsiBot R1
- Galaxea G0</td></tr><tr><td>End-to-End VLA</td><td>A single unified model that takes visual (and possibly language) input and directly outputs robot actions. No explicit intermediate steps – everything is learned jointly.</td><td>- X Square Robot</td></tr><tr><td>VLTA
(Vision-Language-Tactile-Action)</td><td>Combines sight, language understanding, and touch feedback to perform tasks requiring physical contact (e.g. precise manipulation) instead of vision alone.</td><td>- Paxini Omni VTLA</td></tr><tr><td>World Model</td><td>An internal predictive model of the environment&#x27;s dynamics. The robot &quot;imagines&quot; what will happen following a sequence of actions, without actually doing them, by simulating in its neural model.</td><td>- Nvidia DreamZero
- 1X World Model
- Robbyant LingBot VA</td></tr></table>


![](images/c084fe52f3475d7010a70119e93587a274027f135536daa655758804a690c4c6.jpg)
Exhibit 2: Modular/Layered VLA - G0 by Galaxea
Figure AI

Exhibit 3: End-to-End VLA-WALL-OSS by X Square Robot
![](images/3309db9df771c8afa09126967ac69701830e53b2bc6668b6e2021ceada6e3217.jpg)

Exhibit 4: Visual-Tactile-Language Model - Omni VTLA by Paxini
![](images/c1c2a78a0cf62b5ad96152a0eda291d925a10d6e39e2d4ec6048a6adcbae8cd1.jpg)

![](images/687ecc924db32854f95336cf8e3ceb6155431061697b91c48a185e5341b251e5.jpg)
Exhibit 5: Visual-Action - LingBot VA by Robbyant (subsidiary of Ant Group)

![](images/dd3411d8b2e4d462afaaddd58edd702d56b50bbd9687b56dffc9521942176967.jpg)

![](images/2d46782b65635099a70b520e0111f36b741fc2a71d275960fcaf311860ff73fc.jpg)
Robbyant


# Key Bottlenecks: Data and Compute

The key bottleneck for VLA models today is data scale and diversity. Achieving humanoid generalization requires enormous amounts of training data. Unlike LLMs, which benefit from internet-scale text, robotics data (vision, state, action, reward/outcome) remains limited for VLA training.

# Challenges with Current Data Collection Methods:

- Teleoperation: Labor-intensive, requires skilled operators and instrumentation (motion capture, VR rigs, sensors) plus expensive humanoid hardware. Corner cases are hard to create/capture. The marginal cost per hour of "good data" is high.
- Synthetic data: Quantity is huge but the Sim2Real gap persists. Contact physics, sensor noise, and long-tail environmental complexity are hard to model. High-fidelity simulation requires intensive compute.
- Learning from human videos: Internet video offers unmatched breadth, but it is not naturally aligned with robot control, lacking depth information, force feedback, and with embodiment constraints.

Exhibit 6: The data pyramid: Higher quality data is more scarce
![](images/029d1e9c823f271de060ec0789600487404b9e0533e79602044a35ce5fbc1e3c.jpg)

# What is the industry doing to solve this?

- Improving simulation data as a first step. While many argue that simulation cannot replace real-world data, it can help reduce the amount of real data needed for pretraining, followed by closing the loop with real-world fine-tuning. We see US players focusing more on this, particularly through Nvidia's Isaac Sim and GROOT Dream. Most Chinese players focus more on the solutions below, though Galbot is a key advocate of the simulation path.
- "Data factories" to scale teleoperation. With strong government support, China has been establishing many data collection centers, particularly in 2H25, aiming to build a data production pipeline: large humanoid fleets (100+ units) and workers performing standardized tasks, with automated labeling/verification. This is a key focus for domestic players such as UBTECH, Leju, Fourier, etc.
- High-quality motion capture with egocentric video. Instead of teleoperating expensive humanoids, some use high-fidelity motion-control gloves with egocentric cameras to capture manipulation data. Paxini operates a 12k sqm facility in Tianjin

capable of generating 90k trajectories per day.

- Cross-embodiment data models and emerging industry standards: In the industry's early stage, many believed that data collected on a specific humanoid only applied to that hardware. But the latest Nvidia N1.6 model integrates both simulated and teleoperation data across heterogeneous hardware, including Unitree G1, Fourier GR-1, Galaxea G1, Agibot Genie-1, and YAM arms (Exhibit 8). This data universality could increase the availability of high quality data.

![](images/ad00d624fa4527873ae494e26f793401bb91358d8333e794f339a4f41aea5702.jpg)
Exhibit 7: Nvidia GR00T N1.5 Data Mixture

![](images/72e393001ffff1e39ba8e542eaea0d7f9289530546a6fbafc5657e2fefffa46c.jpg)
Exhibit 8: Compared to Nvidia GR00T N1/N1.5, the latest N1.6 model includes more data from heterogenous robots (YAM arms, Genie, Unitree G1)

Compute is less discussed but critical for actual deployment: A key distinction from LLMs is that humanoid robots have to interact with the real world in real time; therefore, minutes of "thinking" time are not acceptable. Cloud computing is also impractical for robots due to latency constraints. This is one reason why robot models are usually under 10B parameters, compared with LLMs that reach tens or even hundreds of billions. Despite Nvidia's latest Thor chip offering 2,070 TFLOPS of performance, quite a few companies have mentioned it's not enough, according to our checks.

Long term game, a potential universal brain. We believe this will be critical for humanoid integrators over time, as model intelligence will become a more important competitive advantage than hardware alone. If a universal robot brain proves viable, the model (brain) landscape is likely to consolidate along two paths, as we discussed: 1) Independent model providers (analogous to Android for robots, led-by leading tech platforms); and 2) full-stack players with sufficiently large fleets to support fast model iteration. We expect more progress in this direction in 2026, led by tech giants, though it will remain at an early stage.

Scale advantage and data flywheel: We think humanoid robotics will become a scale game, with the gap between leaders and laggards widening over the medium term. Firms with larger deployed fleets can gather disproportionately more real-world data, enabling better policy training and performance improvements, forming a positive flywheel. Also, increasing adoption of simulation for pre-training/world models will require greater compute resources, further widening the gap. Companies with massive compute and large

fleets will have structural advantages, while smaller players may need to tap open-source ecosystems or form strategic alliances to keep pace.


# Brain Players Overview

Exhibit 9: China "Brain" Players (including integrators with key progress in brains)
![](images/39263bf3fe6c98bec3276f5e766cfc7e83c8f42f886b1b44cd31ca676832e890.jpg)

# Valuation Methodology and Risks

# Leader Harmonious Drive Systems (688017.SS)

Base case. We use DCF for Leaderdrive, by discounting 2025-50e cash flow at a WACC of $11\%$ and terminal growth rate of $4\%$ , to derive per share value of Rmb269.

# Risks to Upside

- Faster-than-expected growth in industrial robot demand (especially cobot)
- Faster humanoid robot adoption and successfully penetrating the humanoid integrators' supply chain
- Margin expansion via higher capacity utilization and more favorable product mix

# Risks to Downside

Lower-than-expected manufacturing capex in China
- Slower-than-expected humanoid development
Harmonic redcuer is no longer a mainstream solution
