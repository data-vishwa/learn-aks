<div align="center">

# Learn AKS and Kubernetes

**Interactive, step by step courses that open in your browser, even offline.**

Two courses on Kubernetes and Azure AKS, three on AI, and the tool that builds them.

![Courses](https://img.shields.io/badge/courses-5-9fd0ff?style=flat-square)
![Lessons](https://img.shields.io/badge/lessons-95-a5e8b4?style=flat-square)
![Steps](https://img.shields.io/badge/steps-753-ffe066?style=flat-square)
![Python](https://img.shields.io/badge/python-3.9%2B-cdbdff?style=flat-square)
![Dependencies](https://img.shields.io/badge/dependencies-none-ffc089?style=flat-square)

![A lesson about the Kubernetes control plane](docs/light.png)

</div>

## What is this?

Each lesson is a small story. You press **Next**, the diagram changes, and one new idea appears. The numbers on top move with the story, and the sources are linked in the lesson.

- **One file per course.** `index.html` has everything inside: fonts, diagrams and text. No server, no internet needed.
- **Written as JSON, checked by a script.** `build.py` finds broken links, overlapping labels and missing sources before you see the page.
- **Works as a Claude skill.** Ask for a course on a topic, and Claude does the research and writes the lessons in this format.

## Courses

| Course | Modules | Lessons | Steps | Good for |
|---|:---:|:---:|:---:|---|
| [Kubernetes and AKS, Step by Step](courses/kubernetes-and-aks) | 9 | 42 | 323 | Learning Kubernetes and Azure AKS from zero |
| [AKS and Kubernetes: 5,000 to 50,000 Cheques](courses/aks-cheque-scaling) | 8 | 33 | 251 | One real scaling case, from start to end |
| [Open-Weight Models and Their Layers](courses/open-weight-models) | 4 | 12 | 105 | What is inside an open LLM |
| [AI Engineering](courses/ai-engineering) | 3 | 4 | 38 | Retrieval, tools and agents |
| [Neural Networks](courses/neural-networks) | 2 | 4 | 36 | How a network learns |

<details>
<summary><b>See all 42 lessons of Kubernetes and AKS</b></summary>

<br>

**1. Before Kubernetes**

- Servers, Apps and Workloads
- The Monolith
- Microservices
- From Machines to Containers

**2. Containers and Images**

- Images and Layers
- Inside a Container
- Registries, Tags and Digests
- Why We Need an Orchestrator

**3. How Kubernetes Works**

- What Is Kubernetes?
- The Control Plane
- What Is a Node?
- YAML and kubectl
- What Happens When You Apply

**4. Workloads**

- Pods
- Pod Life and Health
- Deployments
- StatefulSets
- DaemonSets, Jobs and CronJobs
- Namespaces and Labels
- Monolith vs Microservices on Kubernetes

**5. Networking**

- The Pod Network
- Services
- DNS and Service Names
- Ingress and Gateway
- Network Policies

**6. Config, Storage, Resources, Access**

- ConfigMaps and Secrets
- Volumes and Storage
- Requests, Limits and QoS
- Scheduling
- RBAC, Who May Do What

**7. AKS in Detail**

- What Is AKS?
- Create a Cluster
- Node Pools
- AKS Networking
- AKS Identity and Access

**8. Scale and Operate**

- Scaling Pods
- Scaling Nodes
- Upgrades
- Troubleshooting
- Cost, and When to Use AKS

**9. One Real Example: Cheques**

- Design a Cheque Workload
- From 5,000 to 50,000

</details>

## Also in this repo

[**Senior AI Engineer Interview Guide**](ai-engineer-interview): 74 lessons and 168 practice questions on RAG, agents, Azure and system design.

## Open a course

**Online:** [learn-aks.vercel.app](https://learn-aks.vercel.app), no login needed.

**On a phone or iPad:** diagrams rearrange to fit the screen, Back and Next stay at the bottom, and you can swipe between steps. On iPhone, use Share, then *Add to Home Screen*, to open it like an app.

**On your computer:**

```bash
git clone https://github.com/data-vishwa/learn-aks.git
cd learn-aks
```

Then open the `index.html` of any course:

| System | Command |
|---|---|
| Windows | `start courses\kubernetes-and-aks\index.html` |
| macOS | `open courses/kubernetes-and-aks/index.html` |
| Linux | `xdg-open courses/kubernetes-and-aks/index.html` |

> GitHub shows the HTML file as code, not as a page. So please download or clone it first.

## Screens

| Dark mode | Phone |
|:---:|:---:|
| <img src="docs/dark.png" width="620" alt="A lesson on Kubernetes Services in dark mode"> | <img src="docs/phone.png" width="200" alt="A lesson on YAML on a phone"> |

## Make or change a course

```mermaid
flowchart LR
    A[Research notes<br>research.md] --> B[Outline<br>course.json]
    B --> C[Lessons<br>lessons/*.json]
    C --> D{build.py<br>checks}
    D -- errors --> C
    D -- all good --> E[index.html]
```

1. Edit a file in `courses/<name>/lessons/`, or make a new course folder.
2. Build it:

   ```bash
   python3 scripts/build.py courses/kubernetes-and-aks
   ```

3. Fix what the script reports, and open `index.html` again.

To check that the builder itself is fine:

```bash
python3 scripts/build.py --test
```

All fields of a lesson are explained in [references/lesson-format.md](references/lesson-format.md).

**Change the colours or the font:** edit the top part of [assets/template.html](assets/template.html), then build each course again.

## Use it as a Claude skill

Copy this folder to your Claude skills folder:

```bash
mkdir -p ~/.claude/skills
cp -r . ~/.claude/skills/learn-course
```

Then ask, for example: *"make a course on Kafka"*. The instructions are in [SKILL.md](SKILL.md). They save new courses in `~/Documents/learn-course/courses/`.

## Folder structure

```text
learn-aks/
├── SKILL.md                  instructions for Claude
├── assets/
│   ├── template.html         the player: design, diagrams, navigation
│   └── FONT-LICENSE.txt      licence of the Kalam font
├── scripts/
│   └── build.py              checks a course and makes index.html
├── references/
│   └── lesson-format.md      every field of a lesson
├── example/                  small example used by the self test
├── courses/
│   └── <course>/
│       ├── course.json       modules and lesson order
│       ├── lessons/*.json    one file per lesson
│       ├── research.md       claims, numbers and links
│       └── index.html        the finished course
└── docs/                     pictures for this README
```

## Good to know

- **Examples are invented.** Pine Shop, Harbour Bank and their numbers are made up for teaching. The lessons say this below the diagram.
- **The surge timings are simulated.** They come from [simulate.py](courses/aks-cheque-scaling/simulate.py), not from a real cluster.
- **Commands are not tested on a live cluster.** Try the `az` and `kubectl` commands in a test subscription first.
- **Cloud limits and prices change.** Facts in the two AKS courses were checked in December 2026. Please check the official docs before a real decision.
- **The font** is Kalam, under the SIL Open Font License.
