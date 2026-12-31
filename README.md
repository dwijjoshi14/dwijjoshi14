<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dwijjoshi14/dwijjoshi14/main/assets/banner-dark.gif" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/dwijjoshi14/dwijjoshi14/main/assets/banner-light.gif" />
    <img alt="Animated red and steel robot arm beside the name Dwij Joshi" src="https://raw.githubusercontent.com/dwijjoshi14/dwijjoshi14/main/assets/banner-light.gif" width="100%" />
  </picture>
</div>

<div align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&amp;weight=600&amp;size=24&amp;pause=900&amp;color=FF2E2E&amp;center=true&amp;vCenter=true&amp;width=760&amp;lines=Hi%2C+I%27m+Dwij+Joshi;Mechatronics+Engineering+%40+TMU;Embedded+firmware+%C2%B7+motor+control+%C2%B7+FPGA;Open+to+a+Summer+2027+internship+(May-Aug);I+build+it%2C+model+it%2C+and+test+it." alt="Hi, I'm Dwij Joshi. Mechatronics Engineering at TMU. Embedded firmware, motor control and FPGA. Open to a Summer 2027 internship, May to August. I build it, model it, and test it." />
</div>

<div align="center">

[![Portfolio](https://img.shields.io/badge/Portfolio-dwijjoshi14.github.io-FF2E2E?style=flat-square&labelColor=16121A&logo=githubpages&logoColor=F4F0EC)](https://dwijjoshi14.github.io)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-dwij--joshi--14--tron-1F6FEB?style=flat-square&labelColor=16121A&logo=linkedin&logoColor=F4F0EC)](https://www.linkedin.com/in/dwij-joshi-14-tron)
[![Email](https://img.shields.io/badge/Email-dwijjoshi14%40gmail.com-FF2E2E?style=flat-square&labelColor=16121A&logo=gmail&logoColor=F4F0EC)](mailto:dwijjoshi14@gmail.com)
[![Resume](https://img.shields.io/badge/Resume-PDF-1F6FEB?style=flat-square&labelColor=16121A&logo=adobeacrobatreader&logoColor=F4F0EC)](https://dwijjoshi14.github.io/Dwij_Joshi_Resume_Technical.pdf)

![STATUS: open to a Summer 2027 internship, May to August 2027 only](https://img.shields.io/badge/STATUS-open_to_a_Summer_2027_internship_%7C_May_to_August_2027_only-FF2E2E?style=flat-square&labelColor=16121A)

[**tmutron.ca**](https://tmutron.ca/) · [**parallaxresearchgroup.ca**](https://www.parallaxresearchgroup.ca/)

</div>

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## About

<div align="center">
  <img src="assets/profile-window.gif" alt="Profile window: Mechatronics Engineering at Toronto Metropolitan University, Sep 2024 to Apr 2029, Toronto, ON. Focus: embedded firmware, motor control, FPGA and control systems. Looking for a Summer 2027 internship, May to August 2027 only." width="100%" />
</div>

I write embedded firmware, model the plant it drives, and test both in simulation. Every project here states its numbers and how they were measured. All 18 portfolio builds carry a parametric CadQuery CAD model with named parts and a STEP download, 868 named parts and 713,811 triangles across the set, each validated against its intended extents.

Off the clock I do drama and dance. The work I care most about is assistive tech for people who cannot pay for it, and teaching keeps that close.

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Featured: TANDEM-SIM

<div align="center">
  <img src="https://raw.githubusercontent.com/dwijjoshi14/Tandem-Sim/main/docs/figures/day6_pair.png" alt="Two simulated joint angles over one UDP socket, with and without a passivity controller at each end" width="70%" />
</div>

A switching level digital twin of a haptic robot joint. Its field oriented control firmware, written in C11, runs inside it unmodified. The same sources compile for a Cortex-M4 in 8,271 of 16,384 bytes, with no libm, no RTOS, and a build that fails outside `hal.h`.

Two joints share one UDP socket as separate processes. A 2 mrad release at 8 ms grows to a 0.696 rad gap. Passivity control at each end holds it to 0.111 rad. The two port observer stayed within a few percent of the one port controller, up to 17 percent worse at the longest delay. That negative result sits beside the numbers that worked.

46 test cases, 7 CTest entries, CMake presets, sanitizers and CI. Every figure comes from the simulation, stamped with its commit.

[Repo](https://github.com/dwijjoshi14/Tandem-Sim) · [The numbers](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/results.md) · [Model limits](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/model-limits.md) · [The firmware](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/firmware/src/firmware.c)

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Projects

<div align="center">
  <img src="assets/arm-sprite.gif" alt="Animated pixel art of a robot arm and an oscilloscope on a workbench" width="200" />
</div>

**Pinned**

| Project | What it is |
|---|---|
| [**TANDEM-SIM**](https://github.com/dwijjoshi14/Tandem-Sim)<br>[story](https://dwijjoshi14.github.io/#/work/tandem-sim) · [numbers](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/results.md) · [limits](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/model-limits.md) | Haptic joint digital twin with unmodified FOC firmware. 46 tests; 8,271 of 16,384 bytes on a Cortex-M4. |
| [**bldc-driver-board**](https://github.com/dwijjoshi14/bldc-driver-board)<br>[demo](https://dwijjoshi14.github.io/demos/bldc-driver-board/) · [post](https://www.linkedin.com/feed/update/urn:li:ugcPost:7544518462673534977/) | KiCad design for a 24 V three phase BLDC driver board: DRV8301 gate driver, six MOSFETs, shunt current sensing, six layer PCB, gerbers, BOM and pick and place. Fabrication ready, package validated by scripted checks. |
| [**bldc-drive**](https://github.com/dwijjoshi14/bldc-drive)<br>[live demo](https://dwijjoshi14.github.io/demos/bldc-drive/) · [bring up](https://github.com/dwijjoshi14/bldc-drive/blob/main/docs/bringup.md) · [post](https://www.linkedin.com/feed/update/urn:li:share:7538625054230708224/) | 20 kHz FOC for a 24 V BLDC motor in C11, validated on a software in the loop bench with a plant model. 44 tests; 6,732 of 32,768 bytes; `v1.0.0-software`. |
| [**plc-can-motor-rig**](https://github.com/dwijjoshi14/plc-can-motor-rig)<br>[live replay](https://dwijjoshi14.github.io/plc-can-motor-rig/) · [post](https://www.linkedin.com/feed/update/urn:li:share:7536141348307902465/) | CAN motor rig: DBC contract, simulated drive and IO nodes with watchdogs, IEC 61131 structured text PLC, acceptance checker. 76 tests; 26 acceptance checks on the bus; 14 replays over 1,693 scans; 7 CAN messages. |
| [**fpga-uart-spi**](https://github.com/dwijjoshi14/fpga-uart-spi)<br>[timing](https://github.com/dwijjoshi14/fpga-uart-spi/blob/main/docs/timing.rpt) | Verilog 2001 UART and SPI bridge on one four register bank. 438 bridge checks plus 32 FIFO checks; 300 of 5,280 LUT4 on iCE40 UP5K; 59.82 MHz max against a 12 MHz constraint; 104,090 byte bitstream, timing closed and ready to program. |
| [**joint-cad-fea**](https://github.com/dwijjoshi14/joint-cad-fea)<br>[drawings](https://github.com/dwijjoshi14/joint-cad-fea/blob/main/docs/joint-drawing-set.pdf) · [post](https://www.linkedin.com/feed/update/urn:li:share:7538325989269987328/) | Five machined haptic joint parts, built headless in FreeCAD, checked in CalculiX. 0.521 kg total; 0.194 kg moving; first mode 73.37 Hz; 6 A3 sheets. |

**More projects**

| Project | What it is | Stack |
|---|---|---|
| [**tandem-control-model**](https://github.com/dwijjoshi14/tandem-control-model) | Xcos and Python control model of the TANDEM-SIM joint, no MATLAB licence. 69 tests. | Python, Xcos |
| [**predictive-maintenance-ml**](https://github.com/dwijjoshi14/predictive-maintenance-ml)<br>[live demo](https://predictive-maintenance-ml-black.vercel.app) | Machine failure prediction from process telemetry: physics features, time ordered split, cost based alarm threshold. 46 tests; test average precision 0.773; ROC AUC 0.952; simulated capture data. | Python, scikit-learn, FastAPI, Vercel |
| [**imu-robotic-arm**](https://github.com/dwijjoshi14/imu-robotic-arm) | Gesture driven 3 DOF servo arm: MPU-6050 tilt, 200 Hz I2C task, complementary filter, 50 Hz PWM on SG90 servos, STM32F103 and FreeRTOS. Designed, modelled in CAD and simulation tested (0.147 degree roll RMSE); bring-up and calibration procedure ready. | C++, STM32, FreeRTOS, I2C |
| [**heat-management-system**](https://github.com/dwijjoshi14/heat-management-system) | Arduino closed loop thermal controller: TMP36 sensor, PWM fan through a PMOS high side driver, NeoPixel status, LCD. | C++, Arduino, PWM |
| [**dc-circuit-analyzer**](https://github.com/dwijjoshi14/dc-circuit-analyzer)<br>[live demo](https://dwijjoshi14.github.io/demos/dc-circuit-analyzer/) | C++ CLI DC network solver by modified nodal analysis, with KCL residual and power balance checks. 153 checks. | C++17, Make |
| [**ClearShift**](https://github.com/dwijjoshi14/ClearShift)<br>[live](https://project-ak4dq.vercel.app) | Structured shift handoffs for clinic teams with urgency flags and a template shift brief built in the browser. Built at the Mind the Product World Product Day hackathon. | Next.js, Supabase, TypeScript, Vercel |
| [**sentinel-orbit-agent**](https://github.com/dwijjoshi14/sentinel-orbit-agent)<br>[GitLab](https://gitlab.com/dwijjoshi14/sentinel-orbit-agent) | GitLab Duo Agent Platform agent that posts a blast radius brief on merge requests through GitLab Orbit. Five core node types plus a reviewer lookup. | GitLab Orbit, Duo Agent Platform, YAML, Python |
| [**clause-check**](https://github.com/dwijjoshi14/clause-check)<br>[live](https://dwijjoshi14.github.io/clause-check/) | Browser only contract clause reader for freelancers: 34 patterns across three severities, nothing uploaded, stored or tracked. | HTML, CSS, JavaScript |
| [**parallax-research**](https://github.com/dwijjoshi14/parallax-research)<br>[live](https://www.parallaxresearchgroup.ca/) | Parallax Research Group site: independent research on markets, economics and technology. | Next.js, TypeScript, Tailwind, MDX, Vercel |
| [**rtos-task-scheduler**](https://github.com/dwijjoshi14/rtos-task-scheduler)<br>[live demo](https://dwijjoshi14.github.io/demos/rtos-task-scheduler/) | FreeRTOS closed loop temperature control with queue, semaphore, mutex, watchdog and POSIX simulation layer. 494 checks. | C, FreeRTOS, POSIX |
| [**motor-test-rig**](https://github.com/dwijjoshi14/motor-test-rig) | Bench fixture CAD and a Python step test for a small BLDC motor. Designed and simulation tested, with the step test validated against the motor model. | Python, OpenSCAD, CAD |
| [**smart-parking-assistant**](https://github.com/dwijjoshi14/smart-parking-assistant) | Two bay Arduino Uno parking assistant: HC-SR04 median ranging, gate servo, LCD. Simulation tested at 99.75 percent bay detection accuracy, 400 trials per distance at 20 distances from 5 to 100 cm, 8,000 decisions. | C++, Arduino |
| [**roblox-game**](https://github.com/dwijjoshi14/roblox-game) | MERIDIAN, a story driven Roblox game: station menu, opening cutscene, trial gameplay and audio systems in Rojo and Luau, with design docs and pure Luau tests. Studio playtest build. | Luau, Rojo, Blender |
| [**tmutron-website**](https://github.com/tmutron-eng/tmutron-website)<br>[live](https://tmutron.ca/) | Mechatronics Course Union site at TMU, six handwritten pages. I am the sole webmaster and developer. | HTML, CSS, JavaScript |
| [**dwijjoshi14.github.io**](https://github.com/dwijjoshi14/dwijjoshi14.github.io)<br>[live](https://dwijjoshi14.github.io) | Personal portfolio in handwritten HTML, CSS and JavaScript, no frameworks. | HTML, CSS, JavaScript |

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Stack

<div align="center">

**Languages**

[![Languages](https://skillicons.dev/icons?i=c,cpp,python,js,ts,html,css&theme=dark)](https://skillicons.dev)

**Tools and platforms**

[![Tools and platforms](https://skillicons.dev/icons?i=git,github,gitlab,vscode,arduino,linux,cmake&theme=dark)](https://skillicons.dev)

</div>

| Area | What I use |
|---|---|
| **Embedded C and C++** | C11, C++17, C++20, one HAL header, register level drivers, CMake, Make, PlatformIO, GDB, ASan, TSan, UBSan, clang-tidy, cppcheck |
| **RTOS, chips and buses** | FreeRTOS tasks, queues, binary semaphores, mutexes, watchdogs, POSIX simulation layer, STM32F103, Arduino Uno, I2C, SPI, UART, PWM, ADC, GPIO, PMOS high side drivers |
| **Verilog and boards** | Verilog 2001, Icarus Verilog, Yosys, nextpnr, iCE40 UP5K, KiCad, PCB design |
| **PLC and CAN** | CAN 2.0A, DBC message contracts, IEC 61131 structured text, command and heartbeat watchdogs |
| **CAD and models** | FreeCAD, headless FreeCAD, CadQuery, OpenSCAD, KiCad PCB design, CalculiX FEA, GD&T, tolerance stack up, STEP export, MATLAB, Xcos, fixed step plant models, switching inverter models, two node thermal model |
| **Python and web** | Python, scikit-learn, FastAPI, Next.js, TypeScript, JavaScript, HTML, CSS, Tailwind, MDX, Supabase, Node.js, SQL, Vercel |
| **Tools and CI** | Git, GitHub Actions, GitLab CI/CD, Ninja, Linux |

<div align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=dwijjoshi14&amp;layout=compact&amp;langs_count=6&amp;theme=dark&amp;bg_color=0C0A12&amp;title_color=FF2E2E&amp;text_color=F4F0EC&amp;border_color=2E4260&amp;border_radius=12" alt="Most used languages on GitHub" width="420" />
</div>

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

<div align="center">
  <img width="100%" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=dwijjoshi14&amp;theme=github_dark" alt="GitHub profile summary: contributions over the last year, public repos and languages" />
</div>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dwijjoshi14/dwijjoshi14/main/assets/contrib-dark.gif" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/dwijjoshi14/dwijjoshi14/main/assets/contrib-light.gif" />
    <img alt="Animated 2026 contribution grid: a blue scan sweeps across the 102 active days from May 10 to December 25, 2026" src="https://raw.githubusercontent.com/dwijjoshi14/dwijjoshi14/main/assets/contrib-light.gif" width="100%" />
  </picture>
</div>

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Experience

| Role | Organization | When | What I did |
|---|---|---|---|
| **Technical Lead** | [Parallax Research Group](https://www.parallaxresearchgroup.ca/) | 2026 to present | Cofounder of an independent research group, where I lead the technology side. Built the site in Next.js, TypeScript, Supabase and Vercel, with a double opt in newsletter. |
| **Webmaster and Full Stack Developer** | Mechatronics Course Union (MCU), TMU | Apr 2025 to present | Sole developer of [tmutron.ca](https://tmutron.ca/): six handwritten HTML, CSS and JavaScript pages. Cut hosting from a $240/yr agency quote to $20/yr. |
| **Web Designer** | Can Crops Inc. | May to Jul 2026 | Built a responsive six page site and component library for an agriculture startup. |
| **Intake Worker** | SAFSS | May to Jul 2026 | Intake and data entry for 30+ weekly cases, and confidential records for 150+ active clients. |
| **Administrative Assistant** | Rosalie Hall | Jul 2024 to Aug 2025 | Rebuilt the Excel client tracking system for 50+ users. Cut reports from about 3 hours to under 45 minutes. |
| **Program Leader, Take the LEAD** | LiftED | Nov 2026 to present | Lead a literacy and leadership program. Students build a Community Action Plan and present it at City Hall. |
| **Senior Program Assistant** | Leacock Foundation | Feb 2023 to Oct 2025 | Tracked outcomes for 100+ students in four streams. Flagged a 15% attendance drop and recovered participation in six weeks. |

## Awards and certifications

- **Ontario Scholar**, Ontario Scholar Certificate of Recognition, listed on portfolio and resume
- **House of Commons Certificate of Recognition**, Jan 2026, listed on resume
- **LiftED Promising Leader Award**, Oct 2026, listed on resume

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Contact

<div align="center">

**Open to a Summer 2027 internship, May to August 2027 only.**

[Email](mailto:dwijjoshi14@gmail.com) · [LinkedIn](https://www.linkedin.com/in/dwij-joshi-14-tron) · [Portfolio](https://dwijjoshi14.github.io) · [Resume](https://dwijjoshi14.github.io/Dwij_Joshi_Resume_Technical.pdf) · [tmutron.ca](https://tmutron.ca/) · [parallaxresearchgroup.ca](https://www.parallaxresearchgroup.ca/)

*`// build it, model it, test it, write down what it cannot do.`*

</div>
