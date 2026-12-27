<div align="center">

<img width="100%" alt="Shivanshu Gupta — Applied AI, Computer Vision and GPU Computing" src="./assets/header.svg"/>

<img alt="Building vision models and benchmarking CUDA inference" src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=2800&pause=1100&color=22D3EE&center=true&vCenter=true&width=760&lines=Teaching+a+CNN+to+read+handwritten+digits;Benchmarking+inference+on+an+RTX+5060;Forecasting+campus+energy+demand+with+Python;Building+APIs+with+FastAPI"/>

<br/><br/>
<a href="https://www.linkedin.com/in/shivu-gupta-6b99b4380/"><img alt="LinkedIn-Connect" src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge"/></a>
<a href="mailto:shivugupta363@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/></a>
<a href="https://shivanshuguptaportfolio.me/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-5046C7?style=for-the-badge&logo=googlechrome&logoColor=white"/></a>

</div>

---

## 👋 About Me

I'm **Shivanshu Gupta**, an MCA student specializing in **Artificial Intelligence at Bennett University** in Greater Noida. I build computer vision models and software for the web, Windows and Android.

My thesis started with a question. **When does a GPU beat a CPU at reading handwritten digits?** On my laptop, the CPU won for a single image. At 128 images, the GPU finished in **0.141 ms** including data transfers, compared with **3.270 ms** for the CPU.

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=rect&height=4&color=0:22D3EE,50:6366F1,100:A78BFA&animation=twinkling"/>

## 🚀 Featured Projects

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/sgshiv001/GPU-Accelerated-Visual-Pattern-Matching./"><img width="100%" src="./assets/vision.svg" alt="GPU-Accelerated Visual Pattern Matching"/></a>

For my **GPU-Accelerated Visual Pattern Matching** thesis, I built a CUDA digit classifier. It matched PyTorch on all 360 test images.

`CUDA C++` `PyTorch` `Python`

[View repository ↗](https://github.com/sgshiv001/GPU-Accelerated-Visual-Pattern-Matching./) · [Try the demo ↗](https://sgshiv001.github.io/GPU-Accelerated-Visual-Pattern-Matching./)

</td>
<td width="50%" valign="top">

<a href="https://github.com/sgshiv001/TRADE-VELOCITY"><img width="100%" src="./assets/trade.svg" alt="TradeVelocity"/></a>

I built **TradeVelocity’s** order-matching engine for a team project at Bennett. It handles partial fills and matches orders by price, then arrival time.

`Python` `React` `PostgreSQL`

[View repository ↗](https://github.com/sgshiv001/TRADE-VELOCITY)

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/sgshiv001/Verdyn-AI-Campus-Digital-Twin"><img width="100%" src="./assets/verdyn.svg" alt="Verdyn"/></a>

**Verdyn** helps facilities teams forecast electricity and water demand. Upload a CSV or explore two years of simulated readings from 10 buildings.

`Python` `FastAPI` `Uvicorn`

[View repository ↗](https://github.com/sgshiv001/Verdyn-AI-Campus-Digital-Twin)

</td>
<td width="50%" valign="top">

<a href="https://github.com/sgshiv001/inventrack-inventory-management"><img width="100%" src="./assets/inventory.svg" alt="InvenTrack"/></a>

Retailers use **InvenTrack** to plan reorders and record deliveries on Windows and the web. Each receipt updates stock and the ledger in one transaction.

`Node.js` `SQLite` `Electron`

[View repository ↗](https://github.com/sgshiv001/inventrack-inventory-management)

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/sgshiv001/LAPCONT"><img width="100%" src="./assets/lapcont.svg" alt="LapCont"/></a>

**LapCont** is an Android companion prototype for Windows. Pair by QR code, choose which controls the phone can use and lock the PC remotely.

`Kotlin` `C# / .NET` `Go`

[View repository ↗](https://github.com/sgshiv001/LAPCONT)

</td>
<td width="50%" valign="top">

<a href="https://github.com/sgshiv001/NEET-Fortress"><img width="100%" src="./assets/exam.svg" alt="Exam Fortress"/></a>

**Exam Fortress** is an assessment prototype. Teachers build question banks and generate randomized papers. Students can resume timed tests and review answers.

`React` `Vinext` `Cloudflare`

[View repository ↗](https://github.com/sgshiv001/NEET-Fortress)

</td>
</tr>
</table>

<details>
<summary><strong>🔍 Engineering details and benchmark results</strong></summary>

**CUDA Vision** · My CNN recognized 347 of 360 handwritten digits (96.39%). The HOG–PCA–SVM baseline recognized 336 (93.33%). I timed the fused CUDA implementation on an RTX 5060 Laptop GPU against single-threaded PyTorch on an Intel Core i7-14650HX.

| Images per batch | CPU | GPU including transfers |
| ---: | ---: | ---: |
| 1 | 0.057 ms | 0.065 ms |
| 8 | 0.315 ms | 0.069 ms |
| 128 | 3.270 ms | 0.141 ms |
| 512 | 12.738 ms | 0.453 ms |

Fusing layers reduced GPU compute time by 13.7% at batch size 128 with the data already on the device. [Reproduce the benchmark](https://github.com/sgshiv001/GPU-Accelerated-Visual-Pattern-Matching./blob/HEAD/vision/BENCHMARK.md)

[![Windows dashboard showing digit recognition and GPU timings](https://raw.githubusercontent.com/sgshiv001/GPU-Accelerated-Visual-Pattern-Matching./HEAD/docs/screenshots/windows-live-cuda.jpg)](https://sgshiv001.github.io/GPU-Accelerated-Visual-Pattern-Matching./)

**TradeVelocity** · A heap finds the best available price. At each price, a FIFO queue gives earlier orders priority. [Read the architecture notes](https://github.com/sgshiv001/TRADE-VELOCITY/blob/HEAD/docs/architecture.md)

**Verdyn** · The importer checks each CSV independently and keeps valid datasets available after a restart.

**InvenTrack** · The Node.js API checks the user's role before each inventory change. A SQLite transaction keeps stock counts and ledger entries in sync.

**LapCont** · The Windows companion lets the PC owner grant access separately for the camera and microphone and stop both together.

**Exam Fortress** · Coordinators set the question count, time limit and scoring rules. The timed runner draws questions from the selected bank and saves progress in the browser.

</details>

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=rect&height=4&color=0:22D3EE,50:6366F1,100:A78BFA&animation=twinkling"/>

## 📊 GitHub Activity

<p align="center">
  <img width="49%" src="./assets/stats.svg" alt="GitHub stats including contributions over the last 365 days"/>
  <img width="49%" src="./assets/streak.svg" alt="Current and longest contribution streaks in days"/>
  <br/>
  <img width="62%" src="./assets/languages.svg" alt="Most used programming languages by code size"/>
  <br/>
  <img width="100%" src="./assets/snake.svg" alt="A cyan snake traces my GitHub contributions across the past year. Brighter violet squares represent busier days."/>
</p>

<p align="center"><sub>Language percentages reflect code bytes in my public, non-fork repositories. Stats and the contribution snake refresh daily.</sub></p>

## 🧩 Technical Skills

<div align="center">

**Programming Languages**

<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img alt="C" src="https://img.shields.io/badge/C-425B91?style=for-the-badge&logo=c&logoColor=white"/>
<img alt="C++" src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white"/>
<img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-AE7200?style=for-the-badge&logo=javascript&logoColor=white"/>
<img alt="SQL" src="https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white"/>

**Computer Science Fundamentals**

<img alt="Data Structures" src="https://img.shields.io/badge/Data%20Structures-1D4ED8?style=for-the-badge"/>
<img alt="Algorithms" src="https://img.shields.io/badge/Algorithms-6D28D9?style=for-the-badge"/>
<img alt="Object-Oriented Programming" src="https://img.shields.io/badge/Object--Oriented%20Programming-0E7490?style=for-the-badge"/>

**Machine Learning & Computer Vision**

<img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-DA452B?style=for-the-badge&logo=pytorch&logoColor=white"/>
<img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-ED8300?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
<img alt="CNNs" src="https://img.shields.io/badge/CNNs-6D5AE6?style=for-the-badge"/>
<img alt="SVM" src="https://img.shields.io/badge/SVM-0E7490?style=for-the-badge"/>
<img alt="HOG" src="https://img.shields.io/badge/HOG-0369A1?style=for-the-badge"/>
<img alt="PCA" src="https://img.shields.io/badge/PCA-4338CA?style=for-the-badge"/>
<img alt="Feature Extraction" src="https://img.shields.io/badge/Feature%20Extraction-4F46E5?style=for-the-badge"/>
<img alt="Model Evaluation" src="https://img.shields.io/badge/Model%20Evaluation-2563EB?style=for-the-badge"/>

**GPU Computing & Performance**

<img alt="CUDA C++" src="https://img.shields.io/badge/CUDA%20C%2B%2B-518107?style=for-the-badge&logo=nvidia&logoColor=white"/>
<img alt="Kernel Fusion" src="https://img.shields.io/badge/Kernel%20Fusion-4F46E5?style=for-the-badge"/>
<img alt="Nsight Systems" src="https://img.shields.io/badge/Nsight%20Systems-34567A?style=for-the-badge"/>
<img alt="Inference Benchmarking" src="https://img.shields.io/badge/Inference%20Benchmarking-0F766E?style=for-the-badge"/>
<img alt="cuBLAS" src="https://img.shields.io/badge/cuBLAS-487109?style=for-the-badge&logo=nvidia&logoColor=white"/>
<img alt="CUDA Events" src="https://img.shields.io/badge/CUDA%20Events-155E75?style=for-the-badge"/>
<img alt="Compute Sanitizer" src="https://img.shields.io/badge/Compute%20Sanitizer-334155?style=for-the-badge"/>
<img alt="Matrix Tiling" src="https://img.shields.io/badge/Matrix%20Tiling-5947B3?style=for-the-badge"/>

**Frontend & Desktop**

<img alt="React" src="https://img.shields.io/badge/React-087693?style=for-the-badge&logo=react&logoColor=white"/>
<img alt="HTML5" src="https://img.shields.io/badge/HTML5-C84B28?style=for-the-badge&logo=html5&logoColor=white"/>
<img alt="CSS" src="https://img.shields.io/badge/CSS-663399?style=for-the-badge&logo=css&logoColor=white"/>
<img alt="Electron" src="https://img.shields.io/badge/Electron-255266?style=for-the-badge&logo=electron&logoColor=white"/>

**Backend & APIs**

<img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
<img alt="Uvicorn" src="https://img.shields.io/badge/Uvicorn-4051B5?style=for-the-badge"/>
<img alt="Node.js" src="https://img.shields.io/badge/Node.js-357238?style=for-the-badge&logo=nodedotjs&logoColor=white"/>
<img alt="REST APIs" src="https://img.shields.io/badge/REST%20APIs-0E7490?style=for-the-badge"/>

**Databases & Developer Tools**

<img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-4169A1?style=for-the-badge&logo=postgresql&logoColor=white"/>
<img alt="MySQL" src="https://img.shields.io/badge/MySQL-00618A?style=for-the-badge&logo=mysql&logoColor=white"/>
<img alt="SQLite" src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white"/>
<img alt="Git" src="https://img.shields.io/badge/Git-E4492C?style=for-the-badge&logo=git&logoColor=white"/>
<img alt="GitHub" src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white"/>
<img alt="VS Code" src="https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge"/>
<img alt="Cloudflare" src="https://img.shields.io/badge/Cloudflare-CB5311?style=for-the-badge&logo=cloudflare&logoColor=white"/>

</div>

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=rect&height=4&color=0:22D3EE,50:6366F1,100:A78BFA&animation=twinkling"/>

## 🎯 Currently Focusing On

- Comparing **computer vision models** on the same test images to understand where they make mistakes.
- Measuring how **batch size and data transfers** affect CUDA inference speed.
- Using **time-series forecasting** to spot unusual patterns in campus electricity and water use.
- Building **Python and FastAPI** services that make model results easy to explore.

## 💼 Open To

**AI/ML Internships · Computer Vision Internships · Entry-Level AI Engineering Roles**

I'd love to work with a team where I can train and evaluate models, improve inference speed and build software around them.

---

## 🤝 Let's Connect

<div align="center">

<a href="https://www.linkedin.com/in/shivu-gupta-6b99b4380/"><img alt="LinkedIn-Connect" src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge"/></a>
<a href="mailto:shivugupta363@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white"/></a>
<a href="https://shivanshuguptaportfolio.me/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-5046C7?style=for-the-badge&logo=googlechrome&logoColor=white"/></a>

<br/><br/>

**Working on computer vision or GPU computing? I’d love to compare notes.**

<img width="100%" alt="" src="https://capsule-render.vercel.app/api?type=waving&section=footer&height=110&color=0:0B1020,50:172554,100:312E81"/>

</div>
