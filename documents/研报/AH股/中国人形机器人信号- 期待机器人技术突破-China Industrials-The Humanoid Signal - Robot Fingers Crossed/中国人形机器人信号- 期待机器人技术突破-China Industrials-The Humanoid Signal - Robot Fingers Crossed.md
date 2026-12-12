# The Humanoid Signal - Robot Fingers Crossed

Hand dexterity is critical to humanoids' broad-based capability. We lay out the key technology paths and hardware and software barriers. We expect dexterous hands to perform reliably in some specialized tasks in 2026.

# Key Takeaways

■ Manipulation will ultimately determine the pace of humanoid adoption.
Near term, grippers and task-specific end effectors will be a more pragmatic path for basic tasks, with better functionality and efficiency.
We expect dexterous hands to achieve an adoption breakthrough in 2026, with massive industry efforts on dataset, software and hardware iterations.
Tactile sensors are key for robots to interpret force dynamics, interacting with the physical world.

In our 2026 outlook, we listed 10 key highlights to watch for. In this series, we will provide further analysis on one of those highlights in particular.

Manipulation is the key gating factor for mass adoption. Locomotion has advanced meaningfully, enabling human-like movements. However, mass adoption ultimately depends on whether humans can reliably manipulate the physical world and execute repeatable tasks at scale. Multi-finger, dexterous hands are critical for interacting seamlessly with tools, objects, and user interfaces originally designed for humans.

Hardware hurdles persist; data bottlenecks remain; multiple technology paths likely in parallel. The industry today broadly adopts three architectures - tendon-driven, linkage, and direct-drive - each with trade-offs in precision, strength, and lifespan, in our view. With distinct requirements across use cases, we believe these solutions are likely to coexist in the near term. We anticipate enhancements in hand dexterity in the upcoming Tesla Optimus Gen 3 unveiling, accelerating broader industry progress too.

# In 2026, we expect dexterous hands will improve to reliably perform specialized tasks in constrained industrial and service settings, gradually ramping up

penetration. We see incremental capital, engineering attention, and ecosystem development shifting toward dexterous hands. Currently, major independent dexterous hands companies are Linkerbot, Inspire Robot, and OY Motion, in terms of 2025 units, and more humanoid integrators are also developing dexterous hands internally. The supply chain components and tactile sensors will benefit.

MORGAN STANLEY ASIA LIMITED+

# Sheng Zhong


# Carlos Chai


# Chelsea Wang


# CHINA INDUSTRIALS

Asia Pacific

In-Line

Industry View

# For previous reports:

2026 Outlook - Humanoids: Commercialization (21 Jan 2026)
The Humanoid Signal - Broad Verification (5 Feb 2026)
- The Humanoid Signal - How Will the Robot "Brain" Evolve? (26 Feb 2026)

Morgan Stanley does and seeks to do business with companies covered in Morgan Stanley Research. As a result, investors should be aware that the firm may have a conflict of interest that could affect the objectivity of Morgan Stanley Research. Investors should consider Morgan Stanley Research as only a single factor in making their investment decision.

# For analyst certification and other important disclosures, refer to the Disclosure Section, located at the end of this report.

$+ =$ Analysts employed by non-U.S. affiliates are not registered with FINRA, may not be associated persons of the member and may not be subject to FINRA restrictions on communications with a subject company, public appearances and trading securities held by a research analyst account.

# Details

Hardware bottleneck persist, not a prefect solution yet. Dexterous hands are considered mechanically difficult due to packed size. The hand must fit motors, transmission components (gearboxes / screws / tendons), sensors, and wiring into a palm-sized volume, while meeting high requirements on power density, precision, durability, and thermal management. There are currently three main types of dexterous hand mechanisms – tendon-driven, linkage, and direct-drive (see details in Exhibit 1) – each with trade-offs and not yet delivering an optimal balance. For example, tendon-driven (used on Tesla Optimus' latest dexterous hands) can offer high DoF, good precision, and a relatively lightweight structure. The downside is that tendons can be prone to wear and stretching, resulting in a shorter lifespan.

On the software side, dexterous manipulation typically requires multimodal sensing and real-time control across $10+$ degrees of freedom. As stated in our previous note, data availability is a core constraint for robotics algorithms, and the challenge is amplified for hands. High-fidelity hand datasets with rich DoF labels (human hands with 27 DoF) are expensive to collect and remain scarce. We also observe that, relative to broader body-level foundation model efforts, there has been less study focus on dexterous hand models/software.

Tactile sensing is the enabler for manipulation quality and robustness. Tactile sensors allow embodied systems to interpret force dynamics, which is essential for stable grasping, slip detection, and safe interaction with objects. However, the industry has not yet converged on a single technology path, and three key approaches are actively competing:

- Piezoresistive sensors: positioned as cost-effective with strong manufacturing ability.
- Capacitive sensors: often cited for data consistency and stability.
- Hall-effect sensors: typically associated with high force sensitivity, high-frequency response, and durability.

Exhibit 1: 3 key dexterous hands mechanisms

<table><tr><td colspan="2">Mechanism</td><td>Pros</td><td>Cons</td><td>Suitable Tasks</td></tr><tr><td>Tendon-driven</td><td>Tendons driven by motors (often placed in the forearm or palm), transmitting force to the finger joints</td><td>- High DoF and dexterity - Lightweight fingers</td><td>- Low payload capacity - Low lifespan of the cable</td><td>- High-precision manipulation</td></tr><tr><td>Linkage</td><td>Rely on rigid links to transmit motion from motors to the finger joints</td><td>- High strength and durability - Lower costs</td><td>- Less flexible finger motion - less flexibility</td><td>- Industrial applications - Cost-sensitive deployments</td></tr><tr><td>Direct-drive</td><td>Placing a compact actuator at each joint</td><td>- Precise, independent control of every joint - Fast, responsive motion</td><td>- Increased weight and heat - Higher cost</td><td>- Industrial applications - Data collection</td></tr></table>


Exhibit 2: Dexterous hand tech routes by representative companies.

<table><tr><td colspan="2"></td><td>Tendon-driven</td><td>Linkage</td><td>Direct-drive</td></tr><tr><td rowspan="5">Hand Specialist</td><td>BrainCo</td><td></td><td>v</td><td></td></tr><tr><td>DexRobot</td><td>v</td><td></td><td></td></tr><tr><td>Inspire robot</td><td></td><td>v</td><td></td></tr><tr><td>Linkerbot</td><td>v</td><td>v</td><td>v</td></tr><tr><td>OY Motion</td><td></td><td>v</td><td></td></tr><tr><td rowspan="7">Integrator Self-developing</td><td>Fourier</td><td></td><td>v</td><td></td></tr><tr><td>MagicBot</td><td></td><td>v</td><td></td></tr><tr><td>Robotera</td><td></td><td></td><td>v</td></tr><tr><td>Tesla</td><td>v</td><td></td><td></td></tr><tr><td>UBTECH</td><td></td><td>v</td><td></td></tr><tr><td>Unitree</td><td></td><td></td><td>v</td></tr><tr><td>X Square RoboI</td><td>v</td><td></td><td></td></tr><tr><td rowspan="4">Component Suppliers</td><td>Hechuan</td><td>v</td><td></td><td></td></tr><tr><td>Leadshine</td><td>v</td><td></td><td></td></tr><tr><td>Paxini</td><td></td><td></td><td></td></tr><tr><td>Zhaowei</td><td></td><td></td><td>v</td></tr></table>


# In near term, grippers and task-specific end effectors remain the pragmatic path...

While dexterous hands are the ideal solution for interacting with "human-designed" environments, we think functionality, robustness, and efficiency are still limiting factors in the near term. As a result, two-finger grippers and specialized tools (like suction cup end effectors) are likely to remain the mainstream choice for basic, high-repeatability tasks such as box handling and pick-and-pack.

# ...But we expect, in 2026, dexterous hands will improve to reliably perform specialized tasks in constrained industrial and service settings, gradually ramping up penetration.

As the industry recognizes manipulation as the key barrier, we expect incremental capital, engineering attention, and ecosystem development to shift toward dexterous hands.

- Increasing focus on dexterous hands, not only hand specialist but also humanoid integrators and component suppliers: As discussed and shown in Exhibit 2, more players are developing dexterous hands, and we expect more to come. For example, Xiaomi hired Lu Zeyu, a former member of Tesla's Optimus dexterous hand team, to lead its dexterous hand development.
- Increasing capital focus: Dexterous hand accounted for $7\%$ of total financing activities in 2025. We observed an accelerated trend of financing activities for dexterous hands in 2H25, and financing reached near Rmb4bn in just January and February 2026, a clear sign of incremental capital focus in this field.
- A higher bar set by Tesla: We anticipate that enhancements in hand dexterity in the upcoming Tesla Optimus Gen 3 launch could help accelerate broader industry

progress by setting a higher reference bar.

- Gradual software improvement attributed to more high quality manipulation data: Compared to traditional teleops data collection, we see the industry using high-fidelity motion-control gloves with egocentric cameras to capture manipulation data (see our "brain" note). Also, Nvidia launched EgoScale, a human-to-dexterous-manipulation transfer framework, adding human egocentric as a large useful source for dexterous hand training.
- That said, we expect the multiple hardware technology path will continue in parallel. As discussed, the mechanical characteristics of each solution are different with distinct pros and cons, and suitable for different use cases. In the near term, we think linkage could see more adoption for some basic pick-and-place tasks (as constrained by brain compatibilities).

Exhibit 3: Dexterous hands accounted for $7\%$ of financing activities in 2025...
![](images/369c84bffc594217a6c0f40ab8612f2d20ab4522d00d7a821e00db253967c3be.jpg)

Exhibit 5: ...and more high-value financing since 2026

<table><tr><td>Date</td><td>Company</td><td>Amount (Rmb&#x27;mn)</td></tr><tr><td>6-Jan</td><td>Brainco</td><td>2,000</td></tr><tr><td>12-Feb</td><td>Linkerbot</td><td>1,500</td></tr><tr><td>24-Feb</td><td>Inspire Robots</td><td>hundreds million</td></tr></table>


Exhibit 4: ...with an accelerated trend in 2H25...
![](images/f4bfa2c15ecbffb30d2fb3b040c84fd811da8cbffef49af60ed9c16417bfe38b.jpg)

Exhibit 6: Key dexterous hands company shipment

<table><tr><td></td><td>2025 Revenue/Shipment</td><td>2026 Target</td></tr><tr><td>ZHAOWEI(003021.SZ)</td><td>Humanoid-related revenue:Rmb20-30mn</td><td>Rmb100mn</td></tr><tr><td>灵巧手LINKERBOT (Private)</td><td>5-10k hands</td><td>50-100k hands</td></tr><tr><td>因时机器人INDERSE-ADVERT (Private)</td><td>~10k hands</td><td>-</td></tr><tr><td>OYMotion (Private)</td><td>5-6k hands</td><td>-</td></tr><tr><td>PaXini(Private)</td><td>Orders (including other products):over Rmb500mn</td><td>-</td></tr></table>


This report references U.S. Executive Order 14105 and/or entities that may be in scope of such order. U.S. persons may be prohibited from engaging in certain transactions or otherwise require certain other transactions be notified to the U.S. Department of Treasury. Readers are solely responsible for ensuring that their investment or trade activities are carried out in compliance with applicable laws.
