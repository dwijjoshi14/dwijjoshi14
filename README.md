<div align='center'>

<a href='https://git.io/typing-svg'><img src='https://readme-typing-svg.demolab.com?font=Share+Tech+Mono&size=28&duration=3000&pause=1000&color=CC0000&center=true&vCenter=true&width=700&lines=Hey%2C+I%27m+Dwij+Joshi;Mechatronics+%40+TMU;Embedded+Systems+%7C+Firmware+%7C+Robotics;Building+things+that+move+and+think.' alt='Typing SVG' /></a>

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

```
         ╔══════════════════════════════════════════════════════════════╗
         ║  DWIJ JOSHI  //  MECHATRONICS ENG  //  TMU  //  2029         ║
         ║  Scarborough, ON  ·  Embedded · Firmware · Control Systems   ║
         ╚══════════════════════════════════════════════════════════════╝
```

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-dwij--joshi--14--tron-CC0000?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/dwij-joshi-14-tron)
[![Portfolio](https://img.shields.io/badge/Portfolio-dwijjoshi14.github.io-CC0000?style=for-the-badge&logo=githubpages&logoColor=white)](https://dwijjoshi14.github.io)
[![Email](https://img.shields.io/badge/Email-dwijjoshi14%40gmail.com-CC0000?style=for-the-badge&logo=gmail&logoColor=white)](mailto:dwijjoshi14@gmail.com)

</div>

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> featured_build/`

![Two simulated joint angles over one UDP socket, with and without a two port passivity controller](https://raw.githubusercontent.com/dwijjoshi14/newProjectX/main/docs/figures/day6_pair.png)

**TANDEM-SIM** is where to start. It is a switching level digital twin of a haptic robot joint, with field oriented control firmware written in C11 running inside it unmodified. The same sources compile for a Cortex M4 in 8271 bytes against a 16384 byte budget, with no libm and no operating system, and the build fails the moment they reach for anything the target does not have.

Two of those joints make a pair. Each one is its own process with its own plant, encoder noise and bridge, and they talk over a real UDP socket in 40 byte packets, once per control window. At 8 ms of delay a pair released 2 mrad apart ends 0.696 rad apart. A passivity controller at each end holds that to 0.111 rad. The two port observer was within a few percent of the one port one everywhere and 17 percent worse at the longest delay, and that negative is published next to the numbers that worked.

| read this | why |
|---|---|
| [the numbers](https://github.com/dwijjoshi14/newProjectX/blob/main/docs/results.md) | every figure in the project, with its method and the commit that produced it |
| [what it cannot tell you](https://github.com/dwijjoshi14/newProjectX/blob/main/docs/model-limits.md) | the honest list, longer than the list of things it has |
| [the firmware](https://github.com/dwijjoshi14/newProjectX/blob/main/firmware/src/firmware.c) | the same file the microcontroller build compiles |

It builds and tests from a clean checkout in three commands, CI runs those on every push, and every figure in it is stamped with the commit that produced it. Nothing in that repository is called measured, because nothing in it was measured.

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> about_me.txt`

```yaml
name       : Dwij Joshi
program    : Mechatronics Engineering at Toronto Metropolitan University
grad_year  : April 2029
location   : Scarborough, ON
focus      : Embedded Systems · Firmware · Robotics · Control Systems
looking_for: Jan 2027 internship, embedded systems, firmware or mechatronics
```

I came in through computer engineering and moved to mechatronics because the interesting part was always where software meets a motor, a sensor or a bus. I write the firmware, model the thing it drives, and then try to break both with tests before anything is plugged in.

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> tech_stack.sh`

<div align='center'>

**Languages**

[![My Skills](https://skillicons.dev/icons?i=cpp,c,python,js,html,css&theme=dark)](https://skillicons.dev)

**Tools and platforms**

[![My Skills](https://skillicons.dev/icons?i=git,github,gitlab,vscode,arduino,linux,figma&theme=dark)](https://skillicons.dev)

**Frameworks and environments**

[![My Skills](https://skillicons.dev/icons?i=react,nodejs,cmake&theme=dark)](https://skillicons.dev)

</div>

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> tech_details.md`

| Domain | Technologies |
|---|---|
| **Embedded** | STM32, Arduino, FreeRTOS, MPU-6050, TMP36, PWM, ADC, I2C, SPI, UART, GPIO, PMOS drivers, PlatformIO |
| **Motor control** | field oriented control, space vector modulation, current and speed loops, dead time compensation, impedance control, two port passivity |
| **Modelling** | fixed step plant models, 1 MHz switching inverter, thermal two node winding model, Python analysis and figures |
| **Languages** | C, C++, Python, JavaScript, TypeScript, HTML/CSS, SQL, Java, YAML |
| **AI and agents** | GitLab Duo Agent Platform, GitLab Orbit knowledge graph, prompt engineering, REST APIs |
| **Web** | Next.js, Supabase, Vercel, Node.js |
| **Tools** | Git, GitHub, GitLab, VS Code, Linux, MATLAB, KiCad, Tinkercad, Make, CMake, Ninja |
| **Testing** | unit and black box testing, POSIX simulation layers, fault injection, sanitizers, warnings as errors |
| **CI/CD** | GitHub Actions, GitLab CI/CD, YAML pipelines, static analysis, clang format gates |

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> pinned_projects/`

| Project | Description | Stack |
|---|---|---|
| 🧪 [**TANDEM-SIM**](https://github.com/dwijjoshi14/newProjectX) | Switching level digital twin of a haptic joint. Real field oriented control firmware in C11, a 1 MHz inverter, and two joints over one UDP socket. 46 test cases, every number simulated and stamped with its commit | C11, C++20, CMake, UDP, passivity control |
| 🦾 [**imu-robotic-arm**](https://github.com/dwijjoshi14/imu-robotic-arm) | STM32 and FreeRTOS gesture driven 3 DOF servo arm. MPU-6050, complementary filter, under 10 ms latency | C++, STM32, FreeRTOS, MPU-6050 |
| 🛡️ [**sentinel-orbit-agent**](https://github.com/dwijjoshi14/sentinel-orbit-agent) | GitLab Transcend 2026. Orbit powered blast radius agent for merge requests, 8 node types, brief in under a minute | YAML, Python, GitLab Orbit |
| 🏥 [**ClearShift**](https://github.com/dwijjoshi14/ClearShift) | Hackathon build. Structured shift handoffs for clinic teams, live full stack app with urgency flags and an AI brief | Next.js, Supabase, TypeScript |
| ⚙️ [**rtos-task-scheduler**](https://github.com/dwijjoshi14/rtos-task-scheduler) | FreeRTOS three task temperature control, queue, semaphore, mutex, POSIX simulation layer, STM32 portable, 494 checks | C, FreeRTOS, STM32 |
| 🌡️ [**heat-management-system**](https://github.com/dwijjoshi14/heat-management-system) | Arduino closed loop thermal controller. TMP36, PWM fan, NeoPixel status, LCD output | C++, Arduino, PWM |
| 🔌 [**dc-circuit-analyzer**](https://github.com/dwijjoshi14/dc-circuit-analyzer) | CLI solver for arbitrary DC networks by nodal analysis, checks its own KCL residual and power balance | C++, CLI |

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> top_languages`

<div align='center'>

[![Top Languages](https://github-readme-stats-sigma-five.vercel.app/api/top-langs/?username=dwijjoshi14&layout=compact&theme=dark&hide_border=true&title_color=CC0000&text_color=ffffff&bg_color=0d1117&langs_count=6)](https://github.com/anuraghazra/github-readme-stats)

</div>

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

## `> currently_building`

```bash
$ cat status.log

[DONE]     TANDEM-SIM          · switching level twin of a haptic joint, two joints over one socket, 7 days
[SHIPPED]  ClearShift           · full stack handoff tool, Mind the Product hackathon, live on Vercel
[SHIPPED]  sentinel-orbit-agent · Orbit powered blast radius agent, GitLab Transcend 2026
[ACTIVE]   imu-robotic-arm      · STM32, FreeRTOS, MPU-6050, hardware arriving soon
[TARGET]   Jan 2027 internship  · embedded systems, firmware, mechatronics
```

<br/>

<img src='https://capsule-render.vercel.app/api?type=rect&color=CC0000&height=3&section=header&width=100%' />

<div align='center'>

*`// always building. always shipping.`*

</div>
