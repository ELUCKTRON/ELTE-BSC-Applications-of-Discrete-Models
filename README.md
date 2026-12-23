# 🔢 Applications of Discrete Models — Course Materials

<p align="center">
  <img alt="University: ELTE" src="https://img.shields.io/badge/University-ELTE-1F4E79?style=for-the-badge">
  <img alt="Program: BSc Computer Science" src="https://img.shields.io/badge/Program-BSc%20Computer%20Science-1F4E79?style=for-the-badge">
  <img alt="Semester: 3" src="https://img.shields.io/badge/Semester-3-6A1B9A?style=for-the-badge">
  <img alt="Summaries: 16" src="https://img.shields.io/badge/Summaries-16-B26A00?style=for-the-badge">
  <img alt="Status: Completed" src="https://img.shields.io/badge/Status-Completed-2E7D32?style=for-the-badge">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white">
  <img alt="SageMath" src="https://img.shields.io/badge/SageMath-5B5BD6?style=for-the-badge">
</p>

> **Lecture summaries and practice summaries for the course Applications of Discrete Models, sorted class by class.** Made for students who take this course now, prepare for the exam, or want to learn the topic on their own.

---

## 📖 Table of Contents

- [📚 About the Course](#-about-the-course)
- [🧠 Topics Covered](#-topics-covered)
- [📅 Class by Class](#-class-by-class)
- [📂 Repository Structure](#-repository-structure)
- [🚀 Getting Started](#-getting-started)
- [🔗 External Resources](#-external-resources)
- [📜 Disclaimer](#-disclaimer)
- [🌟 Star This Repo](#-star-this-repo)

---

## 📚 About the Course

| Detail | Info |
|---|---|
| **🏫 University** | Eötvös Loránd University (ELTE), Budapest |
| **🎓 Program** | BSc Computer Science |
| **📆 Semester** | 3 |
| **📘 Lectures** | 6 summaries (PDF and Markdown) |
| **📝 Practices** | 10 summaries (PDF and Markdown) |
| **🧰 Tools** | Python, SageMath |

Semester 3 course applying number theory and algebra to computing and cryptography. It covers divisibility and primes, GCD and the extended Euclidean algorithm, congruences and the Chinese remainder theorem, modular exponentiation and discrete logarithms, primality testing, Diffie-Hellman key agreement, polynomial arithmetic and CRC, polynomial interpolation and secret sharing.

🎯 In this course we learned how number theory works inside real systems, such as key exchange, error checking and secret sharing.

---

## 🧠 Topics Covered

- **Divisibility** — primes, GCD and the extended Euclidean algorithm
- **Congruences** — modular inverse and the Chinese remainder theorem
- **Modular exponentiation** — orders and discrete logarithms
- **Prime numbers** — Fermat and Miller-Rabin tests, generation of large primes
- **Diffie-Hellman** — agree on a key in public
- **Polynomials** — CRC, interpolation and secret sharing

---

## 📅 Class by Class

The number of a class is also the number at the start of the file names, so every file with `01-` belongs to class 1. A missing number means that there is no summary for this class.

| Class | Lecture | Practice |
|:---:|---|---|
| **01** | – | [Discrete Representations and Computational Tools](<practices/01-discrete-representations-and-computational-tools.pdf>) |
| **02** | – | [Divisibility and Prime Numbers](<practices/02-divisibility-and-prime-numbers.pdf>) |
| **03** | [GCD, Bezout Coefficients and the Extended Euclidean Algorithm](<lectures/03-gcd-bezout-and-eea.pdf>) | [GCD, Bezout Coefficients and the Extended Euclidean Algorithm](<practices/03-gcd-bezout-and-eea.pdf>) |
| **04** | – | [Congruences, Modular Inverses and the Chinese Remainder Theorem](<practices/04-congruences-modular-inverses-and-crt.pdf>) |
| **05** | [Modular Exponentiation, Orders and Discrete Logarithms](<lectures/05-modular-exponentiation-orders-and-discrete-logs.pdf>) | [Modular Exponentiation, Orders and Discrete Logarithms](<practices/05-modular-exponentiation-orders-and-discrete-logs.pdf>) |
| **06** | [Prime Generation and Primality Testing](<lectures/06-prime-generation-and-primality-testing.pdf>) | [Prime Generation and Primality Testing](<practices/06-prime-generation-and-primality-testing.pdf>) |
| **09** | [Diffie-Hellman Key Agreement](<lectures/09-diffie-hellman-key-agreement.pdf>) | [Diffie-Hellman Key Agreement](<practices/09-diffie-hellman-key-agreement.pdf>) |
| **11** | – | [Polynomial Arithmetic and CRC](<practices/11-polynomial-arithmetic-and-crc.pdf>) |
| **12** | [Polynomial Interpolation and Reconstruction](<lectures/12-polynomial-interpolation-and-reconstruction.pdf>) | [Polynomial Interpolation and Reconstruction](<practices/12-polynomial-interpolation-and-reconstruction.pdf>) |
| **13** | [Secret Sharing](<lectures/13-secret-sharing.pdf>) | [Secret Sharing](<practices/13-secret-sharing.pdf>) |

---

## 📂 Repository Structure

Click a name to open it. ✅ is in this repository, 🔒 is not included.

<pre>
<b>Applications of Discrete Models/</b>
│
├── ✅ <a href="README.md">README.md</a>
│
├── <b>lectures/</b>  <i>6 summaries (PDF + md)</i>
│   ├── ✅ <a href="lectures/03-gcd-bezout-and-eea.pdf">03-gcd-bezout-and-eea</a>  (<a href="lectures/03-gcd-bezout-and-eea.md">md</a>)
│   ├── ✅ <a href="lectures/05-modular-exponentiation-orders-and-discrete-logs.pdf">05-modular-exponentiation-orders-and-discrete-logs</a>  (<a href="lectures/05-modular-exponentiation-orders-and-discrete-logs.md">md</a>)
│   ├── ✅ <a href="lectures/06-prime-generation-and-primality-testing.pdf">06-prime-generation-and-primality-testing</a>  (<a href="lectures/06-prime-generation-and-primality-testing.md">md</a>)
│   ├── ✅ <a href="lectures/09-diffie-hellman-key-agreement.pdf">09-diffie-hellman-key-agreement</a>  (<a href="lectures/09-diffie-hellman-key-agreement.md">md</a>)
│   ├── ✅ <a href="lectures/12-polynomial-interpolation-and-reconstruction.pdf">12-polynomial-interpolation-and-reconstruction</a>  (<a href="lectures/12-polynomial-interpolation-and-reconstruction.md">md</a>)
│   └── ✅ <a href="lectures/13-secret-sharing.pdf">13-secret-sharing</a>  (<a href="lectures/13-secret-sharing.md">md</a>)
│
├── <b>practices/</b>  <i>10 summaries (PDF + md) + code</i>
│   ├── ✅ <a href="practices/01-discrete-representations-and-computational-tools.pdf">01-discrete-representations-and-computational-tools</a>  (<a href="practices/01-discrete-representations-and-computational-tools.md">md</a>)
│   ├── ✅ <a href="practices/02-divisibility-and-prime-numbers.pdf">02-divisibility-and-prime-numbers</a>  (<a href="practices/02-divisibility-and-prime-numbers.md">md</a>)
│   ├── ✅ <a href="practices/03-gcd-bezout-and-eea.pdf">03-gcd-bezout-and-eea</a>  (<a href="practices/03-gcd-bezout-and-eea.md">md</a>)
│   ├── ✅ <a href="practices/04-congruences-modular-inverses-and-crt.pdf">04-congruences-modular-inverses-and-crt</a>  (<a href="practices/04-congruences-modular-inverses-and-crt.md">md</a>)
│   ├── ✅ <a href="practices/05-modular-exponentiation-orders-and-discrete-logs.pdf">05-modular-exponentiation-orders-and-discrete-logs</a>  (<a href="practices/05-modular-exponentiation-orders-and-discrete-logs.md">md</a>)
│   ├── ✅ <a href="practices/06-prime-generation-and-primality-testing.pdf">06-prime-generation-and-primality-testing</a>  (<a href="practices/06-prime-generation-and-primality-testing.md">md</a>)
│   ├── ✅ <a href="practices/06-prime-generation-and-primality-testing-my-functions.py">06-prime-generation-and-primality-testing-my-functions.py</a>
│   ├── ✅ <a href="practices/09-diffie-hellman-key-agreement.pdf">09-diffie-hellman-key-agreement</a>  (<a href="practices/09-diffie-hellman-key-agreement.md">md</a>)
│   ├── ✅ <a href="practices/11-polynomial-arithmetic-and-crc.pdf">11-polynomial-arithmetic-and-crc</a>  (<a href="practices/11-polynomial-arithmetic-and-crc.md">md</a>)
│   ├── ✅ <a href="practices/12-polynomial-interpolation-and-reconstruction.pdf">12-polynomial-interpolation-and-reconstruction</a>  (<a href="practices/12-polynomial-interpolation-and-reconstruction.md">md</a>)
│   └── ✅ <a href="practices/13-secret-sharing.pdf">13-secret-sharing</a>  (<a href="practices/13-secret-sharing.md">md</a>)
│
└── 🔒 university/  <i>slides and sheets from the university, not included</i>
</pre>

---

## 🚀 Getting Started

```bash
# runs its own tests, only standard Python is needed
python practices/06-prime-generation-and-primality-testing-my-functions.py
```

---

## 🔗 External Resources

| Resource | What it is good for |
|---|---|
| [SageMath](https://www.sagemath.org/) | Free mathematics software |
| [CrypTool-Online](https://www.cryptool.org/en/cto/) | Try the algorithms in the browser |

---

## 📜 Disclaimer

This repository is for learning only. It is a student project, not an official page of ELTE, and not connected to it.

- Slides, exercise sheets, official solutions and exam papers belong to the university and their authors.
- There can be mistakes. Check important things with the official course material.
- Use this material to learn, not to submit it as homework.

---

## 🌟 Star This Repo

If these materials help you, please give this repository a ⭐. It costs one click and helps other students to find it.

Found a mistake? Open an issue, every correction is welcome.

---

<p align="center">
  Made with 🔢 by <a href="https://github.com/ELUCKTRON">ELUCKTRON</a> for computer science students
</p>
