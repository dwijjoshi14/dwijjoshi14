<div align='center'>

<a href='https://git.io/typing-svg'><img src='https://readme-typing-svg.demolab.com?font=Share+Tech+Mono&size=28&duration=3000&pause=1000&color=CC0000&center=true&vCenter=true&width=760&lines=Hi%2C+I%27m+Dwij+Joshi;Mechatronics+%40+TMU+%7C+Embedded+%7C+Firmware+%7C+Control;Seeking+a+Summer+2027+internship+%28May-Aug%29;I+build+it%2C+model+it%2C+and+test+it.' alt='Typing SVG' /></a>

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

```
         ╔═══════════════════════════════════════════════════════════════════╗
         ║  DWIJ JOSHI  //  MECHATRONICS ENGINEERING  //  TMU  //  2029      ║
         ║  Scarborough, ON  ·  Embedded  ·  Firmware  ·  Control  ·  FPGA  ║
         ╚═══════════════════════════════════════════════════════════════════╝
```

[![LinkedIn](https://img.shields.io/badge/LinkedIn-dwij--joshi--14--tron-CC0000?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/dwij-joshi-14-tron)
[![Portfolio](https://img.shields.io/badge/Portfolio-dwijjoshi14.github.io-CC0000?style=for-the-badge&logo=githubpages&logoColor=white)](https://dwijjoshi14.github.io)
[![Email](https://img.shields.io/badge/Email-dwijjoshi14%40gmail.com-CC0000?style=for-the-badge&logo=gmail&logoColor=white)](mailto:dwijjoshi14@gmail.com)
[![Resume](https://img.shields.io/badge/Resume-PDF-CC0000?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](https://dwijjoshi14.github.io/Dwij_Joshi_Resume_Technical.pdf)

![Open to a Summer 2027 internship, May to August 2027](https://img.shields.io/badge/Open_to-Summer_2027_internship_%7C_May_to_August_2027-CC0000?style=flat-square)

</div>

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> about_me.txt`

```yaml
name       : Dwij Joshi
program    : BEng Mechatronics Engineering (Co-op), Toronto Metropolitan University
dates      : Sep 2024 - Apr 2029
location   : Scarborough, ON
focus      : embedded firmware, motor control, FPGA, control systems
looking_for: Summer 2027 internship, May to August 2027 only
```

I write embedded firmware, model the plant it drives, and test both before hardware arrives. I came into Mechatronics through Computer Engineering because the interesting part was always where software meets a motor, a sensor or a bus. Every project below states its numbers and its limits.

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> start_here/`

Pinned, in order: **TANDEM-SIM → bldc-drive → plc-can-motor-rig → fpga-uart-spi → rtos-task-scheduler → joint-cad-fea**. That is the embedded and controls story first; everything else is in `all_projects/` below and on the [portfolio](https://dwijjoshi14.github.io), where the same sixteen builds sit best first.

## `> featured_build/`

![Two simulated joint angles over one UDP socket, with and without a two port passivity controller](https://raw.githubusercontent.com/dwijjoshi14/Tandem-Sim/main/docs/figures/day6_pair.png)

**TANDEM-SIM** is the project to start with. It is a switching-level digital twin of a haptic robot joint, and the field oriented control firmware written in C11 runs inside it unmodified. The same sources compile for a Cortex-M4 in 8,271 bytes of a 16,384-byte budget, with no libm and no RTOS, and the build fails if the firmware includes anything outside `hal.h`.

Two of those joints run as separate processes over one UDP socket. A 2 mrad release at 8 ms of delay grows to a 0.696 rad gap. A passivity controller at each end holds it to 0.111 rad. The two-port observer was within a few percent of the one-port controller everywhere and up to 17 percent worse at the longest delay, and that negative result is published beside the numbers that worked.

| read this | why |
|---|---|
| [the numbers](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/results.md) | every figure in the project, with its method and the commit that produced it |
| [what it cannot tell you](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/docs/model-limits.md) | the limits of the model, written down on purpose |
| [the firmware](https://github.com/dwijjoshi14/Tandem-Sim/blob/main/firmware/src/firmware.c) | the same file the microcontroller build compiles |

46 test cases across 7 CTest entries, CMake presets, sanitizers, and CI on every push. Every figure is labelled simulated and stamped with its commit. Nothing in the repository is called measured, because nothing in it was measured.

<br/>

## `> more_featured/`

| Project | What it is | Real numbers | Links |
|---|---|---|---|
| ⚡ [**bldc-drive**](https://github.com/dwijjoshi14/bldc-drive) | 20 kHz field oriented drive for a 24 V BLDC motor in C11, one HAL header, and a software-in-the-loop bench. | 44 test entries; 6,732 bytes of firmware in a 32,768-byte budget; release `v1.0.0-software`; no hardware yet | [repo](https://github.com/dwijjoshi14/bldc-drive) · [bring-up](https://github.com/dwijjoshi14/bldc-drive/blob/main/docs/bringup.md) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:share:7538625054230708224/) |
| 🔌 [**plc-can-motor-rig**](https://github.com/dwijjoshi14/plc-can-motor-rig) | Motor control CAN bench rig: DBC message contract, simulated drive and IO nodes with watchdogs, IEC 61131-3 structured text PLC, and an acceptance checker. | 76 tests; 26 acceptance checks with the PLC on the bus; 14 replay scenarios over 1,693 scans; 7 CAN messages | [repo](https://github.com/dwijjoshi14/plc-can-motor-rig) · [live replay](https://dwijjoshi14.github.io/plc-can-motor-rig/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:share:7536141348307902465/) |
| 🧩 [**fpga-uart-spi**](https://github.com/dwijjoshi14/fpga-uart-spi) | Verilog-2001 UART and SPI bridge that share one four-register bank. | 438 self-checking simulation checks; 300 of 5,280 LUT4 on iCE40 UP5K; 59.82 MHz reported max against a 12 MHz constraint; 104,090-byte bitstream; not yet on hardware | [repo](https://github.com/dwijjoshi14/fpga-uart-spi) · [timing](https://github.com/dwijjoshi14/fpga-uart-spi/blob/main/docs/timing.rpt) |
| 📈 [**predictive-maintenance-ml**](https://github.com/dwijjoshi14/predictive-maintenance-ml) | Machine failure prediction from process telemetry: physics features, a time-ordered split, and an alarm threshold chosen from a maintenance cost model. | 46 tests; test average precision 0.773; ROC AUC 0.952; synthetic dataset; live FastAPI demo | [repo](https://github.com/dwijjoshi14/predictive-maintenance-ml) · [live demo](https://predictive-maintenance-ml-black.vercel.app) |
| 📐 [**joint-cad-fea**](https://github.com/dwijjoshi14/joint-cad-fea) | Five machined parts for the haptic joint, built headless in FreeCAD, assembled, checked, and analysed. | 0.521 kg total mass; 0.194 kg moving parts; first mode 73.37 Hz; three static load cases on three meshes; 6 A3 drawing sheets | [repo](https://github.com/dwijjoshi14/joint-cad-fea) · [drawing set](https://github.com/dwijjoshi14/joint-cad-fea/blob/main/docs/joint-drawing-set.pdf) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:share:7538325989269987328/) |

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> all_projects/`

| Project | What it is | Stack | Links |
|---|---|---|---|
| [**TANDEM-SIM**](https://github.com/dwijjoshi14/Tandem-Sim) | Switching-level digital twin of a haptic joint with unmodified FOC firmware, 1 MHz inverter model, and two joints over one UDP socket. 46 test cases. | C11, C++20, CMake, UDP | [repo](https://github.com/dwijjoshi14/Tandem-Sim) |
| [**bldc-drive**](https://github.com/dwijjoshi14/bldc-drive) | 20 kHz field oriented drive for a 24 V BLDC motor with software-in-the-loop bench and fault protection. 44 test entries. | C11, CMake, Python | [repo](https://github.com/dwijjoshi14/bldc-drive) |
| [**plc-can-motor-rig**](https://github.com/dwijjoshi14/plc-can-motor-rig) | CAN motor bench rig with DBC contract, simulated nodes, watchdogs, structured text PLC, and acceptance checker. 76 tests. | Python, CAN, DBC, IEC 61131-3 ST | [repo](https://github.com/dwijjoshi14/plc-can-motor-rig) · [live](https://dwijjoshi14.github.io/plc-can-motor-rig/) |
| [**fpga-uart-spi**](https://github.com/dwijjoshi14/fpga-uart-spi) | UART and SPI bridge sharing one register bank, verified by 438 checks and synthesised for iCE40 UP5K. | Verilog-2001, Icarus Verilog, Yosys, nextpnr | [repo](https://github.com/dwijjoshi14/fpga-uart-spi) |
| [**predictive-maintenance-ml**](https://github.com/dwijjoshi14/predictive-maintenance-ml) | Machine failure prediction with physics features and a cost-based alarm threshold. 46 tests. | Python, scikit-learn, FastAPI, Vercel | [repo](https://github.com/dwijjoshi14/predictive-maintenance-ml) · [live](https://predictive-maintenance-ml-black.vercel.app) |
| [**joint-cad-fea**](https://github.com/dwijjoshi14/joint-cad-fea) | Five-part haptic joint: CAD, assembly checks, mass table, static and modal FEA, GD&T drawings. | FreeCAD, CalculiX, Python | [repo](https://github.com/dwijjoshi14/joint-cad-fea) |
| [**tandem-control-model**](https://github.com/dwijjoshi14/tandem-control-model) | Xcos and Python control model of the TANDEM-SIM joint, with no MATLAB licence. 68 tests. | Python, Xcos | [repo](https://github.com/dwijjoshi14/tandem-control-model) |
| [**imu-robotic-arm**](https://github.com/dwijjoshi14/imu-robotic-arm) | STM32 and FreeRTOS gesture-driven 3-DOF servo arm with MPU-6050 and a complementary filter. Hardware bring-up in progress. | C++, STM32, FreeRTOS, I2C | [repo](https://github.com/dwijjoshi14/imu-robotic-arm) |
| [**rtos-task-scheduler**](https://github.com/dwijjoshi14/rtos-task-scheduler) | FreeRTOS three-task closed-loop temperature control: queue, binary semaphore, mutex, watchdog, POSIX simulation layer. 494 checks. | C11, FreeRTOS, POSIX threads, STM32 | [repo](https://github.com/dwijjoshi14/rtos-task-scheduler) |
| [**heat-management-system**](https://github.com/dwijjoshi14/heat-management-system) | Arduino closed-loop thermal controller: TMP36, PWM fan through a PMOS high-side driver, NeoPixel status, LCD. | C++, Arduino, PWM | [repo](https://github.com/dwijjoshi14/heat-management-system) |
| [**dc-circuit-analyzer**](https://github.com/dwijjoshi14/dc-circuit-analyzer) | C++ CLI solver for DC networks by modified nodal analysis. Checks its own KCL residual and power balance. 153 checks. | C++17, Make | [repo](https://github.com/dwijjoshi14/dc-circuit-analyzer) |
| [**ClearShift**](https://github.com/dwijjoshi14/ClearShift) | Structured shift handoffs for clinic teams with urgency flags and an AI brief. Built at the Mind the Product World Product Day hackathon. | Next.js, Supabase, TypeScript, Vercel | [repo](https://github.com/dwijjoshi14/ClearShift) · [live](https://project-ak4dq.vercel.app) |
| [**sentinel-orbit-agent**](https://github.com/dwijjoshi14/sentinel-orbit-agent) | GitLab Duo Agent Platform agent that uses GitLab Orbit to post a blast-radius brief on merge requests. five node types. | GitLab Orbit, Duo Agent Platform, YAML, Python | [repo](https://github.com/dwijjoshi14/sentinel-orbit-agent) · [GitLab](https://gitlab.com/dwijjoshi14/sentinel-orbit-agent) |
| [**clause-check**](https://github.com/dwijjoshi14/clause-check) | Browser-only contract clause reader for freelancers. Nothing is uploaded, stored or tracked. | HTML, CSS, JavaScript | [repo](https://github.com/dwijjoshi14/clause-check) · [live](https://dwijjoshi14.github.io/clause-check/) |
| [**parallax-research**](https://github.com/dwijjoshi14/parallax-research) | Parallax Research Group site: independent research on markets, economics and technology. | Next.js, TypeScript, Tailwind, MDX, Vercel | [repo](https://github.com/dwijjoshi14/parallax-research) · [live](https://www.parallaxresearchgroup.ca/) |
| [**dwijjoshi14.github.io**](https://github.com/dwijjoshi14/dwijjoshi14.github.io) | Personal portfolio, hand-written HTML, CSS and JavaScript with no frameworks. | HTML, CSS, JavaScript | [repo](https://github.com/dwijjoshi14/dwijjoshi14.github.io) · [live](https://dwijjoshi14.github.io) |

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> tech_stack/`

<div align='center'>

**Languages**

[![Languages](https://skillicons.dev/icons?i=c,cpp,python,js,ts,html,css&theme=dark)](https://skillicons.dev)

**Tools and platforms**

[![Tools](https://skillicons.dev/icons?i=git,github,gitlab,vscode,arduino,linux,cmake&theme=dark)](https://skillicons.dev)

</div>

## `> tech_details.md`

| Domain | Technologies |
|---|---|
| **Languages** | C, C++, Python, Verilog, JavaScript, TypeScript, HTML/CSS, SQL, YAML |
| **Embedded** | STM32F103, Arduino Uno, FreeRTOS, I2C, SPI, UART, PWM, ADC, GPIO, PMOS high-side drivers, PlatformIO |
| **Motor control** | field oriented control, space vector modulation, 20 kHz current loop, speed and position loops, dead-time compensation, impedance control, passivity control |
| **Industrial and PLC** | CAN 2.0A, DBC message contracts, IEC 61131-3 structured text, command and heartbeat watchdogs |
| **FPGA** | Verilog-2001, Icarus Verilog, Yosys, nextpnr, iCE40 UP5K |
| **Modelling and analysis** | fixed-step plant models, switching inverter models, two-node thermal model, Xcos, Python, scikit-learn, CalculiX FEA |
| **Mechanical** | FreeCAD, GD&T, tolerance stack-up, STEP export |
| **Web and AI** | Next.js, Supabase, Vercel, Node.js, FastAPI, GitLab Duo Agent Platform, GitLab Orbit |
| **Tools and testing** | Git, GitHub Actions, GitLab CI/CD, CMake, Make, Ninja, Linux, KiCad, MATLAB, GDB, ASan/TSan/UBSan, clang-tidy, cppcheck |

<br/>

<div align='center'>

[![Top Languages](https://github-readme-stats.vercel.app/api/top-langs/?username=dwijjoshi14&layout=compact&theme=dark&hide_border=true&title_color=CC0000&text_color=ffffff&bg_color=0d1117&langs_count=6)](https://github.com/anuraghazra/github-readme-stats)

</div>

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> experience/`

| Role | Organization | When | What I did |
|---|---|---|---|
| **Co-Founder, Technology** | [Parallax Research Group](https://www.parallaxresearchgroup.ca/) | 2026 to present | Co-founded an independent research group. Run the technology desk and ship the daily morning brief. Built the site in Next.js, TypeScript, Supabase and Vercel with double opt-in and DNS authentication. |
| **Webmaster & Full-Stack Developer** | Mechatronics Course Union (MCU), TMU | Apr 2025 to present | Sole developer of [tmutron.ca](https://tmutron.ca/): six hand-coded HTML, CSS and JavaScript pages. Cut hosting from a $240/yr agency quote to $20/yr. |
| **Web Designer** | Can Crops Inc. | May to Jul 2026 | Built and launched a responsive six-page site and a reusable component library for an agri-tech startup. |
| **Intake Worker** | SAFSS | May to Jul 2026 | Managed intake and data entry for 30+ weekly cases and confidential records for 150+ active clients. |
| **Administrative Assistant** | Rosalie Hall | Jul 2024 to Aug 2025 | Rebuilt the Excel client tracking system for 50+ users and cut report generation from about 3 hours to under 45 minutes. |
| **Program Leader, Take the LEAD** | LiftED | Nov 2026 to present | Lead a literacy and leadership program. Students build a Community Action Plan and present it at City Hall. |
| **Senior Program Assistant** | Leacock Foundation | Feb 2023 to Oct 2025 | Tracked outcomes for 100+ students across four streams. Flagged a 15% attendance drop and recovered participation in six weeks. |

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> awards_and_certifications/`

| Award or certificate | Details |
|---|---|
| **Ontario Scholar** | Ontario Scholar Certificate of Recognition, listed on portfolio and resume |
| **House of Commons Certificate of Recognition** | Jan 2026, listed on resume |
| **LiftED Promising Leader Award** | Oct 2026, listed on resume |

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> current_status/`

```bash
$ cat status.log

[DONE]    TANDEM-SIM               switching-level twin, 46 test cases, 7 CTest entries
[DONE]    bldc-drive               v1.0.0-software, 20 kHz FOC, 44 test entries, no hardware yet
[DONE]    plc-can-motor-rig        76 tests, 26 acceptance checks, live replay demo
[DONE]    fpga-uart-spi            438 checks, synthesised for iCE40 UP5K, not on hardware yet
[DONE]    predictive-maintenance-ml 46 tests, live demo
[DONE]    joint-cad-fea            five parts, checked mass table, FEA, drawing set
[DONE]    tandem-control-model     Xcos + Python model, 68 tests
[ACTIVE]  imu-robotic-arm         STM32 + FreeRTOS + MPU-6050, hardware bring-up in progress
[TARGET]  Summer 2027 internship   May to August 2027, embedded, firmware or mechatronics
```

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> contact/`

<div align='center'>

**Open to Summer 2027 internships, May to August 2027 only.**

[Email](mailto:dwijjoshi14@gmail.com) · [LinkedIn](https://www.linkedin.com/in/dwij-joshi-14-tron) · [Portfolio](https://dwijjoshi14.github.io) · [Resume](https://dwijjoshi14.github.io/Dwij_Joshi_Resume_Technical.pdf)

*`// build it, model it, test it, write down what it cannot do.`*

</div>
