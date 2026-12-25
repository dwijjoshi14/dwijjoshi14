<div align="center">
  <img src="assets/banner.gif" alt="Animated banner: Dwij Joshi, Mechatronics Engineering at Toronto Metropolitan University. I build embedded firmware and control systems." width="100%" />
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
  <img src="assets/profile-window.gif" alt="Profile window: BEng Mechatronics Engineering (Co-op), Toronto Metropolitan University, Sep 2024 to Apr 2029, Toronto, ON. Focus: embedded firmware, motor control, FPGA and control systems. Looking for a Summer 2027 internship, May to August 2027 only." width="100%" />
</div>

I write embedded firmware, model the plant it drives, and test both before hardware arrives. I came into Mechatronics through Computer Engineering because the interesting part was always where software meets a motor, a sensor or a bus. Every project here states its numbers and its limits, including the ones that did not work.

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Now

<div align="center">
  <img src="assets/arm-sprite.gif" alt="Animated pixel art of a robot arm and an oscilloscope on a workbench" width="230" />
</div>

What is on the bench right now:

- **imu-robotic-arm** — tilt an MPU-6050 and a 3-DOF servo arm follows. An I2C sensor task runs at 200 Hz, a complementary filter fuses the angles, and a 50 Hz PWM task drives three SG90 servos on an STM32F103 under FreeRTOS. Hardware bring-up is in progress; servo calibration and end stops are next. → [repo](https://github.com/dwijjoshi14/imu-robotic-arm)
- **bldc-drive** — 20 kHz field oriented control for a 24 V BLDC motor in C11, one HAL header, and a software-in-the-loop bench. Release `v1.0.0-software`, 44 test entries, no hardware yet. → [repo](https://github.com/dwijjoshi14/bldc-drive) · [bring-up](https://github.com/dwijjoshi14/bldc-drive/blob/main/docs/bringup.md)
- **fpga-uart-spi** — a Verilog-2001 UART and SPI bridge that share one four-register bank. 438 self-checking simulation checks, synthesised for iCE40 UP5K, not on hardware yet. → [repo](https://github.com/dwijjoshi14/fpga-uart-spi) · [timing](https://github.com/dwijjoshi14/fpga-uart-spi/blob/main/docs/timing.rpt)
- **Webmaster work** — sole developer of [tmutron.ca](https://tmutron.ca/) for the Mechatronics Course Union at TMU. I also run the technology desk and build the site at [Parallax Research Group](https://www.parallaxresearchgroup.ca/).

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Featured build · TANDEM-SIM

![Two simulated joint angles over one UDP socket, with and without a two-port passivity controller](https://raw.githubusercontent.com/dwijjoshi14/Tandem-Sim/main/docs/figures/day6_pair.png)

**TANDEM-SIM** is the project to start with. It is a switching-level digital twin of a haptic robot joint, and the field oriented control firmware written in C11 runs inside it unmodified. The same sources compile for a Cortex-M4 in 8,271 bytes of a 16,384-byte budget, with no libm and no RTOS, and the build fails if the firmware includes anything outside `hal.h`.

Two of those joints run as separate processes over one UDP socket. A 2 mrad release at 8 ms of delay grows to a 0.696 rad gap. A passivity controller at each end holds it to 0.111 rad. The two-port observer was within a few percent of the one-port controller everywhere and up to 17 percent worse at the longest delay, and that negative result is published beside the numbers that worked.

| read this | why |
|---|---|
| [the numbers](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/results.md) | every figure in the project, with its method and the commit that produced it |
| [what it cannot tell you](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/model-limits.md) | the limits of the model, written down on purpose |
| [the firmware](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/firmware/src/firmware.c) | the same file the microcontroller build compiles |

46 test cases across 7 CTest entries, CMake presets, sanitizers, and CI on every push. Every figure is labelled simulated and stamped with its commit. Nothing in the repository is called measured, because nothing in it was measured.

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Pinned projects

My six pinned repos, in order. Each one says what it is, what it measured, and what it has not done yet.

| # | Repo | What it is | Links |
|---|---|---|---|
| `01` | [**TANDEM-SIM**](https://github.com/dwijjoshi14/Tandem-Sim) | Switching-level digital twin of a haptic robot joint with unmodified FOC firmware inside it. 46 test cases; the same C11 sources compile for a Cortex-M4 in 8,271 of 16,384 bytes. | [repo](https://github.com/dwijjoshi14/Tandem-Sim) · [numbers](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/results.md) · [model limits](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/model-limits.md) |
| `02` | [**bldc-drive**](https://github.com/dwijjoshi14/bldc-drive) | 20 kHz field oriented control for a 24 V BLDC motor in C11, one HAL header, and a software-in-the-loop bench. 44 test entries; 6,732 of 32,768 bytes; `v1.0.0-software`; no hardware yet. | [repo](https://github.com/dwijjoshi14/bldc-drive) · [bring-up](https://github.com/dwijjoshi14/bldc-drive/blob/main/docs/bringup.md) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:share:7538625054230708224/) |
| `03` | [**plc-can-motor-rig**](https://github.com/dwijjoshi14/plc-can-motor-rig) | CAN motor bench rig: DBC message contract, simulated drive and IO nodes with watchdogs, IEC 61131-3 structured text PLC, and an acceptance checker. 76 tests; 26 acceptance checks with the PLC on the bus; 14 replay scenarios over 1,693 scans; 7 CAN messages. | [repo](https://github.com/dwijjoshi14/plc-can-motor-rig) · [live replay](https://dwijjoshi14.github.io/plc-can-motor-rig/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:share:7536141348307902465/) |
| `04` | [**fpga-uart-spi**](https://github.com/dwijjoshi14/fpga-uart-spi) | Verilog-2001 UART and SPI bridge that share one four-register bank. 438 self-checking checks; 300 of 5,280 LUT4 on iCE40 UP5K; 59.82 MHz reported max against a 12 MHz constraint; 104,090-byte bitstream; not yet on hardware. | [repo](https://github.com/dwijjoshi14/fpga-uart-spi) · [timing](https://github.com/dwijjoshi14/fpga-uart-spi/blob/main/docs/timing.rpt) |
| `05` | [**rtos-task-scheduler**](https://github.com/dwijjoshi14/rtos-task-scheduler) | FreeRTOS three-task closed-loop temperature control with a queue, binary semaphore, mutex, watchdog and a POSIX simulation layer. 494 checks. | [repo](https://github.com/dwijjoshi14/rtos-task-scheduler) |
| `06` | [**joint-cad-fea**](https://github.com/dwijjoshi14/joint-cad-fea) | Five machined parts for the haptic joint, built headless in FreeCAD, assembled, checked and analysed. 0.521 kg total; 0.194 kg moving parts; first mode 73.37 Hz; 6 A3 drawing sheets. | [repo](https://github.com/dwijjoshi14/joint-cad-fea) · [drawing set](https://github.com/dwijjoshi14/joint-cad-fea/blob/main/docs/joint-drawing-set.pdf) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:share:7538325989269987328/) |

## More projects

The other ten builds. Same rule: real numbers, real limits.

| Project | What it is | Stack | Links |
|---|---|---|---|
| [**tandem-control-model**](https://github.com/dwijjoshi14/tandem-control-model) | Xcos and Python control model of the TANDEM-SIM joint, with no MATLAB licence. 68 tests. | Python, Xcos | [repo](https://github.com/dwijjoshi14/tandem-control-model) |
| [**predictive-maintenance-ml**](https://github.com/dwijjoshi14/predictive-maintenance-ml) | Machine failure prediction from process telemetry: physics features, a time-ordered split, and an alarm threshold chosen from a maintenance cost model. 46 tests; test average precision 0.773; ROC AUC 0.952; synthetic dataset. | Python, scikit-learn, FastAPI, Vercel | [repo](https://github.com/dwijjoshi14/predictive-maintenance-ml) · [live demo](https://predictive-maintenance-ml-black.vercel.app) |
| [**imu-robotic-arm**](https://github.com/dwijjoshi14/imu-robotic-arm) | STM32 and FreeRTOS gesture-driven 3-DOF servo arm with an MPU-6050 and a complementary filter. Hardware bring-up in progress. | C++, STM32, FreeRTOS, I2C | [repo](https://github.com/dwijjoshi14/imu-robotic-arm) |
| [**heat-management-system**](https://github.com/dwijjoshi14/heat-management-system) | Arduino closed-loop thermal controller: TMP36 sensor, PWM fan through a PMOS high-side driver, NeoPixel status, LCD. | C++, Arduino, PWM | [repo](https://github.com/dwijjoshi14/heat-management-system) |
| [**dc-circuit-analyzer**](https://github.com/dwijjoshi14/dc-circuit-analyzer) | C++ CLI solver for DC networks by modified nodal analysis. Checks its own KCL residual and power balance. 153 checks. | C++17, Make | [repo](https://github.com/dwijjoshi14/dc-circuit-analyzer) |
| [**ClearShift**](https://github.com/dwijjoshi14/ClearShift) | Structured shift handoffs for clinic teams with urgency flags and an AI brief. Built at the Mind the Product World Product Day hackathon. | Next.js, Supabase, TypeScript, Vercel | [repo](https://github.com/dwijjoshi14/ClearShift) · [live](https://project-ak4dq.vercel.app) |
| [**sentinel-orbit-agent**](https://github.com/dwijjoshi14/sentinel-orbit-agent) | GitLab Duo Agent Platform agent that uses GitLab Orbit to post a blast-radius brief on merge requests. Five node types. | GitLab Orbit, Duo Agent Platform, YAML, Python | [repo](https://github.com/dwijjoshi14/sentinel-orbit-agent) · [GitLab](https://gitlab.com/dwijjoshi14/sentinel-orbit-agent) |
| [**clause-check**](https://github.com/dwijjoshi14/clause-check) | Browser-only contract clause reader for freelancers. Nothing is uploaded, stored or tracked. | HTML, CSS, JavaScript | [repo](https://github.com/dwijjoshi14/clause-check) · [live](https://dwijjoshi14.github.io/clause-check/) |
| [**parallax-research**](https://github.com/dwijjoshi14/parallax-research) | Parallax Research Group site: independent research on markets, economics and technology. | Next.js, TypeScript, Tailwind, MDX, Vercel | [repo](https://github.com/dwijjoshi14/parallax-research) · [live](https://www.parallaxresearchgroup.ca/) |
| [**dwijjoshi14.github.io**](https://github.com/dwijjoshi14/dwijjoshi14.github.io) | Personal portfolio, hand-written HTML, CSS and JavaScript with no frameworks. | HTML, CSS, JavaScript | [repo](https://github.com/dwijjoshi14/dwijjoshi14.github.io) · [live](https://dwijjoshi14.github.io) |

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Skills

<div align="center">

**Languages**

[![Languages](https://skillicons.dev/icons?i=c,cpp,python,js,ts,html,css&theme=dark)](https://skillicons.dev)

**Tools and platforms**

[![Tools and platforms](https://skillicons.dev/icons?i=git,github,gitlab,vscode,arduino,linux,cmake&theme=dark)](https://skillicons.dev)

</div>

| Area | What I use |
|---|---|
| **Embedded C and C++** | C11, C++17 and C++20, one HAL header, register-level drivers, CMake, Make, PlatformIO, GDB, ASan/TSan/UBSan, clang-tidy, cppcheck |
| **Python** | Python, scikit-learn, FastAPI |
| **Verilog** | Verilog-2001, Icarus Verilog, Yosys, nextpnr, iCE40 UP5K |
| **FreeRTOS and STM32** | FreeRTOS tasks, queues, binary semaphores, mutexes, watchdogs, POSIX simulation layer, STM32F103, Arduino Uno, I2C, SPI, UART, PWM, ADC, GPIO, PMOS high-side drivers |
| **PLC and CAN** | CAN 2.0A, DBC message contracts, IEC 61131-3 structured text, command and heartbeat watchdogs |
| **FreeCAD and CalculiX** | FreeCAD, headless FreeCAD, CalculiX FEA, GD&T, tolerance stack-up, STEP export |
| **MATLAB and Xcos** | MATLAB, Xcos, fixed-step plant models, switching inverter models, two-node thermal model |
| **Web** | Next.js, TypeScript, JavaScript, HTML/CSS, Tailwind, MDX, Supabase, Node.js, SQL, Vercel |
| **Tools and CI** | Git, GitHub Actions, GitLab CI/CD, Ninja, Linux, KiCad |

<div align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=dwijjoshi14&amp;layout=compact&amp;langs_count=6&amp;theme=dark&amp;bg_color=0C0A12&amp;title_color=FF2E2E&amp;text_color=F4F0EC&amp;border_color=2E4260&amp;border_radius=12" alt="Most used languages on GitHub" width="420" />
</div>

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## GitHub activity

<div align="center">
  <img width="49%" src="https://github-readme-stats.vercel.app/api?username=dwijjoshi14&amp;show_icons=true&amp;hide=contribs&amp;include_all_commits=true&amp;theme=dark&amp;bg_color=0C0A12&amp;title_color=FF2E2E&amp;text_color=F4F0EC&amp;icon_color=58A6FF&amp;border_color=2E4260&amp;border_radius=12" alt="Dwij's GitHub stats card" />
  <img width="49%" src="https://streak-stats.demolab.com?user=dwijjoshi14&amp;theme=dark&amp;background=0C0A12&amp;border=2E4260&amp;stroke=2E4260&amp;ring=FF2E2E&amp;fire=58A6FF&amp;currStreakLabel=58A6FF&amp;currStreakNum=F4F0EC&amp;sideLabels=A49A9B&amp;sideNums=F4F0EC&amp;dates=A49A9B&amp;border_radius=12" alt="GitHub contribution streak card" />
</div>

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
| **Co-Founder, Technology** | [Parallax Research Group](https://www.parallaxresearchgroup.ca/) | 2026 to present | Co-founded an independent research group. Run the technology desk and ship the daily morning brief. Built the site in Next.js, TypeScript, Supabase and Vercel with double opt-in and DNS authentication. |
| **Webmaster & Full-Stack Developer** | Mechatronics Course Union (MCU), TMU | Apr 2025 to present | Sole developer of [tmutron.ca](https://tmutron.ca/): six hand-coded HTML, CSS and JavaScript pages. Cut hosting from a $240/yr agency quote to $20/yr. |
| **Web Designer** | Can Crops Inc. | May to Jul 2026 | Built and launched a responsive six-page site and a reusable component library for an agri-tech startup. |
| **Intake Worker** | SAFSS | May to Jul 2026 | Managed intake and data entry for 30+ weekly cases and confidential records for 150+ active clients. |
| **Administrative Assistant** | Rosalie Hall | Jul 2024 to Aug 2025 | Rebuilt the Excel client tracking system for 50+ users and cut report generation from about 3 hours to under 45 minutes. |
| **Program Leader, Take the LEAD** | LiftED | Nov 2026 to present | Lead a literacy and leadership program. Students build a Community Action Plan and present it at City Hall. |
| **Senior Program Assistant** | Leacock Foundation | Feb 2023 to Oct 2025 | Tracked outcomes for 100+ students across four streams. Flagged a 15% attendance drop and recovered participation in six weeks. |

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Awards & certifications

| Award or certificate | Details |
|---|---|
| **Ontario Scholar** | Ontario Scholar Certificate of Recognition, listed on portfolio and resume |
| **House of Commons Certificate of Recognition** | Jan 2026, listed on resume |
| **LiftED Promising Leader Award** | Oct 2026, listed on resume |

<div align="center"><img src="assets/divider.gif" alt="" width="100%" /></div>

## Contact

<div align="center">

**Open to a Summer 2027 internship, May to August 2027 only.**

[Email](mailto:dwijjoshi14@gmail.com) · [LinkedIn](https://www.linkedin.com/in/dwij-joshi-14-tron) · [Portfolio](https://dwijjoshi14.github.io) · [Resume](https://dwijjoshi14.github.io/Dwij_Joshi_Resume_Technical.pdf) · [tmutron.ca](https://tmutron.ca/) · [parallaxresearchgroup.ca](https://www.parallaxresearchgroup.ca/)

*`// build it, model it, test it, write down what it cannot do.`*

</div>
