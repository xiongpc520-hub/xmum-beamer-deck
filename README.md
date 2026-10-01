<div align="center">
  <h1>XMUM Beamer Deck</h1>
  <p><b>Official-Themed Deep Blue LaTeX Beamer Presentation Suite for Xiamen University Malaysia (XMUM)</b></p>

  <p>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square" alt="License: MIT"></a>
    <img src="https://img.shields.io/badge/LaTeX-XeLaTeX-green.svg?style=flat-square&logo=latex" alt="Compiler: XeLaTeX">
    <img src="https://img.shields.io/badge/Aspect_Ratio-16:9-orange.svg?style=flat-square" alt="Aspect Ratio 16:9">
    <img src="https://img.shields.io/badge/University-Xiamen_University_Malaysia-003366.svg?style=flat-square" alt="XMUM">
  </p>
</div>

---

## 📖 Overview

**XMUM Beamer Deck** is a presentation template engineered specifically for students, researchers, and faculty at **Xiamen University Malaysia (厦门大学马来西亚分校)**.

Designed with XMUM's signature navy-blue visual identity, it provides a turnkey LaTeX solution for:
- 🎓 **Course Project Presentations & Final Defenses** (e.g., Computer Science, Data Science, AI, SWE, Finance)
- 🔬 **Academic Seminars & Research Paper Walkthroughs**
- 🏛️ **Final Year Project (FYP) & Thesis Proposals**

---

## ✨ Features

- **Modern 16:9 Widescreen Ratio**: Formatted with `aspectratio=169` for optimal display on modern conference screens and projectors.
- **Official Visual Identity**:
  - Integrated high-resolution transparent XMUM school crests and wordmarks.
  - Background silhouette of the landmark XMUM Building A complex with customizable opacity.
- **Bilingual Support**: Instant toggle between English (`\XMUMSetLanguageEnglish`) and Chinese (`\XMUMSetLanguageChinese`).
- **Academic-Grade Syntax Highlighting**: Configured with `listings` for Python, C++, SQL, and pseudocode formatting.
- **Overleaf Ready**: Drag-and-drop compatible with [Overleaf](https://www.overleaf.com) out of the box.

---

## 🚀 Quick Start

### Option 1: Using Overleaf (Recommended)

1. Clone or download this repository as a `.zip` archive.
2. In Overleaf, click **New Project** $\to$ **Upload Project**, and upload the `.zip`.
3. Set the compiler to **XeLaTeX** in Project Settings (or leave the `% !TeX program = xelatex` magic comment).
4. Click **Recompile**.

### Option 2: Local Compilation

Ensure you have a modern TeX distribution installed (**TeX Live**, **MacTeX**, or **MiKTeX**):

```bash
# Compile with XeLaTeX (run twice to resolve cross-references & TOC)
xelatex main.tex
xelatex main.tex
```

---

## 📂 Repository Structure

```text
xmum-beamer-deck/
├── main.tex            # Main entry point and presentation template
├── xmum_beamer.sty     # Core theme and macro definitions
├── logo/               # High-res logos and Building A background illustrations
├── scripts/
│   └── create_deck.py  # Automation tool for scaffolding and Overleaf packaging
├── LICENSE             # MIT License
└── README.md           # Documentation
```

---

## 🛠️ Key LaTeX Commands

| Command | Description |
| :--- | :--- |
| `\XMUMTitleFrame` | Generates the official deep-blue title slide with metadata |
| `\XMUMSetLanguageEnglish` | Sets presentation UI language to English |
| `\XMUMSetLanguageChinese` | Sets presentation UI language to Chinese |
| `\begin{frame}[nobg]{Title}` | Disables background imagery for dense tables or benchmarks |
| `\begin{frame}[fragile]{Title}` | **Required** when including `lstlisting` or code blocks |
| `\XMUMSingleLineFrame{Title}{Text}`| Creates an impactful transition or Q&A slide |

---

## 💡 Code & Column Layout Example

```latex
\begin{frame}[fragile]{Matrix Vectorization Optimization}
    \begin{columns}[T]
        \begin{column}{0.48\textwidth}
            \begin{block}{Mathematical Formulation}
                \[
                    \min_{\mathbf{W}} \frac{1}{2N} \|\mathbf{X}\mathbf{W} - \mathbf{y}\|_2^2 + \lambda \|\mathbf{W}\|_2^2
                \]
            \end{block}
            \begin{itemize}
                \item NumPy vectorized broadcasting.
                \item Complexity drops from $\mathcal{O}(N^2)$ to $\mathcal{O}(Nd)$.
            \end{itemize}
        \end{column}
        
        \begin{column}{0.48\textwidth}
\begin{lstlisting}[language=Python]
import numpy as np

def update_weights(X, y, W, lr=0.01):
    grad = X.T @ (X @ W - y) / len(X)
    return W - lr * grad
\end{lstlisting}
        \end{column}
    \end{columns}
\end{frame}
```

---

## 📜 Acknowledgments & License

- Built on the foundational design by the XMUM open-source community (`zeyu10/xmum-beamer-template`).
- Distributed under the permissive **[MIT License](LICENSE)**.
